#include "features.h"

#include <math.h>
#include <string.h>

#include "dsps_fft2r.h"
#include "esp_heap_caps.h"
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"

#define SAMPLE_RATE 16000
#define FRAME_LEN 400
#define HOP_LEN 160
#define N_FFT 512
#define N_BINS (N_FFT / 2 + 1)
#define N_MEL 40
#define N_MFCC 13
#define MEL_FMIN 20.0f
#define MEL_FMAX 7600.0f
#define LOG_FLOOR 1e-6f

static float s_window[FRAME_LEN];
static float s_mel_fb[N_MEL][N_BINS];
static float s_dct[N_MFCC][N_MEL];
static float s_fft_buf[2 * N_FFT] __attribute__((aligned(16)));
static float s_power[N_BINS];
static bool s_ready;

static float hz_to_mel(float hz) { return 2595.0f * log10f(1.0f + hz / 700.0f); }
static float mel_to_hz(float mel) { return 700.0f * (powf(10.0f, mel / 2595.0f) - 1.0f); }

static void build_mel_filterbank(void)
{
    float edges[N_MEL + 2];
    float mel_lo = hz_to_mel(MEL_FMIN);
    float mel_hi = hz_to_mel(MEL_FMAX);
    for (int i = 0; i < N_MEL + 2; i++) {
        edges[i] = mel_to_hz(mel_lo + (mel_hi - mel_lo) * i / (N_MEL + 1));
    }
    for (int m = 0; m < N_MEL; m++) {
        float lo = edges[m], c = edges[m + 1], hi = edges[m + 2];
        for (int k = 0; k < N_BINS; k++) {
            float f = (float)k * SAMPLE_RATE / N_FFT;
            float up = (f - lo) / (c - lo);
            float down = (hi - f) / (hi - c);
            float w = fminf(up, down);
            s_mel_fb[m][k] = w > 0.0f ? w : 0.0f;
        }
    }
}

static void build_dct(void)
{
    for (int k = 0; k < N_MFCC; k++) {
        float scale = (k == 0) ? sqrtf(1.0f / N_MEL) : sqrtf(2.0f / N_MEL);
        for (int n = 0; n < N_MEL; n++) {
            s_dct[k][n] = scale * cosf((float)M_PI * k * (2 * n + 1) / (2.0f * N_MEL));
        }
    }
}

esp_err_t features_init(void)
{
    if (s_ready) {
        return ESP_OK;
    }
    esp_err_t err = dsps_fft2r_init_fc32(NULL, N_FFT);
    if (err != ESP_OK) {
        return err;
    }
    for (int i = 0; i < FRAME_LEN; i++) {
        s_window[i] = 0.5f - 0.5f * cosf(2.0f * (float)M_PI * i / FRAME_LEN);
    }
    build_mel_filterbank();
    build_dct();
    s_ready = true;
    return ESP_OK;
}

static void logmel_frame(const int16_t *x, float *out_mel)
{
    for (int i = 0; i < FRAME_LEN; i++) {
        s_fft_buf[2 * i] = (x[i] / 32768.0f) * s_window[i];
        s_fft_buf[2 * i + 1] = 0.0f;
    }
    memset(&s_fft_buf[2 * FRAME_LEN], 0, sizeof(float) * 2 * (N_FFT - FRAME_LEN));
    dsps_fft2r_fc32(s_fft_buf, N_FFT);
    dsps_bit_rev_fc32(s_fft_buf, N_FFT);
    for (int k = 0; k < N_BINS; k++) {
        float re = s_fft_buf[2 * k], im = s_fft_buf[2 * k + 1];
        s_power[k] = re * re + im * im;
    }
    for (int m = 0; m < N_MEL; m++) {
        float e = 0.0f;
        for (int k = 0; k < N_BINS; k++) {
            e += s_mel_fb[m][k] * s_power[k];
        }
        out_mel[m] = logf(e + LOG_FLOOR);
    }
}

esp_err_t features_compute(feature_id_t id, const int16_t *pcm, int n_samples, feature_out_t *out)
{
    memset(out, 0, sizeof(*out));
    if (!s_ready) {
        return ESP_ERR_INVALID_STATE;
    }
    if (id != FEAT_LOGMEL40 && id != FEAT_MFCC13) {
        return ESP_ERR_NOT_SUPPORTED;
    }
    int n_frames = n_samples >= FRAME_LEN ? 1 + (n_samples - FRAME_LEN) / HOP_LEN : 0;
    int n_dims = (id == FEAT_MFCC13) ? N_MFCC : N_MEL;
    if (n_frames == 0) {
        out->n_dims = n_dims;
        return ESP_OK;
    }
    out->data = heap_caps_malloc(sizeof(float) * n_frames * n_dims, MALLOC_CAP_SPIRAM);
    if (!out->data) {
        return ESP_ERR_NO_MEM;
    }
    out->n_frames = n_frames;
    out->n_dims = n_dims;

    float mel[N_MEL];
    for (int f = 0; f < n_frames; f++) {
        logmel_frame(&pcm[f * HOP_LEN], mel);
        float *row = &out->data[f * n_dims];
        if (id == FEAT_LOGMEL40) {
            memcpy(row, mel, sizeof(mel));
        } else {
            for (int k = 0; k < N_MFCC; k++) {
                float acc = 0.0f;
                for (int n = 0; n < N_MEL; n++) {
                    acc += s_dct[k][n] * mel[n];
                }
                row[k] = acc;
            }
        }
        if ((f & 0xFF) == 0xFF) {
            vTaskDelay(1);
        }
    }
    return ESP_OK;
}

void features_free(feature_out_t *out)
{
    heap_caps_free(out->data);
    memset(out, 0, sizeof(*out));
}

const char *features_name(feature_id_t id)
{
    switch (id) {
    case FEAT_LOGMEL40:
        return "logmel40";
    case FEAT_MFCC13:
        return "mfcc13";
    default:
        return "unknown";
    }
}
