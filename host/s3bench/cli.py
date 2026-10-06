"""Command-line entry point: ping, front-end self-test and WAV runs."""

import argparse
import json
import sys
import wave

import numpy as np

from .device import Device
from .reference import EXTRACTORS, SAMPLE_RATE


def synth_signal(seconds: float = 3.0, seed: int = 7) -> np.ndarray:
    """Deterministic chirp + noise, so self-tests are reproducible across runs."""
    t = np.arange(int(seconds * SAMPLE_RATE)) / SAMPLE_RATE
    chirp = np.sin(2 * np.pi * (100 * t + (3900 / (2 * seconds)) * t ** 2))
    noise = np.random.default_rng(seed).normal(0, 0.05, len(t))
    return np.clip((0.5 * chirp + noise) * 32767, -32768, 32767).astype(np.int16)


def read_wav(path: str) -> np.ndarray:
    with wave.open(path, "rb") as w:
        if w.getframerate() != SAMPLE_RATE or w.getsampwidth() != 2 or w.getnchannels() != 1:
            raise SystemExit(f"{path}: expected 16 kHz mono int16 WAV")
        return np.frombuffer(w.readframes(w.getnframes()), dtype="<i2")


def cmd_ping(args) -> int:
    with Device(args.port, args.baud) as dev:
        print(json.dumps(dev.ping(), indent=2))
    return 0


def cmd_selftest(args) -> int:
    pcm = synth_signal(args.seconds)
    failed = False
    with Device(args.port, args.baud) as dev:
        for i, feature in enumerate(args.features):
            res = dev.run(pcm, feature, utt_id=i, dump_features=True)
            ref = EXTRACTORS[feature](pcm)
            m = res.metrics
            if res.features is None or res.features.shape != ref.shape:
                got = None if res.features is None else res.features.shape
                print(f"[FAIL] {feature}: shape device={got} reference={ref.shape}")
                failed = True
                continue
            err = np.abs(res.features.astype(np.float64) - ref)
            ok = err.max() <= args.tol
            failed |= not ok
            print(f"[{'PASS' if ok else 'FAIL'}] {feature}: frames={m['frames']} dims={m['dims']} "
                  f"max_abs_err={err.max():.2e} mean_abs_err={err.mean():.2e} "
                  f"t_feat={m['t_feat_us'] / 1000:.1f} ms rtf={m['rtf']:.4f} "
                  f"transfer={res.host_transfer_s:.2f} s heap_int_min={m['heap_int_min']}")
    return 1 if failed else 0


def cmd_run(args) -> int:
    pcm = read_wav(args.wav)
    with Device(args.port, args.baud) as dev:
        res = dev.run(pcm, args.feature, args.asr)
    print(json.dumps(res.metrics | {"host_transfer_s": round(res.host_transfer_s, 3)}))
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="s3bench")
    parser.add_argument("--port", default="COM9")
    parser.add_argument("--baud", type=int, default=921600)
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("ping").set_defaults(func=cmd_ping)

    st = sub.add_parser("selftest", help="compare on-device features against the NumPy reference")
    st.add_argument("--seconds", type=float, default=3.0)
    st.add_argument("--tol", type=float, default=1e-2)
    st.add_argument("--features", nargs="+", default=list(EXTRACTORS))
    st.set_defaults(func=cmd_selftest)

    run = sub.add_parser("run", help="run one WAV through a feature/ASR combination")
    run.add_argument("wav")
    run.add_argument("--feature", default="mfcc13", choices=list(EXTRACTORS))
    run.add_argument("--asr", default="none")
    run.set_defaults(func=cmd_run)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
