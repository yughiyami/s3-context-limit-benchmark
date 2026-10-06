#pragma once

#include <stdint.h>

#include "esp_err.h"

/* Feature extractors under comparison. IDs are part of the host protocol. */
typedef enum {
    FEAT_LOGMEL40 = 1, /* 25 ms / 10 ms, 512-pt FFT, 40 HTK mel bands, log(e + 1e-6) */
    FEAT_MFCC13 = 2,   /* FEAT_LOGMEL40 -> DCT-II (ortho), first 13 coefficients */
} feature_id_t;

typedef struct {
    float *data; /* n_frames * n_dims, row-major, allocated in PSRAM */
    int n_frames;
    int n_dims;
} feature_out_t;

esp_err_t features_init(void);

/* Computes features for 16 kHz mono PCM. Caller frees out->data with features_free(). */
esp_err_t features_compute(feature_id_t id, const int16_t *pcm, int n_samples, feature_out_t *out);

void features_free(feature_out_t *out);

const char *features_name(feature_id_t id);
