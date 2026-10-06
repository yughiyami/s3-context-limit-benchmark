"""Binary host -> device framing. Must stay in sync with firmware/main/protocol.h."""

import struct

MAGIC = b"\xA5\x5A"
MAX_PAYLOAD = 4096

MSG_PING = 0x01
MSG_BEGIN = 0x02
MSG_PCM = 0x03
MSG_END = 0x04

BEGIN_FLAG_DUMP_FEATURES = 0x01

FEATURES = {"logmel40": 1, "mfcc13": 2}
ASRS = {"none": 0, "kws": 1}


def frame(msg_type: int, payload: bytes = b"") -> bytes:
    if len(payload) > MAX_PAYLOAD:
        raise ValueError(f"payload too large: {len(payload)}")
    header = struct.pack("<BH", msg_type, len(payload))
    checksum = sum(header + payload) & 0xFF
    return MAGIC + header + payload + bytes([checksum])


def begin_payload(utt_id: int, feature: int, asr: int, flags: int, n_samples: int, model: int = 0) -> bytes:
    return struct.pack("<IBBBIB", utt_id, feature, asr, flags, n_samples, model)
