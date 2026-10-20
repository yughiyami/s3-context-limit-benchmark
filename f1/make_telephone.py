"""Phase F1 / T2: reproducible telephone-channel simulation for 16 kHz speech.

chain: 16 kHz -> 8 kHz -> telephone band-pass (300-3400 Hz) -> codec encode+decode (ffmpeg) -> random level
-> back to 16 kHz. The model and firmware keep their 16 kHz front-end; bands above 4 kHz simply arrive empty.

Codecs (all present in the static ffmpeg shipped by `pip install imageio-ffmpeg`, which also runs on Kaggle/Colab):
  g711u, g711a          G.711 mu-law / A-law, 64 kbps
  amrnb                 AMR narrowband, 4.75-12.2 kbps (mobile networks)
  gsm                   GSM full rate, 13 kbps (G.723.1 at 6.3 kbps where no ffmpeg build has libgsm)
  opus                  Opus narrowband, 6-12 kbps (VoIP apps)
One codec is reserved for testing only (TEST_ONLY), so the evaluation can measure generalization to an unseen codec.

Every choice is drawn from a numpy Generator seeded per utterance, and the returned config is stored in the
manifest, so any audio can be regenerated exactly.

  python f1/make_telephone.py in.wav out.wav [--seed 0] [--codec amrnb]     # one file, prints the config
"""

import argparse
import hashlib
import json
import subprocess

import numpy as np

SR, NB_SR = 16000, 8000
AMR_RATES = (4750, 5150, 5900, 6700, 7400, 7950, 10200, 12200)
TRAIN_CODECS = ("g711u", "g711a", "amrnb", "gsm", "opus")
TEST_ONLY = ("opus8k_held_out",)  # Opus at exactly 8 kbps with the "audio" application: never used in training
# Encoder each codec needs. The Linux build of imageio-ffmpeg lacks libgsm (the Windows build has it), so the
# most complete ffmpeg available is chosen, and GSM falls back to G.723.1 (another telephony codec) if none has it.
ENCODERS = {"g711u": "pcm_mulaw", "g711a": "pcm_alaw", "amrnb": "libopencore_amrnb", "gsm": "libgsm",
            "opus": "libopus", "opus8k_held_out": "libopus", "g7231": "g723_1"}
FALLBACK = {"gsm": "g7231"}
_FFMPEG = None
_AVAILABLE: set = set()


def _encoders(exe: str) -> set:
    try:
        out = subprocess.run([exe, "-hide_banner", "-encoders"], capture_output=True, text=True, timeout=60).stdout
    except (OSError, subprocess.TimeoutExpired):
        return set()
    return {l.split()[1] for l in out.splitlines() if len(l.split()) > 1 and len(l.split()[0]) == 6}


def ffmpeg() -> str:
    """The ffmpeg binary (system or imageio-ffmpeg) that supports the most of the needed encoders."""
    global _FFMPEG, _AVAILABLE
    if _FFMPEG is None:
        import shutil

        import imageio_ffmpeg

        candidates = [c for c in (shutil.which("ffmpeg"), imageio_ffmpeg.get_ffmpeg_exe()) if c]
        best = max(candidates, key=lambda c: len(set(ENCODERS.values()) & _encoders(c)))
        _FFMPEG = best
        _AVAILABLE = {codec for codec, enc in ENCODERS.items() if enc in _encoders(best)}
        missing = sorted(set(TRAIN_CODECS) - _AVAILABLE)
        note = f"; missing {missing} -> {[FALLBACK.get(m) for m in missing]}" if missing else ""
        print(f"[make_telephone] ffmpeg: {best}; codecs: {sorted(_AVAILABLE)}{note}", flush=True)
    return _FFMPEG


def resolve(codec: str) -> str:
    """Codec actually used on this machine (GSM -> G.723.1 when no ffmpeg has libgsm)."""
    ffmpeg()
    if codec in _AVAILABLE:
        return codec
    alt = FALLBACK.get(codec)
    if alt in _AVAILABLE:
        return alt
    raise RuntimeError(f"codec {codec} not available in {_FFMPEG}")


def seed_for(key: str, salt: str = "train") -> int:
    return int(hashlib.sha1(f"{salt}:{key}".encode()).hexdigest()[:8], 16)


