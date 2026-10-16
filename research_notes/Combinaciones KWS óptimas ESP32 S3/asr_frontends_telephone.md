# Acoustic Front-Ends for Small On-Device ASR and Telephone-Channel Considerations (ESP32-S3, Spanish 8 kHz calls)

Scope note: about 18 tool calls. The primary PDFs I read directly (page images) were Zeghidour et al. 2018, Yu/Seltzer et al. 2013 (mixed bandwidth), Vu et al. 2019 (codec augmentation), and the MCXN947 KWS paper. I read LEAF, SincNet and SpecAugment as ar5iv HTML, and Whisper's audio.py from GitHub. Search-engine summaries that I could not open are marked "unverified".

## 1. MFCC vs log-mel vs PCEN vs learned front-ends (SincNet, LEAF, TD-filterbanks, raw CNN): WER, compute, int8

### Takeaway
On ASR, learned front-ends give small, consistent gains over log-mel when the setup is controlled. On WSJ the gain is about 0.3 to 0.9 absolute WER, and on TIMIT/DIRHA SincNet gains about 1 to 3 points. All of these results come from large (tens of millions of parameters) models trained on clean 16 kHz audio. I found no controlled study for tiny (<1 M parameter) streaming ASR models or int8-quantized front-ends. PCEN or learnable compression helps more consistently than learnable filters, especially for robustness or gain variation. For an ESP32-S3 thesis, a defensible comparison set is: log-mel (baseline), MFCC (log-mel plus DCT), log-mel with PCEN or sPCEN compression, and optionally one learned filterbank (SincNet or LEAF-style Gabor initialised to mel) that is frozen or folded into a fixed filterbank after training.

