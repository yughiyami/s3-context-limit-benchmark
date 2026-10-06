"""Float64 reference front-ends mirroring firmware/main/features.c exactly."""

import numpy as np
from scipy.fft import dct

SAMPLE_RATE = 16000
FRAME_LEN = 400
HOP_LEN = 160
N_FFT = 512
N_MEL = 40
N_MFCC = 13
MEL_FMIN = 20.0
MEL_FMAX = 7600.0
LOG_FLOOR = 1e-6


def _hz_to_mel(hz):
    return 2595.0 * np.log10(1.0 + hz / 700.0)


def _mel_to_hz(mel):
    return 700.0 * (10.0 ** (mel / 2595.0) - 1.0)


def mel_filterbank() -> np.ndarray:
    edges = _mel_to_hz(np.linspace(_hz_to_mel(MEL_FMIN), _hz_to_mel(MEL_FMAX), N_MEL + 2))
    freqs = np.arange(N_FFT // 2 + 1) * SAMPLE_RATE / N_FFT
    lo, c, hi = edges[:-2, None], edges[1:-1, None], edges[2:, None]
    return np.maximum(0.0, np.minimum((freqs - lo) / (c - lo), (hi - freqs) / (hi - c)))


def logmel40(pcm: np.ndarray) -> np.ndarray:
    x = pcm.astype(np.float64) / 32768.0
    if len(x) < FRAME_LEN:
        return np.zeros((0, N_MEL))
    n_frames = 1 + (len(x) - FRAME_LEN) // HOP_LEN
    idx = np.arange(FRAME_LEN)[None, :] + HOP_LEN * np.arange(n_frames)[:, None]
    window = 0.5 - 0.5 * np.cos(2 * np.pi * np.arange(FRAME_LEN) / FRAME_LEN)
    spec = np.fft.rfft(x[idx] * window, n=N_FFT)
    power = spec.real ** 2 + spec.imag ** 2
    return np.log(power @ mel_filterbank().T + LOG_FLOOR)


def mfcc13(pcm: np.ndarray) -> np.ndarray:
    return dct(logmel40(pcm), type=2, norm="ortho", axis=1)[:, :N_MFCC]


EXTRACTORS = {"logmel40": logmel40, "mfcc13": mfcc13}
