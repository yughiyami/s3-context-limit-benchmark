# Streaming speech-to-text on microcontroller-class devices (ESP32-S3 focus, Spanish)

Research date: 2026-10-15. Each claim names the source and says whether a number was **measured on hardware**, **measured on an emulator or simulator**, or **claimed or projected**. Hardware is named for every number.

## Q1. Smallest published streaming ASR model families: size, compute, WER

### Takeaway
The smallest open-vocabulary models with competitive accuracy are about 9–15M-parameter CTC or transducer Conformer variants: Conformer-CTC Small, Squeezeformer-XS and Zipformer-S. They reach about 3–4% WER on LibriSpeech test-clean and 7–9% on test-other. Whisper tiny/base and Moonshine tiny (27–74M) are 2–6x larger and use encoder-decoder autoregressive decoding. That puts them out of reach for real-time use on the ESP32-S3. Below about 1M parameters, only limited-vocabulary or command models exist.

### Cited Findings
- **Squeezeformer** (Kim et al., UC Berkeley, NeurIPS 2022). As tabulated in the Zipformer paper: Squeezeformer-XS has 9.0M params and 3.74 / 9.09 WER on LibriSpeech test-clean/test-other (CTC). Squeezeformer-S has 18.6M params and 3.08 / 7.47 WER. — [Squeezeformer, arXiv 2206.00888](https://arxiv.org/pdf/2206.00888); [Zipformer paper table, arXiv 2310.11230](https://arxiv.org/pdf/2310.11230)
- **Zipformer** (Yao et al., Xiaomi/k2-fsa, ICLR 2024). Zipformer-S beats every Squeezeformer variant on LibriSpeech WER with "much fewer parameters and FLOPs" (paper's claim). — [Zipformer, arXiv 2310.11230](https://arxiv.org/pdf/2310.11230)
- A community streaming Zipformer-small checkpoint has about 25M params with a CTC head and about 35M with a transducer head. With chunk=16 and left-context=128 it gets 8.15 / 16.91 WER (transducer) and 19.4 / 29.66 WER (CTC) on LibriSpeech. It was trained on mixed Chinese-English data, so these numbers are not comparable to the paper's results. — [HF pkufool/zipformer-small-streaming](https://huggingface.co/pkufool/zipformer-small-streaming)
- **Conformer-CTC Small (NVIDIA NeMo)**: about 13M params, 16 blocks, d_model=176, 4 heads, 1024 SentencePiece tokens. fp32 reference WER is 3.68 / 8.11 on LibriSpeech. — [Oído paper, arXiv 2610.13447](https://arxiv.org/html/2610.13447)
- **Arm Conformer-S**: 144-dim encoder, 16 layers, 4 heads, CTC, 128-token SentencePiece vocabulary, trained on LibriSpeech. fp32 WER is 6.43% on test-clean. int8 WER is not reported. — [Arm Community blog, "End-to-end int8 Conformer on Arm", Vilkin, Tawse, Sisodia, Gekov, Jan 21 2026](https://developer.arm.com/community/arm-community-blogs/b/internet-of-things-blog/posts/end-to-end-int8-conformer-on-arm-training-quantization-and-deployment-on-ethos-u85)
- **Tiny Transducer** (Zhang, Sun, Ma, ICASSP 2021): 0.9M params after SVD, DFSMN encoder with a Conv1d predictor. Only relative gains (9.1–20.5%) over a larger hybrid system are reported. No absolute WER and no MCU timing. — [arXiv 2101.06856](https://arxiv.org/abs/2101.06856)
- **Moonshine**: the docs list Moonshine Tiny Streaming at 34M params and 12.00% WER (English). Latency is 18 ms on a MacBook Pro, 69 ms on Linux x86 and 237 ms on a Raspberry Pi 5. The architecture is a sliding-window Transformer encoder with bounded local attention and an autoregressive decoder. The Moonshine v2 paper reports 50 ms latency for v2 Tiny and claims it is 5.8x faster than Whisper Tiny. — [Moonshine docs / available models](https://www.mintlify.com/moonshine-ai/moonshine/models/available-models); [Moonshine v2, arXiv 2602.12241](https://arxiv.org/pdf/2602.12241); [HF moonshine-streaming-small](https://huggingface.co/moonshine-ai/moonshine-streaming-small)
- Moonshine's Spanish model is a **non-streaming Base** model (58M params) listed at 4.33% WER. No Spanish tiny or streaming model was found. — [Moonshine available models](https://www.mintlify.com/moonshine-ai/moonshine/models/available-models); see also [Flavors of Moonshine, arXiv 2509.02523](https://papers.cool/arxiv/2509.02523)
- On the same Oído test harness, run on a laptop: Whisper tiny.en scores 6.26 / 15.93 on LibriSpeech, Moonshine tiny 5.00 / 12.13 and Vosk small 9.95 / 21.61. — [Oído, arXiv 2610.13447](https://arxiv.org/html/2610.13447)

### Inferences
- With 4x subsampling (25 encoder frames/s) and roughly 1 MAC per parameter per frame, a 13M Conformer needs about 0.3 GMAC per second of audio. This is my estimate, not a published figure. Whisper tiny (about 39M) and Moonshine tiny (about 27–34M) would need roughly 2–3x more, plus autoregressive decoder steps. Whisper also processes fixed 30 s windows, so it is not natively streaming.
- QuartzNet 5x5, Citrinet-small, Emformer and distilled wav2vec2/HuBERT were not covered with verified numbers in this session (see Gaps).

### Gaps
- No verified params, MACs or WER figures for QuartzNet 5x5, Citrinet-small, Emformer or distilled wav2vec2/HuBERT were retrieved.
- Whisper tiny/base parameter counts (commonly 39M and 74M; Radford et al., [arXiv 2212.04356](https://arxiv.org/abs/2212.04356)) were not re-fetched in this session.
- No MACs-per-second-of-audio figures are published for any of these models in the sources read.

## Q2. ASR systems that have actually run on MCUs (measured), separated from phone/RPi

### Takeaway
Only one result was found with **open-vocabulary ASR measured on an ESP32-S3**: Oído (arXiv, Oct 2026). It runs a 13M Conformer-CTC model at **RTF about 1.97 on one core**, so it is not real time. It reaches 3.70 / 8.23 WER on LibriSpeech, and a **Spanish** model reaches 10.6–15.5% WER. Espressif MultiNet runs in real time but only matches a fixed list of up to 300 English or Chinese commands and has no Spanish. Picovoice Cheetah, Vosk-small, Whisper and Moonshine are phone, RPi or desktop class.

### Cited Findings: MCU, measured on silicon
- **Oído** (Daniel Varela Sánchez, Guillermo Martín-Coello Juárez; Lokutor / Hashing Works S.L.L., Madrid). arXiv preprint 2610.13447, 9 Oct 2026, not peer reviewed. — [arXiv 2610.13447](https://arxiv.org/html/2610.13447)
  - Hardware: ESP32-S3-WROOM-1-N16R8 module (US$5.19), LX7 at 240 MHz with PIE SIMD, 512 KB SRAM, 8 MB octal PSRAM, 16 MB QSPI flash, no NPU. This is the same hardware as the target device.
  - Model: NeMo Conformer-CTC Small, about 13M params. Weights are 14.0 MB in int8 and 8.3 MB in int4. Weights are streamed from flash (XIP, 64 KB cache) and activations are per-frame dynamic int8.
  - Memory: the PSRAM working set is 1.9 MB for a 15 s utterance and 2.4 MB for 20 s (emulator). At least 125 KB of SRAM stays free on the board, or 72 KB with streaming caches.
  - **Measured RTF on the board (1 core, ESP-IDF 5.5.1)**:

    | Configuration | RTF |
    |---|---|
    | CTC int8 + LM (27 clips, range 1.91–2.02) | 1.97 |
    | CTC int4 + LM | 1.76 |
    | Transducer int8 | 1.89 |
    | Streaming, chunk C=32 | 1.96 |
    | Spanish, utterance mode | 2.06 |

  - The dual-core mode **gives wrong results on silicon** and is disabled. Perfect two-core parallelism would give RTF of about 1.1, but this is **a projection only**.
  - Compute: about 461 Mcycles per second of audio on the board (Table 8). Matrix products take 46.9% and attention 9.5%. The head plus LM beam search takes 8.7%, and log-mel 3.0%. The emulator puts it at about 220M instructions per second of audio. The authors say speed is limited by instruction issue (about 2 cycles per instruction), not flash bandwidth. Flash sustains about 30–40 MB/s, and their traffic model needs about 7.5 MB/s.
  - **WER on LibriSpeech** (test-clean / test-other):

    | Variant | WER |
    |---|---|
    | int8 greedy | 3.70 / 8.23 |
    | int8 + 1.3M GRU LM | 3.33 / 7.15 |
    | int4 QAT + LM | 3.78 / 8.43 |
    | Transducer int8 greedy | 2.99 / 6.67 |
    | Streaming C=32 + LM | 4.86 / 11.03 |
    | Streaming C=16 + LM | 6.14 / 13.23 |

  - Held-out English (int8 greedy / with LM): Common Voice 11.4 / 10.1, VoxPopuli 9.3 / 9.0, AMI 20.2 / 19.0, Earnings-22 22.4 / 20.8.
  - Noise robustness across 14 conditions: 6.7% average WER for the transducer, versus 12.1% for Whisper tiny.en.
  - Licenses: code is GPLv3. The int8 and Spanish models are CC-BY-4.0, and the int4 and streaming models are CC-BY-SA-4.0.
- **Espressif MultiNet** on ESP32-S3, vendor benchmark:

  | Model | Internal RAM | PSRAM |
  |---|---|---|
  | MN4 | 16.8 KB | 1866 KB |
  | MN4 Q8 | 10.5 KB | 1009 KB |
  | MN5 Q8 | 16 KB | 2310 KB |
  | MN6 | 32 KB | 4100 KB |
  | MN7 | 18 KB | 2920 KB |

  - Time per 32 ms frame is 11–18 ms (MN7: 11 ms), which is real time.
  - LibriSpeech WER: MN6-en 9.0 / 21.3, MN7-en 8.5 / 21.3. MN7-en command accuracy at 3 m is 97.2% in quiet, 92.3% with stationary noise and 90.6% with speech noise.
  - — [ESP-SR benchmark, ESP32-S3](https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/benchmark/README.html)
  - Supports **up to 300 Chinese or English commands**. Commands can be added without retraining. Models are mn5q8/mn6/mn7 in _cn and _en versions. — [esp-sr component README](https://components.espressif.com/components/espressif/esp-sr/versions/2.5.3/readme)
  - **No Spanish MultiNet model**: none appears in the changelogs, and an esp32.com forum request for French/Spanish (2023) was still unanswered in 2025. — [esp32.com thread](https://esp32.com/viewtopic.php?p=123284); [esp-sr changelog 2.6.0](https://components.espressif.com/components/espressif/esp-sr/versions/2.6.0/changelog)

### Cited Findings: MCU with an NPU (not comparable to the ESP32-S3)
- **Arm Conformer-S int8 on Ethos-U85-256**:
  - On the Corstone-320 FVP **simulator**: 206.4M NPU cycles for 15 s of audio, which is about 0.206 s at a hypothetical 1 GHz (RTF about 0.014, derived).
  - Method memory is 1.08 MB. Input is a fixed 15 s window, so it is not streaming.
  - It was demoed on an Alif Ensemble E8 board, but no timing on silicon was published.
  - — [Arm blog, Jan 2026](https://developer.arm.com/community/arm-community-blogs/b/internet-of-things-blog/posts/end-to-end-int8-conformer-on-arm-training-quantization-and-deployment-on-ethos-u85); [HF Arm/stt_en_conformer_executorch_small](https://huggingface.co/Arm/stt_en_conformer_executorch_small/blob/refs%2Fpr%2F1/README.md)
- Oído also cites an Arm wav2letter demo on Cortex-M55 + Ethos-U55, with no WER reported. — [Oído related work](https://arxiv.org/html/2610.13447)

### Cited Findings: phone, RPi or desktop class (not MCU)
- **Picovoice Cheetah/Leopard**: models are under 20 MB each and target resource-constrained devices "but not microcontrollers". Supported platforms include Android, iOS, Linux, macOS, Windows, RPi and browsers. Spanish is available, with commercial licensing for non-English languages. Picovoice's MCU products are only Porcupine (wake word) and Rhino (intent). — [Hackster.io launch coverage](https://hackster.io/news/picovoice-launches-on-device-speech-to-text-engines-cheetah-and-leopard-43b9d7a577b4); [Cheetah product page](https://picovoice.ai/products/voice/streaming-speech-to-text/); [Rhino MCU docs](https://picovoice.ai/docs/api/rhino-microcontroller/)
- **Vosk**: vosk-model-small-es-0.42 is 39 MB with 16.02 WER on CV test, 16.72 on MTEDx and 11.21 on MLS (Apache 2.0). It is labeled "for Android and RPi". vosk-model-small-en-us-0.15 is 40 MB with 9.85 WER on LibriSpeech test-clean. — [Vosk models page](https://alphacephei.com/vosk/models)
- **Moonshine Tiny Streaming**: 237 ms on a Raspberry Pi 5. No MCU port was found. — [Moonshine docs](https://www.mintlify.com/moonshine-ai/moonshine/models/available-models)

### Inferences
- Measured evidence says a 13M Conformer **fits** in the ESP32-S3's memory: flash holds the weights, PSRAM holds a few MB and SRAM a few hundred KB. But it runs at **about 2x slower than real time on one core**. Continuous call transcription would therefore fall behind unless:
  - dual-core works (projected RTF about 1.1, still marginal),
  - the model is shrunk 2–3x (for example 4–6M params), or
  - only VAD-selected speech is transcribed and backlog is tolerated.
- Sensory and Syntiant were not researched with verifiable sources in this session.

### Gaps
- No silicon-measured timing for an Ethos-U85 ASR run, and no Cortex-M4/M7 open-vocabulary ASR measurements, were found.
- Nothing was found on Sensory, Syntiant or RISC-V MCU ASR.
- The Oído paper does not report energy or power.

## Q3. Output units and on-device decoding (LM, lexicon, biasing)

### Takeaway
The working MCU system (Oído) uses **1024-piece SentencePiece BPE** with CTC. It adds CTC prefix beam search (beam 4) with shallow fusion of a 1.3M-param int8 GRU LM, which costs only 8.7% of cycles and cuts WER by about 10–15% relative. MultiNet uses fixed command-list decoding instead. No MCU source showed contextual biasing for domain words.

### Cited Findings
- Oído decoding:
  - CTC prefix beam search with beam 4, top-6 tokens per frame, LM weight 0.3 and token bonus 0.5.
  - The GRU LM has embedding size 192, hidden size 384, about 1.3M params and int8 per-row weights, sharing the 1024-token vocabulary.
  - The released LM is trained only on LibriSpeech LM text.
  - The transducer uses batched greedy search, with the joint network evaluated over up to 8 frames at once.
  - — [arXiv 2610.13447](https://arxiv.org/html/2610.13447)
- The NVIDIA Spanish Conformer-CTC Large uses a 1024-token SentencePiece vocabulary and lowercase Spanish output. — [NGC stt_es_conformer_ctc_large](https://catalog.ngc.nvidia.com/orgs/nvidia/teams/nemo/models/stt_es_conformer_ctc_large)
- Arm Conformer-S uses a 128-token unigram SentencePiece vocabulary. — [Arm blog](https://developer.arm.com/community/arm-community-blogs/b/internet-of-things-blog/posts/end-to-end-int8-conformer-on-arm-training-quantization-and-deployment-on-ethos-u85)
- MultiNet decodes against a user-defined list of up to 300 commands. — [esp-sr README](https://components.espressif.com/components/espressif/esp-sr/versions/2.5.3/readme); [ESP-SR benchmark](https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/benchmark/README.html)

### Inferences
- For fraud detection, a keyword-biased CTC decoder would likely do more per cycle than full transcription. Options include boosting BPE sequences for "transferencia", "código", "clave", "banco", "tarjeta" and similar terms, or simply scanning CTC posteriors for keyword paths. Oído's architecture would support this, since the beam search and LM hook already exist. This is not demonstrated in any source found.
- A smaller vocabulary (128–256 pieces) reduces the softmax/head cost but lengthens token sequences. No MCU ablation of this trade-off was found.

### Gaps
- No published MCU work on contextual biasing or keyword boosting, phoneme vs BPE ablations, or WFST/n-gram decoding on an MCU was found.

## Q4. Streaming specifics: chunk, look-ahead, latency, VAD, compute budget

### Takeaway
Oído streaming uses 1.28 s chunks (32 encoder frames), and dropping to 16 frames (0.64 s) costs about 1.3 / 2.2 WER points. Because RTF is about 2, final text arrives 4–11 s after clips of 3.6–10.6 s. The measured compute need is about 461 Mcycles per second of audio for a 13M Conformer, about 1.9x one LX7 core's 240 Mcycles/s.

### Cited Findings
- Chunked attention uses left context, with depthwise convolution limited to the chunk:

  | Chunk | WER (LibriSpeech, with LM) |
  |---|---|
  | C=32 (1.28 s) | 4.86 / 11.03 |
  | C=16 | 6.14 / 13.23 |

  — [arXiv 2610.13447](https://arxiv.org/html/2610.13447)
- Latency measured on the board:
  - Streaming: final text 4.1–11.1 s after clips of 3.6–10.6 s, versus 7.2–22.4 s in utterance mode.
  - A 4 s command in utterance mode returns text about 8.7 s after it ends, which includes a 0.8 s end-of-speech wait.
  - VAD is energy-based with hysteresis and a 0.8 s end-of-speech timeout.
  - — [arXiv 2610.13447](https://arxiv.org/html/2610.13447)
- Per-stage budget per second of audio (board): 216 Mcyc in matrix products, 44 Mcyc in attention and 40 Mcyc in head + beam/LM, 461 Mcyc in total. — [arXiv 2610.13447 Table 8](https://arxiv.org/html/2610.13447)
- Throughput references:
  - No official ESP-DL GOPS figure for the ESP32-S3 was found.
  - ESP-NN runs MobileNetV3-Small int8 in 729 ms on an ESP32-S3 at 240 MHz, versus 26,679 ms without it. — [ESP-NN README](https://components.espressif.com/components/espressif/esp-nn/versions/1.4.1/readme)
  - An independent measurement found int8 SIMD matmul about 2x faster than int16 because it accesses PSRAM half as often, and found large matrices quickly become limited by memory bandwidth. — [FreeDV, "Measuring ESP32-S3 performance for RADAE"](https://freedv.org/measuring-esp32-s3-performance-for-radae/)
- PIE supports 8-, 16- and 32-bit SIMD vector operations. — [Espressif blog, PIE introduction, Dec 2024](https://developer.espressif.com/blog/2024/12/pie-introduction/)

### Inferences
- The real-time budget is roughly 480 Mcycles/s with two cores, and practically less after audio capture, VAD and the application. An open-vocabulary model would have to come in under about 200–250 Mcyc per second of audio per core. Scaling linearly from Oído, that suggests an encoder of roughly 5–7M params, or the 13M model with working dual-core and faster kernels.
- MultiNet7's 11 ms per 32 ms frame (about 34% of one core) shows the headroom available to command-level models.

### Gaps
- No published MAC/s ceiling for ESP-DL int8 on the S3 was found.
- No published look-ahead or endpointing study on an MCU was found.
- No published results on 8 kHz telephone-band audio on an MCU were found.

## Q5. Spanish training data and small Spanish checkpoints

### Takeaway
Open Spanish data is plentiful:
- MLS es: CC BY 4.0, about 800 h after cleaning.
- Common Voice es: CC0.
- VoxPopuli es: about 110 h transcribed after cleaning.
- FLEURS.
- MSWC (CC-BY 4.0) for keywords.

**Telephone Spanish** is only available as LDC-licensed corpora (Fisher about 160 h, CALLHOME 20–38 h). The only **MCU-validated small Spanish checkpoint** is Oído's Spanish Conformer-CTC S (CC-BY-4.0). Vosk small-es (39 MB) is the main phone/RPi small option.

### Cited Findings
- **Oído Spanish model**:
  - Fine-tuned from the English weights with a new 1024-piece vocabulary and a re-initialized CTC head.
  - Trained on **2,492 h** of Common Voice, VoxPopuli, MLS and FLEURS, all CC0 or CC-BY. This includes 1,029 h of unvalidated CV clips, kept only where the NVIDIA large Spanish model agreed within 15% WER.
  - WER with LM: 13.3% on CV, 10.6% on MLS, 15.5% on VoxPopuli and 11.3% on FLEURS subsets. Whisper tiny (multilingual) gets 33.0 / 21.5 / 28.7 / 17.1 on the same subsets.
  - Measured on-board RTF is 2.06.
  - — [arXiv 2610.13447](https://arxiv.org/html/2610.13447)
- **NVIDIA stt_es_conformer_ctc_large**:
  - Fine-tuned from about 7,000 h of English to 1,340 h of Spanish (MCV7, MLS, VoxPopuli, Fisher).
  - WER: 17.5% on Fisher test, 20.7% on CALLHOME train, 21.6% on CALLHOME devtest and 23.3% on CALLHOME evltest.
  - Large model, not MCU-sized.
  - — [NGC model card](https://catalog.ngc.nvidia.com/orgs/nvidia/teams/nemo/models/stt_es_conformer_ctc_large)
- NeMo Spanish training subsets after cleaning: MLS es 801 h, VoxPopuli es 110 h, Fisher es 140 h. — [NGC stt_es_conformer_transducer_large](https://catalog.ngc.nvidia.com/orgs/nvidia/teams/nemo/models/stt_es_conformer_transducer_large)
- No `stt_es_conformer_ctc_small` NeMo checkpoint was found. — [NGC search results](https://catalog.ngc.nvidia.com/orgs/nvidia/teams/nemo/models/stt_es_conformer_ctc_large)
- **MLS** (Pratap, Xu, Sriram, Synnaeve, Collobert, Facebook AI, Interspeech 2020): CC BY 4.0, OpenSLR 94. The OpenSLR page gives no per-language hours. — [OpenSLR 94](https://www.openslr.org/94/); [arXiv 2012.03411](https://arxiv.org/abs/2012.03411)
- **Fisher Spanish** (LDC2010S01/T04): about 163 h of telephone speech from 136 Caribbean and non-Caribbean speakers, under the LDC User Agreement. — [LDC2010T04](https://Catalog.ldc.upenn.edu/LDC2010T04); [LDC2010S01](https://catalog.ldc.upenn.edu/LDC2010S01)
- **CALLHOME Spanish**: 120 telephone conversations under LDC licensing. Sources disagree on hours: about 38 h in the second edition, LDC2026S04, versus about 20 h in the older description. — [LDC2026S04](https://catalog.ldc.upenn.edu/LDC2026S04); [LDC96T17](https://catalog.ldc.upenn.edu/LDC96T17)
- **MSWC** (Mazumder et al., NeurIPS 2021 Datasets & Benchmarks): 50 languages, 344,286 keywords, about 6,601 h of 1 s clips derived from Common Voice, CC-BY 4.0. No Spanish-specific count was retrieved. — [NeurIPS 2021 paper](https://datasets-benchmarks-proceedings.neurips.cc/paper/2021/hash/fe131d7f5a6b38b23cc967316c13dae2-Abstract-round2.html)
- **Vosk small-es 0.42**: 39 MB, Apache 2.0, 16.02 WER on CV and 11.21 on MLS. — [Vosk models](https://alphacephei.com/vosk/models)

### Inferences
- For phone-call fraud, the domain mismatch matters. 8 kHz conversational telephone speech gets about 17–23% WER even with NVIDIA's *large* Spanish model on Fisher/CALLHOME. A 13M model trained on read speech (MLS, CV) will likely do considerably worse on calls. Fisher/CALLHOME fine-tuning would need an LDC license.
- Coqui STT Spanish checkpoints were not verified in this session.

### Gaps
- No exact Spanish hours were found for Common Voice es (by version) or VoxPopuli es.
- The VoxPopuli license was not confirmed in this session.
- Nothing was found on Coqui Spanish model status.
- No MCU ASR result on telephone-band Spanish exists in the sources found.