### Cited Findings
- **Zeghidour, Usunier, Synnaeve, Collobert, Dupoux, "End-to-End Speech Recognition From the Raw Waveform", Interspeech 2018.** WSJ open-vocabulary task, letter-based gated ConvNet (wav2letter-style, about 17 conv layers up to 1000 channels, 4-gram LM). Log mel-filterbank baseline: nov93-dev WER 9.5 and nov92-eval WER 6.6. Learnable gammatone (Hanning-fixed low-pass, instance norm): 9.1 / 5.9. Learnable scattering (Han-fixed, rand init): 8.5 / 5.7. A learnable pre-emphasis layer adds small gains (gammatone 9.0 / 5.7). Instance normalisation after log compression was critical: without it the gammatone learned front-end was 12.9 / 8.8 WER. The authors stress that the gains come under clean recording conditions. — [arXiv 1806.07098](https://arxiv.org/abs/1806.07098); [ISCA archive](https://www.isca-archive.org/interspeech_2018/zeghidour18_interspeech.html)
- **Zeghidour et al., "Learning Filterbanks from Raw Speech for Phone Recognition", ICASSP 2018 (arXiv 2017).** Time-domain filterbanks initialised to approximate mel filterbanks and fine-tuned jointly "consistently outperform" comparable mel-filterbank models on TIMIT across several architectures (abstract-level claim; I did not extract per-model numbers). — [arXiv 1711.01161](https://arxiv.org/abs/1711.01161)
- **Ravanelli & Bengio, "Speaker Recognition from Raw Waveform with SincNet" / "Speech and Speaker Recognition from Raw Waveform with SincNet" (SLT 2018 / arXiv 1812.05920).** ASR results: CNN-FBANK gives TIMIT PER 18.3% and DIRHA WER 40.1%. CNN-Raw gives 18.1% / 40.1%. SincNet-Raw gives 17.2% / 37.2%. No MFCC ASR baseline is reported. The first-layer parameter count is 2F for SincNet versus F×L for a standard CNN: 80 filters of length 251 is about 20k parameters for a CNN versus 160 for SincNet. — [arXiv 1812.05920 (ar5iv)](https://ar5iv.labs.arxiv.org/html/1812.05920)
- **Zeghidour, Teboul, de Chaumont Quitry, Tagliasacchi, "LEAF: A Learnable Frontend for Audio Classification", ICLR 2021.** Results are single-task accuracy (%), mel / TD-fbanks / SincNet / LEAF:
  - Speech Commands: 92.4 / 87.3 / 89.2 / 93.4
  - Language ID: 76.5 / 71.6 / 78.9 / 86.0
  - Speaker ID (VoxCeleb): 31.9 / 25.3 / 43.5 / 33.1
  - Average over 8 tasks: 73.9 / 72.9 / 73.1 / 76.9

  The compression ablation (Table 2) gives mel+log 73.9, mel+PCEN 76.4, mel+sPCEN 76.0, LEAF+log 74.6, LEAF+PCEN 76.4 and LEAF+sPCEN 76.9. Most of the gain therefore comes from replacing log with PCEN-type compression, not from learning the filters. Front-end parameter counts are mel 0, Mel-PCEN 256, SincNet 256, LEAF 448, TD-fbanks 51k and Wavegram 300k. The paper reports no FLOPs. LEAF was not evaluated on ASR WER. — [arXiv 2101.08596 (ar5iv)](https://ar5iv.labs.arxiv.org/html/2101.08596); [Google AI blog](https://ai.googleblog.com/2021/03/leaf-learnable-frontend-for-audio.html)
- **Wang, Getreuer, Hughes, Lyon, Saurous, "Trainable Frontend for Robust and Far-Field Keyword Spotting", ICASSP 2017.** PCEN replaces static log compression with AGC-like dynamic compression. On large rerecorded noisy and far-field KWS eval sets it "significantly improves" performance, and the trainable version adds further gains "without increasing model complexity or inference-time cost". I did not extract the false-reject numbers. — [arXiv 1607.05666](https://arxiv.org/abs/1607.05666)
- **Kürzinger et al., "Lightweight End-to-End Speech Recognition from Raw Audio Data Using Sinc-Convolutions" (Interspeech 2020).** This is a lightweight-ASR sinc front-end. Replacing log-compression activation with ReLU gave slightly worse WERs (11.0 / 10.9 dev/test), which supports keeping log compression in learned front-ends. I saw this in a search snippet only; the model size and dataset are not verified here. — [arXiv 2010.07597](https://arxiv.org/abs/2010.07597)
- **Yu, Seltzer, Li, Huang, Seide, "Feature Learning in Deep Neural Networks – Studies on Speech Recognition Tasks", ICLR 2013 workshop.** The mixed-bandwidth DNN used 29 log mel filterbank features with dynamic features rather than MFCC. Filterbank features let the missing 4–8 kHz band be treated as zero-padded missing features (see Q3). This is a practical argument for log-mel over MFCC: the DCT smears the band-limitation across all cepstra. — [arXiv 1301.3605](https://arxiv.org/abs/1301.3605)

### Inferences
- The reported learned-front-end gains (about 4–10% relative WER) are small compared with the gains from augmentation and matched-channel training (Q3/Q4: 20–50% relative). In a thesis with limited compute, channel matching should take priority over front-end novelty.
- SincNet, LEAF and TD-filterbanks all reduce to a fixed linear filterbank at inference if the filters are frozen after training. In principle a learned bank can be precomputed into an FFT-domain weight matrix, giving the same MCU cost as log-mel. Raw-waveform convolutions (TD-filterbanks with 400-tap filters at 8 kHz) are much more expensive on an MCU than FFT+mel. LEAF's Gaussian pooling and sPCEN add per-frame state.
- PCEN is cheap per frame: one IIR smoother per channel, plus a division and a power. It suits streaming because it is causal and replaces per-utterance CMVN. On an int8 pipeline, however, the power/root operations need float or LUTs. This is an inference from the PCEN definition and not a measured result.
- int8 behaviour: no paper found compares MFCC, log-mel and PCEN under int8 quantization of the input features. The thesis can contribute here.

### Gaps
- I found no published WER comparison of MFCC vs log-mel vs PCEN vs SincNet/LEAF for models under about 5 M parameters on ASR, and none on Spanish or 8 kHz data.
- I found no study of int8 or fixed-point quantization effects on learned front-ends. A University of Bologna work on integer-only MFCC is relevant: per a catalog snippet, the 32-bit integer version matches float accuracy, and the 16-bit version is about 3× faster and loses 0.6% KWS accuracy. It is unverified; I saw only the catalog entry. — [IEEE CAS catalog entry](https://catavault.ieee-cas.org/node/2709)
- I did not extract the PCEN false-reject numbers from Wang et al. 2017.

## 2. Standard configurations: mel bins, window/hop, Whisper normalisation, frame stacking, CMVN

### Takeaway
The de facto standard is a 25 ms window with a 10 ms hop. Mel bins are 80 for large ASR (SpecAugment/LAS, Whisper), 40 to 64 for small or KWS models, and fewer at 8 kHz (22 bands cover 0–4 kHz in Microsoft's 29-band split). Whisper uses N_FFT=400 and hop 160 at 16 kHz, 80 bins (128 in large-v3), log10, a dynamic-range clamp at max−8, and the affine map (x+4)/4. This is a per-utterance (per-30 s chunk) max normalisation, which is not streaming-friendly. Streaming models need global CMVN (fixed statistics) or an online or PCEN-style normalisation.

### Cited Findings
- Whisper `audio.py` constants: SAMPLE_RATE=16000, N_FFT=400 (25 ms), HOP_LENGTH=160 (10 ms), CHUNK_LENGTH=30 s. The normalisation is three steps:
  1. `clamp(mel, min=1e-10).log10()`
  2. `maximum(log_spec, log_spec.max() - 8.0)`
  3. `(log_spec + 4.0) / 4.0`

  The max is taken over the whole input chunk. — [openai/whisper audio.py](https://github.com/openai/whisper/blob/main/whisper/audio.py)
- SpecAugment experiments use 80-dimensional log-mel filterbanks plus delta and delta-delta for both LibriSpeech and Switchboard. — Park et al., "SpecAugment", Interspeech 2019, [arXiv 1904.08779](https://arxiv.org/abs/1904.08779)
- LEAF/SSL baselines use log-compressed mel filterbanks with 64 filters, a 25 ms window and a 10 ms stride. LEAF's own experiments use 40 filters. — [arXiv 2203.15519](https://arxiv.org/abs/2203.15519); [LEAF ar5iv](https://ar5iv.labs.arxiv.org/html/2101.08596)
- Mixed-bandwidth DNN: 29 log-mel bands, with 22 covering 0–4 kHz and 7 covering 4–8 kHz, plus dynamics. An 11-frame context window gives 29·3·11 = 957 inputs (frame stacking). Aurora-4 DNN: 24-dim log-mel with utterance-level mean normalisation plus Δ/ΔΔ, 11-frame context. — [Yu et al. arXiv 1301.3605](https://arxiv.org/abs/1301.3605)
- Raw-waveform models normalise the signal with per-sequence mean/variance normalisation, and instance normalisation after log compression is critical for learned filterbanks. — [Zeghidour et al. 2018](https://arxiv.org/abs/1806.07098)
- The MCXN947 KWS deployment uses an MFCC input of 98 frames × 20 coefficients (about a 1 s window), with a 27.6k-parameter CNN. — [arXiv 2506.08911](https://arxiv.org/abs/2506.08911)

### Inferences
- At 8 kHz with a 25 ms window, N_FFT=256 (200 samples zero-padded) is natural. 40 mel bins over 0–4 kHz already give narrow low-frequency bands. 64 or 80 bins over 4 kHz create near-empty or duplicated low bands, so 23–40 bins is the sensible range to compare.
- Whisper's max−8 clamp and global-chunk max are incompatible with low-latency streaming on an MCU. To reuse Whisper-style features, the max must be replaced with a running max or a fixed constant.
- Frame stacking with subsampling (e.g. stack 3 and stride 3, giving 30 ms frames) reduces encoder FLOPs about 3× and is common in streaming ASR. I found no direct citation for this in this session.

### Gaps
- I did not retrieve a primary source comparing global vs per-utterance vs online CMVN WER, such as Kaldi `apply-cmvn-online` or the WeNet/ESPnet global_cmvn docs. This remains a citation gap. Suggested sources are the Kaldi online decoding docs (kaldi-asr.org/doc/online_decoding.html) and the WeNet/ESPnet recipes.
- I found no study of 40 vs 64 vs 80 mel-bin WER on small models.

## 3. Telephone channel: 8 kHz vs 16 kHz, codecs, band-limited and mixed-bandwidth training, mismatch degradation

### Takeaway
Train/test bandwidth mismatch is catastrophic. A DNN trained only on 16 kHz audio and tested on downsampled 8 kHz nearly doubled WER (27.5 → 53.5%). Adding 8 kHz copies of part of the training set restored narrowband WER to 29.3% at a cost of only +0.8 WER on wideband. Codec-simulation augmentation of downsampled clean data gives 7–13 absolute WER reductions on real telephone test sets. Highly distorted codecs (GSM HR/FR, AMR-NB low rates, low-rate Opus/SILK) are the most useful to simulate; G.711 μ-law/A-law alone is known to be relatively benign.

### Cited Findings
- **Yu, Seltzer, Li, Huang, Seide (ICLR 2013 workshop), summarising Li, Yu, Huang, Gong (IEEE SLT 2012).** Mobile voice search, 7-layer × 2048 DNN, narrowband obtained by downsampling.

  | Training data | 16 kHz test WER | 8 kHz test WER |
  |---|---|---|
  | 16 kHz VS-1 + 16 kHz VS-2 | 27.5% | 53.5% |
  | 16 kHz VS-1 + 8 kHz VS-2 | 28.3% | 29.3% |

  The KL divergence between narrowband and wideband posteriors dropped from 2.03 to 0.22 with mixed-bandwidth training. — [arXiv 1301.3605](https://arxiv.org/abs/1301.3605); [Microsoft Research SLT 2012 page](https://www.microsoft.com/en-us/research/?p=164048)
- In the same paper, an Aurora-4 DNN trained on clean-only data degrades to an average WER of 30.6% across noise and channel conditions, compared with 13.4% when multi-condition trained. Channel-only distortion gives 8.9% with multi-condition training. — [arXiv 1301.3605](https://arxiv.org/abs/1301.3605)
- **Vu, Zeng, Xu, Chng, "Audio Codec Simulation based Data Augmentation for Telephony Speech Recognition", APSIPA ASC 2019.**
  - Setup: about 100 h SEAME (English–Mandarin) downsampled to 8 kHz; Kaldi TDNN-F (13 layers × 1024); 3-way speed perturbation in all systems.
  - Codecs simulated with FFmpeg (27 in total): G.726, GSM 06.10 FR, GSM 06.20 HR, AMR-NB at 4.75–12.2 kbps, Opus/SILK at 4.5–32 kbps, G.722, G.723.1, G.729, G.711, Codec2, CVSD, and others.
  - Real telephony test WER, baseline vs the highly distorted codec model (HighDC):

    | Test set | Baseline WER | HighDC WER |
    |---|---|---|
    | FreeTalk-2016 | 64.78 | 55.09 |
    | CallCenter | 62.59 | 53.30 |
    | FreeTalk-2019 | 65.61 | 52.83 |
    | Daily-Conversation | 69.02 | 61.74 |

  - The mixed-codec model (MixCodec) gives 55.64 / 53.63 / 53.64 / 62.52, close to HighDC and more robust. The minor-distortion model gives smaller gains.
  - Clean dev WER rises slightly with codec training (Dev_sge 26.79 → 28.51).
  - Related work cited in the paper: GSM FR and MPEG below 32 kbps significantly degrade ASR, while G.711 and G.723.1 do not.

  — [APSIPA 2019 PDF](http://www.apsipa.org/proceedings/2019/pdfs/216.pdf)
- **Basu et al., "Factors affecting ASR performance: A study using state of the art ASR models in Indic Languages", arXiv June 2026.** It studies telephone codecs, bit depth, resampling and noise on Hindi with several open-source ASR models. A search snippet says 2G GSM-like narrowband degrades WER significantly while 3G–5G wideband and Opus stay near the clean baseline. I could not see the numeric tables (abstract page only), so this is unverified. — [arXiv 2606.09335](https://arxiv.org/abs/2606.09335)
- **Kleynhans/Coetzee et al. (arXiv 2202.07219), "Multi-style Training for South African Call Centre Audio".** 8 kHz call-centre audio hurts ASR somewhat relative to wideband; multi-style training is used. This comes from a snippet; I did not verify the numbers. — [arXiv 2202.07219](https://arxiv.org/abs/2202.07219)
- Bandwidth-embedding approaches exist for mixed-bandwidth E2E ASR. — [arXiv 1909.02667, "Bandwidth Embeddings for Mixed-bandwidth Speech Recognition"](https://arxiv.org/abs/1909.02667). Not read in detail.

### Inferences
- For the ESP32-S3 thesis, train directly at 8 kHz. Process any 16 kHz Spanish corpora (Common Voice, MLS) by downsampling to 8 kHz, then applying a random codec chain (G.711 μ-law/A-law, AMR-NB 4.75–12.2, GSM FR/HR, low-rate Opus/SILK), plus optional packet loss. Never train at 16 kHz and test on calls: the Microsoft result indicates WER can nearly double.
- Log-mel lets 8/16 kHz mixing be handled by zero-padding the upper bands. A pure 8 kHz model avoids the issue and halves FFT cost.
- The real target channel matters. If the ESP32 captures audio from the phone's analogue earpiece or line-out, the channel is already decoded narrowband (AMR/G.711 after network transcoding) and passes through an analogue path. This argues for adding codec simulation and a random EQ/band-pass (300–3400 Hz) in training.

### Gaps
- I found no Spanish telephone ASR WER figure for 16 kHz-trained vs 8 kHz-trained small models. Fisher Spanish / CALLHOME Spanish recipes (Kaldi `fisher_callhome_spanish`) would be the reference but were not fetched.
- I found no peer-reviewed per-codec WER table for AMR-NB vs G.711 vs Opus on a modern E2E model; the APSIPA paper groups codecs by distortion class.
- The 34% WER floor claim for 16 kHz models on 8 kHz clinical telephony appears only in a vendor blog and is unverified. — [Gnani blog](https://gnani.ai/resources/research/how-we-train-acoustic-models-on-14-million-hours-of-telephonic-speech)

## 4. Robustness augmentation: SpecAugment, speed perturbation, MUSAN noise, RIR

### Takeaway
SpecAugment and 3-way speed perturbation are near-universal and cheap. SpecAugment cut Switchboard 300 h CallHome WER from 19.4 to 14.0 (with LM) on a large LAS model. The narrowband Switchboard policies are milder in the time dimension (W=40, T=70, p=0.2) than the LibriSpeech policies. Speed perturbation (0.9/1.0/1.1) gives about 4.3% relative WER improvement on average. For small models, SpecAugment masks should be scaled down, because over-regularisation hurts low-capacity networks (inference, not measured).

### Cited Findings
- **Park, Chan, Zhang, Chiu, Zoph, Cubuk, Le, "SpecAugment", Interspeech 2019.** Policies (W, F, mF, T, p, mT):

  | Policy | W | F | mF | T | p | mT |
  |---|---|---|---|---|---|---|
  | LB | 80 | 27 | 1 | 100 | 1.0 | 1 |
  | LD | 80 | 27 | 2 | 100 | 1.0 | 2 |
  | SM (Switchboard mild) | 40 | 15 | 2 | 70 | 0.2 | 2 |
  | SS (Switchboard strong) | 40 | 27 | 2 | 70 | 0.2 | 2 |

  WER results:

  | Corpus | System | No LM | With LM |
  |---|---|---|---|
  | LibriSpeech 960 h (test-clean / test-other) | baseline LAS | 4.1 / 12.5 | 3.2 / 9.8 |
  | | + SpecAugment | 2.8 / 6.8 | 2.5 / 5.8 |
  | Switchboard 300 h (SWBD / CallHome) | baseline | 11.2 / 21.6 | 10.9 / 19.4 |
  | | + SM | 7.2 / 14.6 | 6.8 / 14.1 |

  The models are large LAS networks. — [arXiv 1904.08779](https://arxiv.org/abs/1904.08779)
- **Ko, Peddinti, Povey, Khudanpur, "Audio Augmentation for Speech Recognition", Interspeech 2015.** Speed perturbation at factors 0.9, 1.0 and 1.1 gives an average relative WER improvement of 4.3% across 4 tasks with 100–960 h of training data. — [ISCA archive](https://www.isca-archive.org/interspeech_2015/ko15_interspeech.html)
- In the APSIPA telephony study, adding speed perturbation on top of codec augmentation helped only a little and inconsistently on real telephone data. For example, HighDC vs HighDC-SP on CallCenter was 53.30 vs 53.07, while FreeTalk-2016 went from 55.09 to 56.54. — [APSIPA 2019](http://www.apsipa.org/proceedings/2019/pdfs/216.pdf)
- Multi-condition training on Aurora-4 (noise at 10–20 dB SNR, 6 noise types, secondary microphones) gives an average WER of 13.4% vs 30.6% for clean-only training. — [Yu et al. arXiv 1301.3605](https://arxiv.org/abs/1301.3605)

### Inferences
- Recommended augmentation stack for a telephone-Spanish tiny model:
  1. Speed perturbation at 0.9, 1.0 and 1.1.
  2. Additive noise, MUSAN-style, at about 0–20 dB SNR.
  3. Optional RIR.
  4. Codec simulation, after noise, to match the real order of the channel.
  5. SpecAugment with an SM-like policy and reduced F and T for 23–40 bins (e.g. F≈7–10).

### Gaps
- I did not retrieve primary sources this session for MUSAN (Snyder, Chen, Povey 2015, arXiv 1510.08484) or simulated RIR (Ko et al., ICASSP 2017, "A study on data augmentation of reverberant speech for robust speech recognition"). Typical settings could not be verified and should be checked before citing.
- I found no study of SpecAugment strength vs model size for sub-1 M-parameter ASR models.

## 5. Cost of front-ends on MCUs (FFT, mel matrix, DCT) vs the model; Cortex-M / ESP32 measurements

### Takeaway
On ESP32-S3, a 256-point complex FFT costs about 20k cycles and a 512-point FFT about 45k cycles with ESP-DSP's optimised routines. At 240 MHz that is about 0.08–0.19 ms per frame, or about 1–2% of a single core at 100 frames/s. The mel matrix-vector product (sparse, about 2×N_FFT/2 MACs) and the DCT (40×13 MACs) are smaller still. Measured MFCC cost on Cortex-M33 is about 0.43 ms per frame. Front-end cost can dominate for tiny KWS models on NPUs, but it is negligible for a streaming ASR encoder that does millions of MACs per frame. Exceptions are raw-waveform convolution front-ends and poorly optimised or float-emulated code.

### Cited Findings
- **Espressif ESP-DSP benchmarks (documentation).** `dsps_fft2r_fc32` on ESP32-S3 takes 20,139 cycles for 256 points, 44,594 for 512 points and 97,847 for 1024 points (complex FFT, optimised assembly, O2). — [ESP-DSP benchmarks](https://docs.espressif.com/projects/esp-dsp/en/latest/esp-dsp-benchmarks.html)
- **Espressif `gmf_fft` component.** A 512-point real FFT on ESP32-S3 takes 277 µs forward and 271 µs inverse; the HP variants take 491 and 507 µs. This is a different library, measured in time rather than cycles. — [gmf_fft readme](https://components.espressif.com/components/espressif/gmf_fft)
- **"Implementing Keyword Spotting on the MCUX947 Microcontroller with Integrated NPU", arXiv 2506.08911 (2025).**
  - MFCC extraction averages 431 µs per frame on Cortex-M33.
  - Model: a 27.6k-parameter CNN on 98×20 MFCC.
  - Inference: 228.2 ms for the int8 model on Cortex-M33 vs 3.847 ms on the NPU, a 59× speedup.
  - int8 QAT cut model size from 383,674 to 35,744 bytes, and accuracy fell from 99.14% to 97.06%.

  — [arXiv 2506.08911](https://arxiv.org/abs/2506.08911)
- **Alif Semiconductor KWS note (vendor).** MFCC preprocessing on Cortex-M55 ranged from 14.6 to 21.9 ms depending on toolchain and flags, compared with 3.35 ms Ethos-U55 inference, so preprocessing can dominate. Incremental MFCC, which computes only new frames, roughly halves DSP time with 50% overlap reuse. — [Alif Semiconductor](https://alifsemi.com/technology-insights/kws-mcu-npu-fast-low-power-inference/)
- **"End-to-End Efficiency in Keyword Spotting: A System-Level Approach for Embedded Microcontrollers", arXiv 2509.07051 (2025).** It benchmarks the MFCC plus inference pipeline on STM32 N6/H7/U5. The specific numbers were not extracted. — [arXiv 2509.07051](https://arxiv.org/abs/2509.07051)
- **arXiv 2208.02765, KWS on low-power edge MCUs.** A search snippet reports an STM32F767 pipeline with a 40-band mel filterbank and log in float32 taking about 6 ms in total. Unverified. — [arXiv 2208.02765](https://arxiv.org/abs/2208.02765)
- **Hello Edge (Zhang, Suda, Lai, Chandra 2017)** is the canonical KWS-on-Cortex-M reference using MFCC (cited by 2506.08911). — [arXiv 1711.07128](https://arxiv.org/abs/1711.07128)

### Inferences
- Rough budget at 8 kHz with a 25 ms/10 ms framing and a 256-point FFT on ESP32-S3: FFT about 20k cycles, power spectrum about 0.3k, 40-band triangular mel about 0.3–0.5k MACs, log about 40 calls, DCT (MFCC) 40×13 = 520 MACs. That is about 25k cycles per frame, or 2.5 Mcycles/s, about 1% of one 240 MHz core. A learned time-domain front-end (e.g. 40 filters × 200 taps at 8 kHz, computed every sample and then pooled) is about 64 MMAC/s, roughly 25× more than FFT+mel. SincNet/LEAF therefore only make sense on MCU if converted to a frequency-domain bank or applied with stride.
- MFCC's DCT costs almost nothing extra. The choice between MFCC and log-mel should be decided on accuracy and int8 friendliness: MFCC decorrelates, which suits small dense layers, while log-mel keeps locality, which suits conv/SpecAugment. It should not be decided on compute.
- For int8 models, quantise the input features with a fixed global scale (global CMVN then clamp). Per-utterance or max-relative (Whisper-style) normalisation makes the input quantisation scale input-dependent.

### Gaps
- I found no published measurement of the full log-mel/MFCC front-end on ESP32-S3 itself; only FFT cycles are available. ESP-SR's AFE/MFCC timings were not found.
- I found no measurement of PCEN cost on an MCU.
