"""DS-CNN word classifier (Zhang et al., "Hello Edge", 2017), sized for ESP-DL int8 on ESP32-S3.

Only ESP-DL-supported ops: Conv (regular or depthwise), Relu, GlobalAveragePool, Gemm,
Sub/Div for the baked-in input normalization. BatchNorm is folded into Conv at export.
"""

import torch
from torch import nn


def _conv_bn(c_in, c_out, kernel, stride=1, groups=1):
    pad = tuple(k // 2 for k in kernel) if isinstance(kernel, tuple) else kernel // 2
    return nn.Sequential(nn.Conv2d(c_in, c_out, kernel, stride, pad, groups=groups, bias=False),
                         nn.BatchNorm2d(c_out), nn.ReLU())


class DSCNN(nn.Module):
    def __init__(self, n_classes: int, mean: torch.Tensor, std: torch.Tensor, width: int = 64, blocks: int = 4):
        super().__init__()
        self.register_buffer("mean", mean.view(1, 1, 1, -1).float())
        self.register_buffer("std", std.view(1, 1, 1, -1).float())
        layers = [_conv_bn(1, width, (10, 4), stride=(2, 2))]
        for _ in range(blocks):
            layers += [_conv_bn(width, width, 3, groups=width), _conv_bn(width, width, 1)]
        self.body = nn.Sequential(*layers)
        self.pool = nn.AdaptiveAvgPool2d(1)
        self.head = nn.Linear(width, n_classes)

    def forward(self, feats: torch.Tensor) -> torch.Tensor:
        """feats: (B, 1, frames, dims) raw front-end output -> logits (B, n_classes)."""
        x = (feats - self.mean) / self.std
        x = self.pool(self.body(x)).flatten(1)
        return self.head(x)


class _TCBlock(nn.Module):
    def __init__(self, c_in, c_out, stride):
        super().__init__()
        self.conv1 = nn.Conv2d(c_in, c_out, (9, 1), (stride, 1), (4, 0), bias=False)
        self.bn1 = nn.BatchNorm2d(c_out)
        self.conv2 = nn.Conv2d(c_out, c_out, (9, 1), 1, (4, 0), bias=False)
        self.bn2 = nn.BatchNorm2d(c_out)
        self.short = nn.Sequential(nn.Conv2d(c_in, c_out, 1, (stride, 1), bias=False), nn.BatchNorm2d(c_out))

    def forward(self, x):
        y = torch.relu(self.bn1(self.conv1(x)))
        return torch.relu(self.bn2(self.conv2(y)) + self.short(x))


class TCResNet8(nn.Module):
    """TC-ResNet8 (Choi et al., Interspeech 2019): features as channels, 1D convs over time.

    Written with (time x 1) 2D convs so ESP-DL sees plain Conv ops.
    """

    def __init__(self, n_classes, mean, std, dims, width=(16, 24, 32, 48)):
        super().__init__()
        self.register_buffer("mean", mean.view(1, 1, 1, -1).float())
        self.register_buffer("std", std.view(1, 1, 1, -1).float())
        self.stem = nn.Conv2d(dims, width[0], (3, 1), padding=(1, 0), bias=False)
        self.blocks = nn.Sequential(*[_TCBlock(width[i], width[i + 1], 2) for i in range(3)])
        self.pool = nn.AdaptiveAvgPool2d(1)
        self.head = nn.Linear(width[-1], n_classes)

    def forward(self, feats):
        x = ((feats - self.mean) / self.std).permute(0, 3, 2, 1)  # (B, dims, frames, 1)
        x = self.blocks(self.stem(x))
        return self.head(self.pool(x).flatten(1))


class _BCBlock(nn.Module):
    """Broadcasted residual block (Kim et al., Interspeech 2021).

    Input layout (B, C, time, freq). Frequency-wise depthwise conv, then the freq axis is
    averaged away, a temporal depthwise conv runs on the 1-D signal and the result is
    broadcast back over frequency. BatchNorm replaces SubSpectralNorm (not an ESP-DL op).
    """

    def __init__(self, c_in, c_out, freq, stride_f=1, dilation_t=1):
        super().__init__()
        self.transition = c_in != c_out or stride_f != 1
        if self.transition:
            self.pre = nn.Sequential(nn.Conv2d(c_in, c_out, 1, bias=False), nn.BatchNorm2d(c_out), nn.ReLU())
        self.f2 = nn.Sequential(nn.Conv2d(c_out, c_out, (1, 3), (1, stride_f), (0, 1), groups=c_out, bias=False),
                                nn.BatchNorm2d(c_out))
        f_out = (freq + 2 - 3) // stride_f + 1
        self.freq_pool = nn.AvgPool2d((1, f_out))
        self.f1 = nn.Sequential(nn.Conv2d(c_out, c_out, (3, 1), padding=(dilation_t, 0), dilation=(dilation_t, 1),
                                          groups=c_out, bias=False), nn.BatchNorm2d(c_out), nn.ReLU(),
                                nn.Conv2d(c_out, c_out, 1, bias=False))
        self.f_out = f_out

    def forward(self, x):
        if self.transition:
            x = self.pre(x)
            aux = self.f2(x)
            y = self.f1(self.freq_pool(aux))
            return torch.relu(aux + y)
        aux = self.f2(x)
        y = self.f1(self.freq_pool(aux))
        return torch.relu(x + aux + y)


class BCResNet(nn.Module):
    def __init__(self, n_classes, mean, std, dims, scale=1):
        super().__init__()
        self.register_buffer("mean", mean.view(1, 1, 1, -1).float())
        self.register_buffer("std", std.view(1, 1, 1, -1).float())
        c = [int(8 * scale * m) for m in (2, 1, 1.5, 2, 2.5, 4)]  # stem, stage1..4, head
        self.stem = nn.Sequential(nn.Conv2d(1, c[0], 5, (1, 2), 2, bias=False), nn.BatchNorm2d(c[0]), nn.ReLU())
        freq = (dims + 4 - 5) // 2 + 1
        layers = []
        plan = [(c[1], 2, 1, 1), (c[2], 2, 2, 2), (c[3], 4, 2, 4), (c[4], 4, 1, 8)]  # ch, blocks, freq stride, dilation
        c_in = c[0]
        for ch, n, stride_f, dil in plan:
            for b in range(n):
                block = _BCBlock(c_in, ch, freq, stride_f if b == 0 else 1, dil)
                layers.append(block)
                freq, c_in = block.f_out, ch
        self.blocks = nn.Sequential(*layers)
        self.tail = nn.Sequential(nn.Conv2d(c_in, c[5], 1, bias=False), nn.BatchNorm2d(c[5]), nn.ReLU())
        self.pool = nn.AdaptiveAvgPool2d(1)
        self.head = nn.Linear(c[5], n_classes)

    def forward(self, feats):
        x = (feats - self.mean) / self.std  # (B, 1, time, freq)
        x = self.tail(self.blocks(self.stem(x)))
        return self.head(self.pool(x).flatten(1))


def build(arch: str, n_classes: int, mean, std, dims: int) -> nn.Module:
    if arch == "dscnn":
        return DSCNN(n_classes, mean, std)
    if arch == "tcresnet8":
        return TCResNet8(n_classes, mean, std, dims)
    if arch == "bcresnet1":
        return BCResNet(n_classes, mean, std, dims)
    raise ValueError(arch)
