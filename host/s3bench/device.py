"""Serial client for the ESP32-S3 benchmark firmware."""

import base64
import json
import time
from dataclasses import dataclass, field

import numpy as np
import serial
from serial.tools import list_ports

from . import protocol as proto

PCM_CHUNK_SAMPLES = 1024
# Chunks sent before waiting for an ACK; 6 x 2 KB stays well inside the 16 KB device RX buffer.
MAX_CHUNKS_IN_FLIGHT = 6


# ESP32-S3 links, in order of preference: the CH343 UART bridge, then native USB-Serial-JTAG
# (the native port flashes fine but its app-side reads were not verified on Windows yet).
S3_USB_IDS = ((0x1A86, 0x55D3), (0x303A, 0x1001))


class DeviceError(RuntimeError):
    pass


def find_port() -> str:
    ports = list(list_ports.comports())
    for vid, pid in S3_USB_IDS:
        for p in ports:
            if (p.vid, p.pid) == (vid, pid):
                return p.device
    raise DeviceError(f"no ESP32-S3 found; ports: {[p.device for p in ports]}")


@dataclass
class RunResult:
    metrics: dict
    features: np.ndarray | None = None
    host_transfer_s: float = 0.0
    log: list[str] = field(default_factory=list)


class Device:
    def __init__(self, port: str = "auto", baud: int = 921600, timeout: float = 5.0):
        ser = serial.Serial()
        ser.port = find_port() if port == "auto" else port
        ser.baudrate = baud
        ser.timeout = timeout
        # Keep EN/IO0 released so opening the port does not reset or enter the bootloader.
        ser.dtr = False
        ser.rts = False
        ser.open()
        self.ser = ser
        self.noise: list[str] = []

    def close(self) -> None:
        self.ser.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    def _read_tagged(self, timeout: float) -> tuple[str, str]:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            raw = self.ser.readline()
            if not raw:
                continue
            line = raw.decode("utf-8", errors="replace").strip()
            if not line.startswith("@"):
                self.noise.append(line)
                continue
            tag, _, rest = line.partition(" ")
            if tag == "@ERR":
                raise DeviceError(rest)
            return tag, rest
        raise TimeoutError("no response from device")

    def _expect(self, tag: str, timeout: float = 5.0) -> str:
        while True:
            got, rest = self._read_tagged(timeout)
            if got == tag:
                return rest
            if got != "@BOOT":
                self.noise.append(f"{got} {rest}")

    def ping(self) -> dict:
        self.ser.reset_input_buffer()
        self.ser.write(proto.frame(proto.MSG_PING))
        return json.loads(self._expect("@PONG"))

    def _check_ack(self, expected: int) -> None:
        acked = int(self._expect("@ACK"))
        if acked != expected:
            raise DeviceError(f"ack mismatch: {acked} != {expected}")

    def run(self, pcm: np.ndarray, feature: str, asr: str = "none", utt_id: int = 0, model: int = 0,
            dump_features: bool = False, compute_timeout: float = 600.0) -> RunResult:
        pcm = np.ascontiguousarray(pcm, dtype="<i2")
        flags = proto.BEGIN_FLAG_DUMP_FEATURES if dump_features else 0
        self.ser.reset_input_buffer()
        self.ser.write(proto.frame(proto.MSG_BEGIN, proto.begin_payload(
            utt_id, proto.FEATURES[feature], proto.ASRS[asr], flags, len(pcm), model)))
        self._expect("@READY")

        t0 = time.monotonic()
        expected = []  # cumulative sample counts still waiting for their @ACK
        for start in range(0, len(pcm), PCM_CHUNK_SAMPLES):
            chunk = pcm[start:start + PCM_CHUNK_SAMPLES]
            self.ser.write(proto.frame(proto.MSG_PCM, chunk.tobytes()))
            expected.append(start + len(chunk))
            if len(expected) >= MAX_CHUNKS_IN_FLIGHT:
                self._check_ack(expected.pop(0))
        while expected:
            self._check_ack(expected.pop(0))
        transfer_s = time.monotonic() - t0

        self.ser.write(proto.frame(proto.MSG_END))
        rows: dict[int, np.ndarray] = {}
        while True:
            tag, rest = self._read_tagged(compute_timeout)
            if tag == "@F":
                idx, b64 = rest.split(" ", 1)
                rows[int(idx)] = np.frombuffer(base64.b64decode(b64), dtype="<f4")
            elif tag == "@RESULT":
                metrics = json.loads(rest)
                break
        feats = np.stack([rows[i] for i in sorted(rows)]) if rows else None
        return RunResult(metrics=metrics, features=feats, host_transfer_s=transfer_s)
