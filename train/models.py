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
