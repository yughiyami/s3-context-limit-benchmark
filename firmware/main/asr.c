#include "asr.h"

esp_err_t asr_run(asr_id_t id, const feature_out_t *features, char *text, size_t text_len)
{
    (void)features;
    if (text_len) {
        text[0] = '\0';
    }
    return id == ASR_NONE ? ESP_OK : ESP_ERR_NOT_SUPPORTED;
}

const char *asr_name(asr_id_t id)
{
    return id == ASR_NONE ? "none" : "unknown";
}
