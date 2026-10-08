#include <float.h>
#include <inttypes.h>
#include <stdarg.h>
#include <stdio.h>
#include <string.h>

#include "asr.h"
#include "driver/uart.h"
#include "driver/uart_vfs.h"
#include "driver/usb_serial_jtag.h"
#include "esp_chip_info.h"
#include "esp_heap_caps.h"
#include "esp_idf_version.h"
#include "esp_psram.h"
#include "esp_timer.h"
#include "features.h"
#include "mbedtls/base64.h"
#include "protocol.h"

#define HOST_UART UART_NUM_0
#define HOST_BAUD 921600
#define UART_RX_BUF 16384
#define SAMPLE_RATE 16000

typedef struct {
    bool active;
    uint32_t utt_id;
    uint8_t feature;
    uint8_t asr;
    uint8_t flags;
    uint8_t model; /* optional 12th BEGIN byte: model index for ASR_KWS */
    uint32_t n_samples;
    uint32_t received;
    int16_t *pcm;
} utterance_t;

static utterance_t s_utt;
static proto_parser_t s_parser;

static uint32_t rd_u32(const uint8_t *p) { return p[0] | (p[1] << 8) | (p[2] << 16) | ((uint32_t)p[3] << 24); }

/*
 * The host can talk through UART0 (CH343 bridge) or the S3 native USB-Serial-JTAG port.
 * Each link has its own parser; replies go to the link that delivered the last frame.
 */
typedef enum { LINK_UART, LINK_USB } host_link_t;
static host_link_t s_link = LINK_UART;

static void host_write(const char *buf, size_t len)
{
    if (s_link == LINK_USB) {
        /* The driver may accept only part of the buffer when its TX ring is full. */
        while (len > 0) {
            int n = usb_serial_jtag_write_bytes(buf, len, pdMS_TO_TICKS(1000));
            if (n <= 0) {
                break; /* host stopped reading; drop the rest rather than block forever */
            }
            buf += n;
            len -= n;
        }
    } else {
        uart_write_bytes(HOST_UART, buf, len);
    }
}

static void host_printf(const char *fmt, ...)
{
    static char line[1024];
    va_list ap;
    va_start(ap, fmt);
    int n = vsnprintf(line, sizeof(line), fmt, ap);
    va_end(ap);
    if (n > 0) {
        host_write(line, n < (int)sizeof(line) ? (size_t)n : sizeof(line) - 1);
    }
}

static void reply(const char *line)
{
    host_printf("%s\n", line);
}

static void reply_error(const char *what, int code)
{
    host_printf("@ERR {\"what\":\"%s\",\"code\":%d}\n", what, code);
}

static void utterance_release(void)
{
    heap_caps_free(s_utt.pcm);
    memset(&s_utt, 0, sizeof(s_utt));
}

static void handle_ping(void)
{
    esp_chip_info_t chip;
    esp_chip_info(&chip);
    host_printf("@PONG {\"chip\":\"esp32s3\",\"rev\":%d,\"cores\":%d,\"idf\":\"%s\",\"psram\":%u,"
           "\"heap_int\":%u,\"heap_psram\":%u}\n",
           chip.revision, chip.cores, esp_get_idf_version(), (unsigned)esp_psram_get_size(),
           (unsigned)heap_caps_get_free_size(MALLOC_CAP_INTERNAL),
           (unsigned)heap_caps_get_free_size(MALLOC_CAP_SPIRAM));
}

static void handle_begin(const proto_frame_t *f)
{
    if (f->len < 11) {
        reply_error("begin_len", f->len);
        return;
    }
    utterance_release();
    s_utt.utt_id = rd_u32(&f->payload[0]);
    s_utt.feature = f->payload[4];
    s_utt.asr = f->payload[5];
    s_utt.flags = f->payload[6];
    s_utt.n_samples = rd_u32(&f->payload[7]);
    s_utt.model = f->len >= 12 ? f->payload[11] : 0;
    s_utt.pcm = heap_caps_malloc(sizeof(int16_t) * (s_utt.n_samples ? s_utt.n_samples : 1), MALLOC_CAP_SPIRAM);
    if (!s_utt.pcm) {
        reply_error("begin_nomem", (int)s_utt.n_samples);
        utterance_release();
        return;
    }
    s_utt.active = true;
    host_printf("@READY %" PRIu32 "\n", s_utt.utt_id);
}

static void handle_pcm(const proto_frame_t *f)
{
    if (!s_utt.active) {
        reply_error("pcm_no_utt", 0);
        return;
    }
    uint32_t n = f->len / 2;
    if (s_utt.received + n > s_utt.n_samples) {
        reply_error("pcm_overflow", (int)s_utt.received);
        return;
    }
    memcpy(&s_utt.pcm[s_utt.received], f->payload, n * 2);
    s_utt.received += n;
    host_printf("@ACK %" PRIu32 "\n", s_utt.received);
}

static void dump_features(const feature_out_t *out)
{
    static unsigned char b64[4 * ((128 * sizeof(float) + 2) / 3) + 1];
    size_t row_bytes = sizeof(float) * out->n_dims;
    for (int i = 0; i < out->n_frames; i++) {
        size_t olen = 0;
        mbedtls_base64_encode(b64, sizeof(b64), &olen, (const unsigned char *)&out->data[i * out->n_dims], row_bytes);
        b64[olen] = '\0';
        host_printf("@F %d %s\n", i, b64);
    }
}

