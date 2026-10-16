# Fraud / scam / vishing call detection from speech transcripts, and how it is evaluated

Note on provenance: items marked [fetched] were read in full or in abstract form during this research session (2026-10-15). Items marked [search-snippet] come from search-result summaries only. Items marked [background] are well-known references cited from prior knowledge; their URLs were not re-opened in this session, so the report writer should verify them before citing numbers.

## 1. Papers, systems, datasets and reported metrics for scam/vishing call detection

### Takeaway
Most academic work (2023-2026) classifies call transcripts with classical text classifiers or LLMs; reported F1 is near-perfect on synthetic data but collapses on real calls, so data provenance matters more than model choice. There is no public Spanish-language scam-call transcript corpus that this search could find; the closest multilingual resource (VISHGUARD) is English/French/Arabic.

### Cited Findings
**Academic papers and datasets**
- Shen, Wang, Zhang, Ngai, Fu (Hong Kong PolyU and others), "Combating Phone Scams with LLM-based Detection: Where Do We Stand?", arXiv:2409.11643, 2024. Compares public synthetic scam-dialogue datasets (SC, SD, MASC on Hugging Face) with "Our-Real" (transcribed YouTube recordings of real fraud calls) and "Our-Synt" (generated with Claude-3.5). A Random Forest scored >=0.99 on public synthetic sets and Our-Real, but on keyword-laden Our-Synt accuracy fell to 0.53 and recall to 0.16, which the authors read as keyword reliance. LLMs (GPT-4, GPT-4o, GLM4, Doubao, ERNIE): precision >0.98 on real data but recall as low as 0.72. Dataset sizes and language are not stated in the main text [fetched] — [arXiv 2409.11643](https://arxiv.org/html/2409.11643)
- Shen, Yan, Zhang, Luo, Ngai, Fu, "'It Warned Me Just at the Right Moment': Exploring LLM-based Real-time Detection of Phone Scams", arXiv:2502.03964, Feb 2025 (cs.HC/cs.CR; no peer-reviewed venue listed). Chinese data, real (YouTube, transcribed by speech-to-text) and synthetic. The model is queried after every turn (RT = FRAUD/SAFE; UNC adds UNCERTAIN). Real-data RT accuracy 0.97-1.00, F1 0.96-1.00; synthetic RT precision drops to 0.70-0.77 for most models (GPT-4 0.77, GPT-4o 0.76, GLM4 0.70, ERNIE 0.70; Doubao 0.94). UNC raises precision but lowers recall to about 0.90-0.98 and delays alerts. No WER or ASR error analysis is reported, and dataset sizes are not given [fetched] — [arXiv 2502.03964 HTML](https://arxiv.org/html/2502.03964v1)
- Traister et al. (scam.ai), "A Corpus of Real Scam- and Spam-Call Conversations from an Active Voice-Agent Honeypot", arXiv:2609.29528, Aug 2026. 10,015 inbound English (U.S.) calls (28 May-20 Jul 2026), 6,601 with >=2 turns, about 895 h of audio, 328,869 turns. Public release: 1,000 calls (500 scam / 500 spam). Key result: TF-IDF with LR/SVM/RF reached ROC-AUC and F1 = 1.00 on synthetic BothBosu dialogues, but applied unchanged to real calls ROC-AUC was 0.75-0.78 and **F1 fell to 0.02-0.40** (precision collapse). It uses streaming STT without naming the system or reporting WER [fetched] — [arXiv 2609.29528](https://arxiv.org/html/2609.29528)
- Wang et al. (China Mobile Internet Co. and others), "TeleAntiFraud-28k: An Audio-Text Slow-Thinking Dataset for Telecom Fraud Detection", arXiv:2503.24115, Mar 2025. 28,511 Chinese audio-text pairs, more than 307 h. Built from ASR-transcribed real recordings that were anonymized and **re-synthesized with TTS**, plus LLM self-instruct expansion and multi-agent adversarial synthesis. Three tasks: scenario classification, fraud detection, fraud-type classification [search-snippet] — [arXiv 2503.24115](https://arxiv.org/html/2503.24115v4)
- "Vishing-Tactics-Bench: Forecasting Exploitation Trajectories in Voice Phishing Calls", arXiv:2609.07151, 2026. Utterance-level tactic labels for 35,340 scammer utterances across 5,645 synthetic Chinese calls derived from TeleAntiFraud-28k [search-snippet] — [arXiv 2609.07151](https://arxiv.org/html/2609.07151)
- "Talking Like a Phisher: LLM-Based Attacks on Voice Phishing Classifiers", arXiv:2507.16291, 2025. Korean KorCCViD v1.3 balanced subset (609 vishing / 609 non-vishing transcripts); LLM-rewritten scam transcripts evade ML classifiers. This is evidence that keyword/BoW detectors are adversarially fragile [search-snippet] — [arXiv 2507.16291](https://arxiv.org/html/2507.16291)
- A 2026 arXiv paper introduces a Turkish multi-modal dataset of 100 aligned audio-transcript scam/benign pairs. The authors warn that the high F1 may not generalize because the set is small [search-snippet] — [arXiv 2606.24523](https://arxiv.org/pdf/2606.24523)
- "An analysis of scam baiting calls: Identifying and extracting scam stages and scripts", arXiv:2307.01965, 2023. Scam-baiting transcripts used to analyze stages and scripts [search-snippet] — [arXiv 2307.01965](https://arxiv.org/pdf/2307.01965)
- VISHGUARD, "A Multilingual Behavioral Speech Dataset for Vishing and Social Engineering Detection", *Scientific Data* (Nature), 2026. 3,000 simulated calls in English, French and Modern Standard Arabic, balanced fraud/legit. Annotated with persuasion strategy, interaction markers and emotional tone. **Audio is TTS-generated; no Spanish** [search-snippet; full page paywall-redirected] — [Nature Sci Data](https://www.nature.com/articles/s41597-026-07724-z)

**Industry systems**
- Google Scam Detection for calls (Pixel Phone app, beta Nov 2024): Gemini Nano on Pixel 9 and "other on-device ML models" on Pixel 6-8a detect conversational scam patterns (for example, a bank impersonator urgently asking for money). Audio and transcripts are processed on-device and not stored or sent. It is off by default, gives audio/haptic/visual alerts, and started U.S.-only, English [search-snippet] — [Google blog](https://blog.google/security/new-ai-powered-scam-detection-features/); [Help Net Security](https://www.helpnetsecurity.com/2024/11/14/android-scam-detection/)
- Feb 2026: call Scam Detection expanded to Samsung Galaxy S26 (U.S.). Pixel availability: US, AU, CA, IN, IE, UK. The message (not call) scam detection supports Spanish among 20+ countries/languages. No source confirmed Spanish support for **call** detection [search-snippet] — [Google Android security blog](https://blog.google/security/staying-one-step-ahead-strengthening-androids-lead-in-scam-protection/); [TechRepublic](https://www.techrepublic.com/article/news-google-gemini-scam-detection-android-samsung-expansion/)
- India rollout of call detection: Pixel 9 only, English only at launch [search-snippet] — [Storyboard18](https://www.storyboard18.com/amp/digital/google-rolls-out-on-device-scam-detection-in-india-as-digital-fraud-losses-top-%e2%82%b970-billion-84553.htm)

**Spanish / Latin American**
- No public Spanish scam-call transcript corpus was found. The closest Spanish-language item is a master's thesis (TFM) at Universidad Europea de Madrid (Aroa Ruiz Castelló) comparing XGBoost/RF/LR/SVC for telecom fraud on a **synthetic tabular** dataset (XGBoost best). It is not speech/transcript based [search-snippet] — [TFM UEM](https://titula.universidadeuropea.com/bitstream/handle/20.500.12880/13566/TFM_Aroa_Ruiz_Castello.pdf?sequence=1&isAllowed=y)
- An Argentine venue (ASAID, Simposio Argentino de IA y Ciencia de Datos 2024, Idiap paper by Thompson) appeared on early-detection topics, and UNSL (Universidad Nacional de San Luis, Argentina) published early-risk detection in Spanish (MentalRiskES 2023). This is Latin American work on *early text classification*, not on fraud [search-snippet] — [UNSL MentalRiskES 2023, arXiv 2310.20003](https://arxiv.org/pdf/2310.20003); [Idiap/ASAID 2024](https://publications.idiap.ch/attachments/papers/2024/Thompson_ASAID-SIMPOSIOARGENTINODEINTELIGENCIAARTIFICIALYCIENCIASDEDATOS_2024.pdf)

### Inferences
- A Spanish thesis would be among the first to report scam-call detection on Spanish speech. It will likely have to build its own test set, and it should report results separately for real vs synthetic calls, because the literature shows they diverge dramatically (F1 1.00 vs 0.02-0.40).
- Keyword/BoW detectors look excellent on synthetic data because synthetic scams over-use canonical keywords (the 2409.11643 Our-Synt result, the 2609.29528 transfer result, the 2507.16291 adversarial rewrite result). A reviewer will expect an adversarial or paraphrase test and a hard-negative set of legitimate calls that mention "banco", "pago", "código" and similar words.
- Google's production system uses an on-device LLM (Gemini Nano). This sets the industry reference, but it is far above ESP32-S3 capacity, which motivates a small-classifier design.

### Gaps
- No Spanish or Latin American scam-call speech dataset was found. Samsung native and Truecaller scam-call AI details were not found in primary sources.
- Exact sizes for the 2502.03964 and 2409.11643 datasets are not in their main text.
- Google has not published precision/recall for Pixel Scam Detection.
- VISHGUARD's baseline metrics were not retrievable (paywall redirect).

## 2. ASR quality (WER) vs downstream detection / SLU performance

### Takeaway
Downstream intent accuracy degrades monotonically with WER, and errors concentrate on content words (nouns/verbs) that carry intent. WER alone is a weak predictor of SLU accuracy, and semantic metrics (SemDist) correlate better. No source gives a universal WER threshold for "detection still works", so it must be measured empirically for each task.

### Cited Findings
- ASR-GLUE (Feng et al., arXiv:2108.13048, 2021; Interspeech 2022 follow-up): six NLU tasks with speech at controlled noise levels. Accuracy falls as WER rises. Audio-level augmentation restored the best model's noisy-data accuracy from 62.39% to 78.62%, while humans keep about 90.13% on the same ASR-noisy input [search-snippet] — [ASR-GLUE arXiv](https://arxiv.org/pdf/2108.13048); [Interspeech 2022](https://www.isca-archive.org/interspeech_2022/feng22c_interspeech.pdf)
- ASR errors fall mainly on verbs and nouns, and on intent-bearing words in Audio-SNIPS [search-snippet] — [PMC8877647, Improved Spoken Language Representation for Intent Understanding](https://pmc.ncbi.nlm.nih.gov/articles/PMC8877647/)
- Confusion2Vec (Shivakumar & Georgiou, USC SAIL, arXiv:1904.03576, Interspeech 2019): acoustic-confusion word embeddings cut intent classification error by 20.84% and robustness degradation (clean to ASR) by 37.48% relative to prior SOTA [search-snippet] — [arXiv 1904.03576](https://arxiv.org/pdf/1904.03576)
- Phoneme representations make text classifiers robust to ASR errors (SIGIR 2020) [search-snippet] — [ACM DL](https://dl.acm.org/doi/pdf/10.1145/3397271.3401050)
- Kim et al. (Facebook AI), "Semantic Distance: A New Metric for ASR Performance Analysis Towards SLU", Interspeech 2021, arXiv:2104.02138. WER only measures literal correctness. SemDist (RoBERTa sentence-embedding cosine distance) correlates better with intent recognition, semantic parsing and NER than WER does. Rugayan et al. (Interspeech 2023) propose Aligned Semantic Distance [search-snippet] — [ISCA Archive](https://www.isca-archive.org/interspeech_2021/kim21e_interspeech.html); [Rugayan 2023](https://www.isca-archive.org/interspeech_2023/rugayan23_interspeech.pdf)
- 2609.29528 notes that its real-call transcripts contain recognition errors but does not quantify WER. 2502.03964 likewise uses STT without WER. The fraud-detection literature found here **does not report WER-vs-detection curves** [fetched] — [arXiv 2609.29528](https://arxiv.org/html/2609.29528); [arXiv 2502.03964](https://arxiv.org/html/2502.03964v1)
- [background] SLUE benchmark (Shon et al., ICASSP 2022) and SLURP (Bastianelli et al., EMNLP 2020) report pipeline vs E2E SLU and the relationship to ASR WER. Not re-verified this session — [SLUE arXiv 2111.10367](https://arxiv.org/abs/2111.10367); [SLURP ACL Anthology](https://aclanthology.org/2020.emnlp-main.588/)

### Inferences
- For the thesis: run the detector on (a) reference transcripts, (b) ASR transcripts at several ASR settings (model size, quantization, 8 kHz), and optionally (c) transcripts with simulated word errors at controlled WER (5/10/20/30/40%). Plot detection F1/recall vs WER, and report SemDist or keyword-recall (the fraction of fraud-indicative keywords correctly recognized) alongside WER. Keyword-recall is closer to what a KWS/BoW detector needs than global WER.
- Training the classifier on ASR outputs, or on simulated-error text, rather than on clean text is the standard mitigation (ASR-GLUE, Confusion2Vec).

### Gaps
- No paper found that states a minimum WER at which scam detection still works. No WER-vs-F1 curve for fraud detection exists in the sources found, which is a clear contribution opportunity.
- Spanish-specific SLU-vs-WER studies were not found.

## 3. Early / online detection: methods and metrics

### Takeaway
Scam work evaluates per-turn decisions (the turn index at first alert) and discusses a recall-vs-timeliness trade-off without a standard metric. The established earliness metrics come from early-risk-detection research (CLEF eRisk): ERDE_o and latency-weighted F1. Streaming SLU work reports early spotting and latency in ms.

### Cited Findings
- 2502.03964 runs the LLM after each speaker turn and reports example alert turns (police-impersonation scam flagged at utterance 6 by RT and 10 by UNC; false alarm on a flight-rebooking call at utterance 15). It explores a "trade-off between recall and timeliness" but reports no aggregate earliness metric [fetched] — [arXiv 2502.03964](https://arxiv.org/html/2502.03964v1)
- 2609.29528 states that predicting from only the caller's opening turns is harder than whole-call detection and that the corpus supports this, but reports no early-detection results [fetched] — [arXiv 2609.29528](https://arxiv.org/html/2609.29528)
- ERDE_o (Losada & Crestani, CLEF 2016) penalizes correct positive decisions with a sigmoid latency cost around deadline o (ERDE5, ERDE50). Latency-weighted F1 (Sadeque et al., WSDM 2018): F_latency = F1 x speed, where speed = 1 - median(penalty(k)) over true positives, and penalty = 0.5 at the median item count. It was designed to fix ERDE's dependence on absolute message counts [search-snippet] — [arXiv 2503.06627 (early detection of sexual predators, turn-level)](https://arxiv.org/pdf/2503.06627); [UNSL eRisk 2024, arXiv 2410.17963](https://arxiv.org/pdf/2410.17963); [eRisk 2026, arXiv 2609.08161](https://arxiv.org/pdf/2609.08161)
- "Revisiting Early Detection of Sexual Predators via Turn-level Optimization" (arXiv:2503.06627, 2025) is a conversation-level early-detection analogue that uses turn-level decisions and latency-weighted F1. It is the closest methodological template for conversations [search-snippet] — [arXiv 2503.06627](https://arxiv.org/pdf/2503.06627)
- Potdar et al., "A Streaming End-to-End Framework for SLU", IJCAI 2021 (arXiv:2105.10042): a unidirectional RNN-CTC detects intents once enough evidence has accumulated, with about 97% intent accuracy on Fluent Speech Commands in multi-intent settings. It analyzes where in the utterance intents are spotted [search-snippet] — [IJCAI 2021](https://www.ijcai.org/proceedings/2021/0538.pdf)
- Shivakumar et al., "RNN based incremental online SLU", SLT 2021 (USC SAIL). Benefits: low latency, early intent detection, independence from ASR end-pointing. A multi-task model detects earlier than an online baseline [search-snippet] — [SAIL PDF](https://sail.usc.edu/publications/files/Shivakumar-SLT2021.pdf)
- Streaming intended-query detection (Google, arXiv:2208.13322): uses early partial recognition results, with 22% relative EER improvement and 600 ms latency improvement [search-snippet] — [arXiv 2208.13322](https://arxiv.org/pdf/2208.13322)
- UNSL (Argentina) at MentalRiskES 2023: early detection **in Spanish**, a Latin American precedent for earliness metrics on Spanish text [search-snippet] — [arXiv 2310.20003](https://arxiv.org/pdf/2310.20003)

### Inferences
- Recommended metrics for the thesis: (1) detection time in seconds and in turns from call start to first alert on true scams; (2) "fraction of call elapsed at alert"; (3) latency-weighted F1 or ERDE_o with o defined in seconds or turns; (4) false-alarm rate per legitimate call (or per hour) at a matched operating point; (5) a recall-at-time-t curve (for example, recall at 30 s, 60 s, 120 s). This adapts eRisk practice to time-based streaming audio.
- With UNC-style abstention or confidence thresholds, report the precision/recall/latency trade-off curve rather than a single point.

### Gaps
- No scam-specific paper found with a standardized earliness metric, and no average "seconds to detection" for real calls.

## 4. Detector choices suitable for a microcontroller (ESP32-S3 class)

### Takeaway
MCU-feasible options are keyword/BoW scoring over KWS or ASR output, small text classifiers, and tiny end-to-end speech-to-intent models (FSC-scale). Published MCU SLU footprints are on the order of a few MB or less. LLM-based detectors (the industry reference) are infeasible on-device at this scale.

### Cited Findings
- Speech Understanding on Tiny Devices with a Learning Cache (arXiv:2311.18188): implemented on an off-the-shelf STM32 MCU with a 2 MB memory footprint, resolving 45-90% of inputs on-device. It notes that full ASR exceeds MCU resources and that MCU systems are typically limited to short predefined keywords [search-snippet] — [arXiv 2311.18188](https://arxiv.org/html/2311.18188v4)
- "A low latency ASR-free end-to-end SLU system" targets microcontrollers on Fluent Speech Commands, with fully connected layers (256/196/128) and a 31-way intent softmax. Total parameter count was not retrieved [search-snippet] — [ResearchGate](https://www.researchgate.net/publication/345708087_A_low_latency_ASR-free_end_to_end_spoken_language_understanding_system)
- Low-bit Shift Network for E2E SLU (arXiv:2207.07497) uses quantized/shift E2E SLU for low resources [search-snippet] — [arXiv 2207.07497](https://arxiv.org/pdf/2207.07497)
- Fluent Speech Commands: about 30k utterances; train 23,132 (77 speakers), valid 3,118 (10 speakers), test 3,793 (10 speakers), so it uses **speaker-disjoint splits**. A large SpeechBrain seq2seq model reaches 99.6% test accuracy [search-snippet] — [SpeechBrain HF model card](https://huggingface.co/speechbrain/slu-direct-fluent-speech-commands-librispeech-asr)
- E2E SLU in a low-resource voice-command setting (arXiv:2207.08179) [search-snippet] — [arXiv 2207.08179](https://arxiv.org/pdf/2207.08179)
- Keyword/BoW classifiers (TF-IDF + LR/SVM/RF) are the standard baselines in scam work, but they are brittle: F1 0.02-0.40 on real calls after training on synthetic data, recall 0.16 on keyword-adversarial synthetic data, and evasion by LLM paraphrases [fetched/snippet] — [2609.29528](https://arxiv.org/html/2609.29528); [2409.11643](https://arxiv.org/html/2409.11643); [2507.16291](https://arxiv.org/html/2507.16291)

### Inferences
- An E2E speech-to-intent model fits FSC-style closed commands. Scam detection depends on open conversational content over minutes, so a pipeline of KWS/small ASR, then keyword or phrase evidence accumulation, then a small classifier (logistic regression or tiny CNN/GRU over BoW or embeddings) is the realistic ESP32-S3 design. Evidence accumulation across turns maps naturally to the early-detection metrics in section 3.
- Reviewers will ask for a comparison against a server/LLM reference (for example, an LLM on the same transcripts) to quantify what the MCU design gives up.

### Gaps
- No paper was found that runs scam detection specifically on an MCU. Exact parameter counts and RAM for tiny E2E SLU models were not retrieved.

## 5. Evaluation methodology standards for ASR-based pipelines (WER/CER, splits, TTS pitfalls, CIs)

### Takeaway
Reviewers will expect WER (and CER for Spanish where relevant) with confidence intervals, speaker- or caller-disjoint test sets, explicit real-vs-synthetic reporting, and telephone-band (8 kHz) conditions. TTS-generated test speech is known to inflate recognition scores and must not be the sole evaluation set.

### Cited Findings
- Bisani & Ney, "Bootstrap Estimates for Confidence Intervals in ASR Performance Evaluation", ICASSP 2004, pp. 409-412. The BootLog tool computes bootstrap SE and bootstrap-t intervals (example: 10,000 replications, 90% CI about 10.3-12.9% WER) [search-snippet] — [BootLog page, RWTH](https://www-i6.informatik.rwth-aachen.de/~bisani/bootlog.html)
- Liu & Peng (Facebook AI), "Statistical Testing on ASR Performance via Blockwise Bootstrap", arXiv:1912.09508. Ordinary bootstrap gives intervals that are too narrow when utterances from the same speaker are correlated, so the paper resamples speaker/blocks instead [search-snippet] — [arXiv 1912.09508](https://arxiv.org/pdf/1912.09508)
- Caller-disjoint splits: in the honeypot corpus, 420 of 1,000 calls come from repeat numbers, so random splits leak caller scripts and inflate results. Report the split regime. Do not estimate prevalence from engagement-selected subsets. Treat labels as silver unless adjudicated [fetched] — [arXiv 2609.29528](https://arxiv.org/html/2609.29528)
- TTS evaluation pitfall: evaluating synthetic speech with an ASR trained on real speech "can give inflated recognition scores" because synthesis produces the most likely signal for a given text. The reverse direction (train on synthetic, test on real) exposes the distribution mismatch [search-snippet] — [arXiv 2310.00706, Evaluating Speech Synthesis by Training Recognizers on Synthetic Speech](https://arxiv.org/pdf/2310.00706)
- Training ASR only on TTS data (TTS trained on the same ASR data) roughly doubles the error rate vs real data, and the gap is larger for attention encoder-decoder models [search-snippet] — [arXiv 2407.17997](https://arxiv.org/html/2407.17997v1); [arXiv 2503.08954](https://arxiv.org/html/2503.08954v1)
- For LLM-based ASR, convolving TTS audio with room impulse responses narrows the real/synthetic gap by reproducing acoustic irregularities rather than naturalness [search-snippet] — [arXiv 2606.29031](https://arxiv.org/html/2606.29031v2)
- Lugosch, Meyer, Nowrouzezahrai, Ravanelli, "Using Speech Synthesis to Train End-to-End SLU Models", arXiv:1910.09463 (2019; ICASSP 2020 [background]). Multi-speaker TTS works as sole training data or augmentation for E2E SLU. The abstract gives no gap numbers [fetched] — [arXiv 1910.09463](https://arxiv.org/abs/1910.09463)
- Synthetic fraud datasets are common (TeleAntiFraud-28k re-synthesizes audio with TTS; VISHGUARD audio is TTS; Vishing-Tactics-Bench is synthetic) and transfer poorly to real calls (section 1) — [2503.24115](https://arxiv.org/html/2503.24115v4); [VISHGUARD](https://www.nature.com/articles/s41597-026-07724-z); [2609.29528](https://arxiv.org/html/2609.29528)
- Speaker-disjoint SLU test sets are standard (FSC: 77/10/10 speakers) — [SpeechBrain FSC card](https://huggingface.co/speechbrain/slu-direct-fluent-speech-commands-librispeech-asr)

### Inferences
- Minimal reviewer-proof protocol:
  1. Separate test sets: real human speech (ideally real or re-enacted calls by multiple native Spanish speakers covering several dialects) vs TTS. Report both and never only TTS.
  2. Speaker- and script-disjoint splits.
  3. Telephone condition (8 kHz, codec such as G.711/AMR, or a real phone line) vs clean.
  4. WER and CER with bootstrap 95% CIs (blockwise by speaker), using a normalization policy stated explicitly (case, punctuation, accents, numbers).
  5. Detection precision/recall/F1 with CIs (bootstrap or Wilson) and a hard-negative legitimate-call set.
  6. Earliness metrics from section 3.
  7. An adversarial/paraphrase subset to test keyword reliance.
- Sample size: with n positive calls, a 95% Wilson CI on recall near 0.9 is about +/-0.06 at n=100 and about +/-0.13 at n=20 (standard binomial arithmetic). Small test sets, like the Turkish 100-pair set, are explicitly flagged by their own authors as non-generalizable.

### Gaps
- No standard specifically for scam-call evaluation exists. The recommendations above are assembled from adjacent fields.
- Spanish telephone-speech ASR benchmarks were not covered in this search (likely handled by another researcher).
- No source found that quantifies the TTS-vs-real gap specifically for *downstream classification* (only for ASR).
