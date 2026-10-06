#pragma once

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

/*
 * Host -> device frame:
 *   0xA5 0x5A | type:u8 | len:u16 LE | payload[len] | checksum:u8
 * checksum = (type + len bytes + payload bytes) & 0xFF
 *
 * Device -> host: text lines prefixed with '@' (anything else is log noise).
 */

#define PROTO_MAGIC0 0xA5
#define PROTO_MAGIC1 0x5A
#define PROTO_MAX_PAYLOAD 4096

typedef enum {
    MSG_PING = 0x01,
    MSG_BEGIN = 0x02, /* utt_id:u32 feature:u8 asr:u8 flags:u8 n_samples:u32 */
    MSG_PCM = 0x03,   /* int16 LE mono 16 kHz samples */
    MSG_END = 0x04,
} msg_type_t;

#define BEGIN_FLAG_DUMP_FEATURES 0x01

typedef struct {
    uint8_t type;
    uint16_t len;
    uint8_t payload[PROTO_MAX_PAYLOAD];
} proto_frame_t;

typedef struct {
    int state;
    uint16_t idx;
    uint8_t sum;
    proto_frame_t frame;
} proto_parser_t;

void proto_parser_reset(proto_parser_t *p);

/* Feeds one byte; returns true when a complete, checksum-valid frame is ready. */
bool proto_parser_feed(proto_parser_t *p, uint8_t byte, bool *checksum_error);
