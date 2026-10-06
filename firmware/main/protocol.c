#include "protocol.h"

enum {
    ST_MAGIC0,
    ST_MAGIC1,
    ST_TYPE,
    ST_LEN_LO,
    ST_LEN_HI,
    ST_PAYLOAD,
    ST_CHECKSUM,
};

void proto_parser_reset(proto_parser_t *p)
{
    p->state = ST_MAGIC0;
    p->idx = 0;
    p->sum = 0;
}

bool proto_parser_feed(proto_parser_t *p, uint8_t byte, bool *checksum_error)
{
    *checksum_error = false;
    switch (p->state) {
    case ST_MAGIC0:
        if (byte == PROTO_MAGIC0) {
            p->state = ST_MAGIC1;
        }
        return false;
    case ST_MAGIC1:
        p->state = (byte == PROTO_MAGIC1) ? ST_TYPE : (byte == PROTO_MAGIC0 ? ST_MAGIC1 : ST_MAGIC0);
        return false;
    case ST_TYPE:
        p->frame.type = byte;
        p->sum = byte;
        p->state = ST_LEN_LO;
        return false;
    case ST_LEN_LO:
        p->frame.len = byte;
        p->sum += byte;
        p->state = ST_LEN_HI;
        return false;
    case ST_LEN_HI:
        p->frame.len |= (uint16_t)byte << 8;
        p->sum += byte;
        if (p->frame.len > PROTO_MAX_PAYLOAD) {
            proto_parser_reset(p);
            *checksum_error = true;
            return false;
        }
        p->idx = 0;
        p->state = p->frame.len ? ST_PAYLOAD : ST_CHECKSUM;
        return false;
    case ST_PAYLOAD:
        p->frame.payload[p->idx++] = byte;
        p->sum += byte;
        if (p->idx == p->frame.len) {
            p->state = ST_CHECKSUM;
        }
        return false;
    case ST_CHECKSUM: {
        bool ok = (byte == p->sum);
        proto_parser_reset(p);
        *checksum_error = !ok;
        return ok;
    }
    default:
        proto_parser_reset(p);
        return false;
    }
}
