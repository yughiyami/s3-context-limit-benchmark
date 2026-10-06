"""Batched PyTorch front-ends, numerically identical to host/s3bench/reference.py (and the firmware)."""

import sys
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "host"))
from s3bench import reference as ref  # noqa: E402

WINDOW_SAMPLES = 16000
N_FRAMES = 1 + (WINDOW_SAMPLES - ref.FRAME_LEN) // ref.HOP_LEN  # 98
DIMS = {"logmel40": ref.N_MEL, "mfcc13": ref.N_MFCC}

_WINDOW = torch.tensor(0.5 - 0.5 * np.cos(2 * np.pi * np.arange(ref.FRAME_LEN) / ref.FRAME_LEN), dtype=torch.float32)
_MEL = torch.tensor(ref.mel_filterbank(), dtype=torch.float32)  # (n_mel, n_bins)
_k = np.arange(ref.N_MFCC)[:, None]
_n = np.arange(ref.N_MEL)[None, :]
_DCT = torch.tensor(np.where(_k == 0, np.sqrt(1 / ref.N_MEL), np.sqrt(2 / ref.N_MEL))
                    * np.cos(np.pi * _k * (2 * _n + 1) / (2 * ref.N_MEL)), dtype=torch.float32)


def compute(feature: str, pcm: torch.Tensor) -> torch.Tensor:
    """pcm: (B, samples) float32 in int16 units -> (B, frames, dims)."""
    x = pcm / 32768.0
    frames = x.unfold(1, ref.FRAME_LEN, ref.HOP_LEN) * _WINDOW
    spec = torch.fft.rfft(frames, n=ref.N_FFT)
    power = spec.real ** 2 + spec.imag ** 2
    logmel = torch.log(power @ _MEL.T + ref.LOG_FLOOR)
    if feature == "logmel40":
        return logmel
    if feature == "mfcc13":
        return logmel @ _DCT.T
    raise ValueError(feature)
