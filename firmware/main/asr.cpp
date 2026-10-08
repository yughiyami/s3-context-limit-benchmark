#include "asr.h"

#include <math.h>
#include <string.h>

#include "dl_model_base.hpp"
#include "esp_heap_caps.h"
#include "esp_log.h"
#include "esp_timer.h"

static const char *TAG = "asr";
static const char *MODEL_PARTITION = "model";

static dl::Model *s_model = nullptr;
static int s_model_index = -1;
static size_t s_model_bytes = 0;

static size_t free_heap(void)
{
    return heap_caps_get_free_size(MALLOC_CAP_INTERNAL) + heap_caps_get_free_size(MALLOC_CAP_SPIRAM);
}

static esp_err_t ensure_model(uint8_t index, int64_t *load_us)
{
    *load_us = 0;
    if (s_model && s_model_index == index) {
        return ESP_OK;
    }
    delete s_model;
    s_model = nullptr;
    s_model_index = -1;

    size_t before = free_heap();
    int64_t t0 = esp_timer_get_time();
    s_model = new dl::Model(MODEL_PARTITION, (int)index, fbs::MODEL_LOCATION_IN_FLASH_PARTITION);
    *load_us = esp_timer_get_time() - t0;
    if (!s_model || s_model->get_inputs().size() != 1 || s_model->get_outputs().size() != 1) {
        ESP_LOGE(TAG, "model %d: unexpected graph", index);
        delete s_model;
        s_model = nullptr;
        return ESP_FAIL;
    }
    s_model_index = index;
    s_model_bytes = before - free_heap();
    return ESP_OK;
}

static esp_err_t run_kws(uint8_t index, const feature_out_t *f, asr_result_t *out)
{
    esp_err_t err = ensure_model(index, &out->load_us);
    if (err != ESP_OK) {
        return err;
    }
    out->model_bytes = s_model_bytes;

    dl::TensorBase *in = s_model->get_inputs().begin()->second;
    bool is_int16 = in->get_dtype() == dl::DATA_TYPE_INT16;
    if ((!is_int16 && in->get_dtype() != dl::DATA_TYPE_INT8) || in->get_size() != f->n_frames * f->n_dims) {
        ESP_LOGE(TAG, "input mismatch: size %d vs %d x %d", in->get_size(), f->n_frames, f->n_dims);
        return ESP_ERR_INVALID_SIZE;
    }
    /* Input is (1, frames, dims, 1) in NHWC: same element order as the row-major features. */
    float inv_scale = ldexpf(1.0f, -in->get_exponent());
    float lo = is_int16 ? -32768.0f : -128.0f;
    float hi = is_int16 ? 32767.0f : 127.0f;
    for (int i = 0; i < in->get_size(); i++) {
        float v = fminf(hi, fmaxf(lo, roundf(f->data[i] * inv_scale)));
        if (is_int16) {
            in->get_element_ptr<int16_t>()[i] = (int16_t)v;
        } else {
            in->get_element_ptr<int8_t>()[i] = (int8_t)v;
        }
    }

    s_model->run();

    dl::TensorBase *o = s_model->get_outputs().begin()->second;
    int n = o->get_size();
    float scale = ldexpf(1.0f, o->get_exponent());
    float best = -INFINITY;
    int best_i = 0;
    /* Logits are read straight from the output tensor: a stack copy of 4000+ floats would
     * overflow the 16 KB main task stack. */
    auto logit = [&](int i) -> float {
        switch (o->get_dtype()) {
        case dl::DATA_TYPE_INT8:
            return o->get_element_ptr<int8_t>()[i] * scale;
        case dl::DATA_TYPE_INT16:
            return o->get_element_ptr<int16_t>()[i] * scale;
        default:
            return o->get_element_ptr<float>()[i];
        }
    };
    for (int i = 0; i < n; i++) {
        float v = logit(i);
        if (v > best) {
            best = v;
            best_i = i;
        }
    }
    float denom = 0.0f;
    for (int i = 0; i < n; i++) {
        denom += expf(logit(i) - best);
    }
    out->cls = best_i;
    out->score = 1.0f / denom;
    return ESP_OK;
}

extern "C" esp_err_t asr_run(asr_id_t id, uint8_t model_index, const feature_out_t *features, asr_result_t *out)
{
    memset(out, 0, sizeof(*out));
    out->cls = -1;
    switch (id) {
    case ASR_NONE:
        return ESP_OK;
    case ASR_KWS:
        return run_kws(model_index, features, out);
    default:
        return ESP_ERR_NOT_SUPPORTED;
    }
}

extern "C" const char *asr_name(asr_id_t id)
{
    switch (id) {
    case ASR_NONE:
        return "none";
    case ASR_KWS:
        return "kws";
    default:
        return "unknown";
    }
}