def _run(args, data: bytes) -> bytes:
    p = subprocess.run([ffmpeg(), "-hide_banner", "-loglevel", "error", *args], input=data, capture_output=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.decode(errors="replace")[-400:])
    return p.stdout


def codec_roundtrip(x8k: np.ndarray, codec: str, rate: int | None) -> np.ndarray:
    """int16 8 kHz mono -> encode -> decode -> int16 8 kHz mono (same length, zero-padded/cropped)."""
    raw = ["-f", "s16le", "-ar", str(NB_SR), "-ac", "1", "-i", "pipe:0"]
    if codec == "g711u":
        enc, fmt = ["-c:a", "pcm_mulaw"], "mulaw"
    elif codec == "g711a":
        enc, fmt = ["-c:a", "pcm_alaw"], "alaw"
    elif codec == "amrnb":
        enc, fmt = ["-c:a", "libopencore_amrnb", "-b:a", str(rate)], "amr"
    elif codec == "gsm":
        enc, fmt = ["-c:a", "libgsm"], "gsm"
    elif codec == "g7231":
        enc, fmt = ["-c:a", "g723_1", "-b:a", "6300"], "g723_1"
    elif codec in ("opus", "opus8k_held_out"):
        app = "voip" if codec == "opus" else "audio"
        enc, fmt = ["-c:a", "libopus", "-b:a", str(rate), "-application", app, "-vbr", "on"], "ogg"
    else:
        raise ValueError(codec)
    coded = _run(raw + enc + ["-f", fmt, "pipe:1"], x8k.astype("<i2").tobytes())
    dec_in = ["-f", fmt] + (["-ar", str(NB_SR), "-ac", "1"] if fmt in ("mulaw", "alaw", "gsm") else []) + ["-i", "pipe:0"]
    out = np.frombuffer(_run(dec_in + ["-f", "s16le", "-ar", str(NB_SR), "-ac", "1", "pipe:1"], coded), dtype="<i2")
    y = np.zeros(len(x8k), dtype=np.int16)
    n = min(len(out), len(y))
    y[:n] = out[:n]
    return y


def draw_config(rng: np.random.Generator, codec: str | None = None) -> dict:
    codec = resolve(codec or str(rng.choice(TRAIN_CODECS)))
    rate = None
    if codec == "amrnb":
        rate = int(rng.choice(AMR_RATES))
    elif codec == "opus":
        rate = int(rng.choice((6000, 8000, 10000, 12000)))
    elif codec == "opus8k_held_out":
        rate = 8000
    return {"codec": codec, "rate": rate, "gain_db": round(float(rng.uniform(-10, 4)), 2),
            "lo_hz": int(rng.integers(250, 350)), "hi_hz": int(rng.integers(3300, 3500))}


def telephone(x16k: np.ndarray, cfg: dict) -> np.ndarray:
    """float32 or int16 16 kHz mono -> float32 16 kHz mono through the telephone channel described by cfg."""
    import soxr
    from scipy.signal import butter, sosfilt

    x = x16k.astype(np.float32) / (32768.0 if x16k.dtype == np.int16 else 1.0)
    x8 = soxr.resample(x, SR, NB_SR)
    sos = butter(4, [cfg["lo_hz"], cfg["hi_hz"]], btype="bandpass", fs=NB_SR, output="sos")
    x8 = sosfilt(sos, x8) * 10 ** (cfg["gain_db"] / 20)
    x8i = np.clip(np.round(x8 * 32767), -32768, 32767).astype(np.int16)
    y8 = codec_roundtrip(x8i, cfg["codec"], cfg["rate"]).astype(np.float32) / 32768.0
    y = soxr.resample(y8, NB_SR, SR)[: len(x)]
    if len(y) < len(x):
        y = np.pad(y, (0, len(x) - len(y)))
    return np.clip(y, -1.0, 1.0).astype(np.float32)


def main():
    import soundfile as sf

    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--codec", choices=TRAIN_CODECS + TEST_ONLY)
    a = ap.parse_args()
    x, sr = sf.read(a.inp, dtype="float32")
    assert sr == SR, sr
    cfg = draw_config(np.random.default_rng(a.seed), a.codec)
    sf.write(a.out, telephone(x, cfg), SR, subtype="PCM_16")
    print(json.dumps(cfg))


if __name__ == "__main__":
    main()
