#pragma once

#include <stddef.h>

#include "esp_err.h"
#include "features.h"

/* ASR back-ends under comparison. IDs are part of the host protocol. */
typedef enum {
    ASR_NONE = 0, /* front-end only: measures feature extraction in isolation */
} asr_id_t;

esp_err_t asr_run(asr_id_t id, const feature_out_t *features, char *text, size_t text_len);

const char *asr_name(asr_id_t id);