static void handle_end(void)
{
    if (!s_utt.active || s_utt.received != s_utt.n_samples) {
        reply_error("end_incomplete", (int)s_utt.received);
        utterance_release();
        return;
    }
    size_t int_min_before = heap_caps_get_minimum_free_size(MALLOC_CAP_INTERNAL);

    feature_out_t feats;
    int64_t t0 = esp_timer_get_time();
    esp_err_t err = features_compute((feature_id_t)s_utt.feature, s_utt.pcm, (int)s_utt.n_samples, &feats);
    int64_t t1 = esp_timer_get_time();
    if (err != ESP_OK) {
        reply_error("features", err);
        utterance_release();
        return;
    }
    asr_result_t asr;
    err = asr_run((asr_id_t)s_utt.asr, s_utt.model, &feats, &asr);
    int64_t t2 = esp_timer_get_time() - asr.load_us; /* inference only; model load reported apart */
    if (err != ESP_OK) {
        reply_error("asr", err);
        features_free(&feats);
        utterance_release();
        return;
    }

    double sum = 0.0;
    float vmin = FLT_MAX, vmax = -FLT_MAX;
    int total = feats.n_frames * feats.n_dims;
    for (int i = 0; i < total; i++) {
        float v = feats.data[i];
        sum += v;
        vmin = v < vmin ? v : vmin;
        vmax = v > vmax ? v : vmax;
    }
    if (s_utt.flags & BEGIN_FLAG_DUMP_FEATURES) {
        dump_features(&feats);
    }

    double audio_s = (double)s_utt.n_samples / SAMPLE_RATE;
    double t_feat_s = (t1 - t0) / 1e6;
    double t_asr_s = (t2 - t1) / 1e6;
    host_printf("@RESULT {\"utt\":%" PRIu32 ",\"feature\":\"%s\",\"asr\":\"%s\",\"samples\":%" PRIu32
           ",\"frames\":%d,\"dims\":%d,\"t_feat_us\":%lld,\"t_asr_us\":%lld,\"rtf\":%.6f,"
           "\"sum\":%.6f,\"min\":%.6f,\"max\":%.6f,\"heap_int\":%u,\"heap_int_min\":%u,"
           "\"heap_int_min_before\":%u,\"heap_psram\":%u,\"model\":%u,\"class\":%d,\"score\":%.5f,"
           "\"load_us\":%lld,\"model_bytes\":%u}\n",
           s_utt.utt_id, features_name((feature_id_t)s_utt.feature), asr_name((asr_id_t)s_utt.asr),
           s_utt.n_samples, feats.n_frames, feats.n_dims, (long long)(t1 - t0), (long long)(t2 - t1),
           audio_s > 0 ? (t_feat_s + t_asr_s) / audio_s : 0.0, sum, total ? vmin : 0.0f, total ? vmax : 0.0f,
           (unsigned)heap_caps_get_free_size(MALLOC_CAP_INTERNAL),
           (unsigned)heap_caps_get_minimum_free_size(MALLOC_CAP_INTERNAL), (unsigned)int_min_before,
           (unsigned)heap_caps_get_free_size(MALLOC_CAP_SPIRAM), s_utt.model, asr.cls, asr.score,
           (long long)asr.load_us, (unsigned)asr.model_bytes);

    features_free(&feats);
    utterance_release();
}

static void dispatch(const proto_frame_t *f)
{
    switch (f->type) {
    case MSG_PING:
        handle_ping();
        break;
    case MSG_BEGIN:
        handle_begin(f);
        break;
    case MSG_PCM:
        handle_pcm(f);
        break;
    case MSG_END:
        handle_end();
        break;
    default:
        reply_error("unknown_type", f->type);
        break;
    }
}

static void poll_link(host_link_t link, proto_parser_t *parser, const uint8_t *rx, int n)
{
    for (int i = 0; i < n; i++) {
        bool bad = false;
        if (proto_parser_feed(parser, rx[i], &bad)) {
            s_link = link;
            dispatch(&parser->frame);
        } else if (bad) {
            s_link = link;
            reply_error("checksum", 0);
        }
    }
}

void app_main(void)
{
    ESP_ERROR_CHECK(uart_driver_install(HOST_UART, UART_RX_BUF, 0, 0, NULL, 0));
    ESP_ERROR_CHECK(uart_set_baudrate(HOST_UART, HOST_BAUD));
    uart_vfs_dev_use_driver(HOST_UART);
    ESP_ERROR_CHECK(features_init());
    proto_parser_reset(&s_parser);
    reply("@BOOT s3_context_bench");

    static proto_parser_t usb_parser;
    proto_parser_reset(&usb_parser);
    usb_serial_jtag_driver_config_t usb_cfg = {.tx_buffer_size = 4096, .rx_buffer_size = UART_RX_BUF};
    ESP_ERROR_CHECK(usb_serial_jtag_driver_install(&usb_cfg));

    static uint8_t rx[512];
    while (true) {
        poll_link(LINK_UART, &s_parser, rx, uart_read_bytes(HOST_UART, rx, sizeof(rx), pdMS_TO_TICKS(5)));
        poll_link(LINK_USB, &usb_parser, rx, usb_serial_jtag_read_bytes(rx, sizeof(rx), pdMS_TO_TICKS(5)));
    }
}
