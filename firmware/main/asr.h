#pragma once

#include <stddef.h>
#include <stdint.h>

#include "esp_err.h"
#include "features.h"

#ifdef __cplusplus
extern "C" {
#endif

/* ASR back-ends under comparison. IDs are part of the host protocol. */
typedef enum {
    ASR_NONE = 0, /* front-end only: measures feature extraction in isolation */
    ASR_KWS = 1,  /* DS-CNN word classifier (ESP-DL int8), one model per vocabulary tier */
} asr_id_t;

typedef struct {
    int cls;            /* predicted class index, -1 when not applicable */
    float score;        /* softmax probability of cls */
    int64_t load_us;    /* model (re)load time, 0 when the cached model was reused */
    size_t model_bytes; /* heap taken by the loaded model (internal + PSRAM) */
} asr_result_t;

/* model_index selects a model inside the packed .espdl stored in the "model" partition. */
esp_err_t asr_run(asr_id_t id, uint8_t model_index, const feature_out_t *features, asr_result_t *out);

const char *asr_name(asr_id_t id);

#ifdef __cplusplus
}
#endif
