# VL-JEPA (arXiv:2512.10942) — Deep Research and Fusion Implementation Plan

**Status: RESEARCH RECORDED (2026-12-18). Implementation not started.**
This document records a full reading of the paper and a gated
implementation plan for later work. Nothing in this file claims a
working VL-JEPA in the Fusion engine today. Implementation phases
in section 11 are future work with acceptance gates, in order.

## 1. Bibliographic record (verified from the arXiv abstract page)

| Field | Value |
|---|---|
| Title | VL-JEPA: Joint Embedding Predictive Architecture for Vision-language |
| Authors | Delong Chen, Mustafa Shukor, Theo Moutakanni, Willy Chung, Jade Yu, Tejaswi Kasarla, Yejin Bang, Allen Bolourchi, Yann LeCun, Pascale Fung |
| Affiliations | Meta FAIR; HKUST; Sorbonne Universite; NYU |
| arXiv | 2512.10942 [cs.CV] |
| Versions | v1 submitted 11 Dec 2025; v2 revised 2 Feb 2026 (read for this record) |
| DOI | 10.48550/arXiv.2512.10942 |
| License (paper) | CC BY 4.0 (arXiv page) |
| Read source | Abstract page plus full HTML text (arXiv experimental HTML, v2) |

## 2. One-sentence thesis

Instead of autoregressively generating tokens, VL-JEPA predicts
**continuous embeddings of the target text** in a shared latent
space, and only invokes a lightweight text decoder when readable
text is actually needed.

## 3. The problem with token generation (paper argument, section 1)

1. **Wasted capacity on surface form.** Token-generative VLMs must
   model both task-relevant semantics and task-irrelevant surface
   choices (wording, style, paraphrase). Compute spent fitting
   diverse token sequences does not improve correctness.
2. **Ill-posed targets look orthogonal in token space.** Two valid
   answers to the same prompt ("the lamp is turned off" versus
   "room will go dark") share no tokens and appear nearly
   orthogonal as one-hot sequences, while their embeddings sit
   nearby. The embedding target distribution is therefore simpler
   (ideally unimodal) to learn than the token distribution.
3. **Autoregressive latency blocks streaming.** Token-by-token
   decoding must finish before semantics are revealed, which is
   the wrong shape for real-time video understanding (live action
   tracking, scene recognition, planning) that needs a continuous
   semantic stream with selective readout.

## 4. Architecture: four components

Training triplets are `(X_V, X_Q, Y)`: visual input, textual query,
textual target. The four components (paper section 2):

| Component | Mapping | Role |
|---|---|---|
| X-Encoder | `X_V -> S_V` | Compresses high-volume visual input (image or frame sequence) into a sequence of continuous visual embeddings, analogous to visual tokens |
| Predictor | `(S_V, X_Q) -> S_Y-hat` | Core model: maps visual embeddings plus query conditioning to a **predicted target embedding** |
| Y-Encoder | `Y -> S_Y` | Embeds the textual target into the latent space; defines the prediction target and abstracts away surface variability |
| Y-Decoder | `S_Y-hat -> Y-hat` | Not used in main training; at inference, reads predicted embeddings out to text only when needed |

Training objective contrast (paper notation):
`L_VL-JEPA = D(S_Y-hat, S_Y)` in embedding space, versus
`L_VLM = D(Y-hat, Y)` in token space.

### Paper instantiation (section 3.1, report numbers as printed)

| Part | Paper choice |
|---|---|
| X-Encoder | Frozen V-JEPA 2 ViT-L, 304M parameters, self-supervised vision model; video uniformly sampled to frames at 256x256 resolution; images duplicated to match input shape |
| Predictor | Initialized from the last 8 Transformer layers of Llama-3.2-1B (490M trainable parameters); tokenizer and token embedding also from Llama-3.2-1B; max 512 query tokens with `[PAD]`; **causal attention mask disabled** so vision and query embeddings attend jointly; linear projections to/from predictor; average pooling over non-pad tokens |
| Y-Encoder | Initialized from EmbeddingGemma-300M; max context 512 for detailed captions; learning-rate multiplier **x0.05** on all text-encoder parameters (ablation-supported, section 9.5 below) |
| Shared space | Linear projection heads on Predictor and Y-Encoder; shared embedding dimension **1,536**; loss computed there |

## 5. Training objective: bidirectional InfoNCE

- The paper adopts **InfoNCE** loss, trainable jointly for
  Predictor and Y-Encoder with bidirectional contrastive loss.
- Decomposition used in the paper (Wang and Isola framing):
  (1) an alignment term pulling normalized predictions toward
  targets, and (2) a uniformity term pushing batch embeddings
  apart, which supplies the anti-collapse regularization JEPA
  training requires.
- Alternatives named for future work, not used in the paper's main
  model: VICReg and SIGReg non-contrastive regularization, EMA
  Y-Encoder, or a frozen Y-Encoder. Only InfoNCE among the
  ablated losses (below) combines anti-collapse behavior with an
  unfrozen Y-Encoder.

## 6. Two-stage training (paper section 3.2, numbers as printed)

### Stage 1: query-free caption pretraining (`VL-JEPA_BASE`)

| Element | Paper record |
|---|---|
| Image-text data | Datacomp plus YFCC-100M; image-only training, 1 frame per input, batch size 24k |
| Image milestone | 100k iterations, 2B samples seen, 61.6% ImageNet zero-shot accuracy without prompt ensembling |
| Video-text data | Action100M (action descriptions and video captions over HowTo100M videos) |
| Video schedule | 8 frames per input for 60k iterations, then 32 frames for 10k iterations |
| Compute | 4 weeks on 24 nodes x 8 NVIDIA H200 GPUs; constant learning rate 5e-5 |
| Output | `VL-JEPA_BASE`, evaluated zero-shot on classification and text-to-video retrieval |

### Stage 2: supervised fine-tuning (`VL-JEPA_SFT`)

| Element | Paper record |
|---|---|
| Data | PLM mixture: 25M VQA, 2.8M captioning, 1.8M classification, plus downsampled pretraining data expressly to avoid catastrophic forgetting |
| Schedule | 83k steps, batch size 3,072 (paper notes ~2.5 days on 24 nodes), cosine annealing |
| Output | `VL-JEPA_SFT`, evaluated on VQA; zero-shot emphasis dropped because SFT data includes human-labelled in-domain data |

Scale implication for Fusion, stated now rather than discovered
later: the paper's compute envelope (192 H200-class GPUs for
weeks) is far beyond a single-workstation reproduction. Section
11 therefore starts with a small-scale contract reproduction and
forbids parity claims until a controlled comparison exists.

## 7. One architecture, many tasks (paper section 2, multi-tasking)

| Task | How VL-JEPA does it |
|---|---|
| Generation (captioning, open VQA) | Predict target embedding, decode with Y-Decoder only when text is needed |
| Discriminative VQA | Encode candidate answers with Y-Encoder; pick candidate nearest the predicted embedding |
| Open-vocabulary classification | CLIP-style: label texts encoded, nearest embedding wins; no architecture change |
| Text-to-video retrieval | Videos mapped to predicted embeddings under a captioning prompt; ranked by similarity to encoded retrieval query |
| World prediction (inverse dynamics) | State from initial/final images; action candidates encoded; nearest action embedding wins |
| Action anticipation | Fine-tuned forecasting of future action embeddings (EPIC-Kitchens-100, COIN next-step) |

## 8. Selective decoding (paper sections 2 and 4.6)

1. The predictor emits a continuous semantic embedding stream
   with one non-autoregressive forward pass per window; no token
   decoding is forced at every step.
2. The stream is stabilized (average pooling reported as a
   consistent gain) and monitored via local variance/shift.
3. Decoding happens only at detected semantic shifts: the paper
   partitions the stream by agglomerative clustering with temporal
   connectivity constraints (Ward variance), then decodes once at
   each segment midpoint (exact or average-pooled embedding).
4. Benchmark: EgoExo4D validation procedural videos (218 videos,
   average 6 minutes, about 143 atomic annotations per video);
   decoded outputs aligned to nearest ground-truth annotation and
   scored by CIDEr.
5. Result as printed: adaptive selection Pareto-dominates uniform
   fixed-interval decoding across the swept range; selective
   decoding at 0.35 Hz (about 2.85s intervals) matches uniform
   decoding at 1 Hz, i.e. about **2.85x fewer decoding operations**
   at similar average CIDEr.

## 9. Results as printed in the paper (cite with provenance)

### 9.1 Zero-shot classification and retrieval (Table 1)

- `VL-JEPA_BASE` (ViT-L, 1.6B parameters, 3.3B samples seen):
  average classification accuracy **52.5** across 8 datasets
  versus best baseline PE-Core-G **44.7**; average text-to-video
  retrieval Recall@1 **63.7** versus PE-Core-G **58.1** (paper
  text, section 4.1).
- Caveat printed by the paper: the BASE model saw far fewer
  vision-language pairs (3.3B) than PE-Core-G (86B).
- Qualitative pattern printed: strong on motion-centric
  benchmarks (SSv2, EK-100, EgoExo4D, COIN/CrossTask step
  recognition); relatively weaker on appearance-centric ones
  (Kinetics-400, COIN/CrossTask task recognition).
- After SFT, the model approaches per-benchmark specialist
  numbers as a single generalist (paper Table 1 SFT row).

### 9.2 Discriminative VQA (Table 2, SFT model, 1.6B)

| Benchmark | VL-JEPA_SFT accuracy | Paper comparison context |
|---|---|---|
| GQA (compositional reasoning, testdev-balanced) | 61.5 | Characterized as on par with InstructBLIP/Qwen-VL families |
| TallyQA (complex counting, weighted simple+complex) | 69.9 | Same framing |
| POPE (hallucination, MS-COCO average) | 85.7 | Same framing |
| POPEv2 (hallucination) | 86.3 | Same framing |

### 9.3 World prediction and action anticipation

- WorldPrediction-WM: BASE 63.9%, SFT **65.7%** top-1, stated as
  new state of the art in the paper table, above listed VLMs and
  frontier LLMs under that benchmark's protocol.
- EPIC-Kitchens-100 anticipation (Recall@5): VL-JEPA ViT-L-256px
  beats the same-encoder V-JEPA 2 ViT-L-256px at every printed
  horizon (1s: 34.2 vs 32.7; longer horizons diverge further);
  the larger V-JEPA 2 ViT-g-384px still leads at 1s.
- COIN next-step forecasting: VL-JEPA **56.2%** versus printed
  VideoLLM baselines 49.1 / 49.7 / 53.6.

### 9.4 Controlled comparison: embedding vs token prediction (section 4.5)

Protocol as printed: same frozen Perception Encoder vision
encoder, same resolution/frames, data, batch size 128, scheduler,
and iterations; only the prediction space differs (0.5B embedding
predictor versus 1B token LLM baseline).

| Samples seen | VL-JEPA (CIDEr / top-5) | VLM baseline (CIDEr / top-5) |
|---|---|---|
| 500K | 1.23 / 14.9% (comparable) | 1.35-class start reported comparable |
| 5M | 14.7 / 35.3% | lower, gap opened |
| 15M | 14.8 / 41.0% | 7.1 / 27.2% |

Latency note as printed: comparable when decoding every time; the
structural gain is decoupling (query embedding, encoder+predictor,
decoder), enabling retrieval without decoding and selective
decoding when text is needed.

### 9.5 Y-Encoder quality and ablations (sections 4.7–4.8, Table 7)

- Hard-negative text evaluation: BASE scores SugarCrepe++ 63.9 and
  VISLA 42.9 micro-average accuracy, above the printed best
  comparison encoders (PE-Core 58.6 and SigLIP 2 40.4 there).
- Ablations (10K-step SFT setting, deltas versus the paper default):
  removing caption pretraining costs classification and retrieval
  heavily (printed deltas about -21.7 and -17.3 points); Y-Encoder
  LR multiplier sweet spot is 0.05–0.10; InfoNCE beats cosine/L1/L2
  on classification and retrieval (cosine slightly ahead on VQA,
  and only InfoNCE anti-collapses with an unfrozen Y-Encoder);
  bidirectional attention helps VQA versus causal masking;
  Llama-3 initialization helps VQA with a small alignment cost;
  larger or visually aligned Y-Encoders (PE-core family in the
  ablation) lift classification/retrieval, with VQA trade-offs.

## 10. Fusion mapping (design, not implemented)

| VL-JEPA part | Fusion live home (verified listings) | Implementation note |
|---|---|---|
| X-Encoder (frozen vision) | `src/multimodal/` (3 files), `src/fusion_mtmd/` (image/video/audio helpers, models/, HF audio seq2seq), vision/multimodal headers in `include/quant/` | Wrap as frozen encoder adapter first; no encoder training in phase 0 |
| Predictor | Transformer machinery in `src/model/` (attention forward insertion points recorded in the master plan: scale site, score build, causal-mask term) | New bidirectional-attention configuration; causal mask becomes a switch, not a rewrite |
| Query conditioning | Tokenizer/BPE headers and `src/tokenizer/` | Reuse existing tokenizer embedding path |
| Y-Encoder | Embeddings header surface (`include/quant/embeddings.h` lineage) plus adapter layer | Start with an approved text-embedding model behind an adapter interface; 1,536-dim shared projection replicated |
| Y-Decoder | `src/inference/` generator/sampler plus grammar-constrained decoding | Lightweight readout only; selective invocation from the start |
| Loss | Trainer loss utilities in `src/trainer/` and multimodal trainer engine | Bidirectional InfoNCE first; VICReg/SIGReg only as later ablations |
| Selective decoding | `src/inference/` paging/stream handling plus harness events in CodeFusion | Variance/Ward segmentation behind a feature flag; average pooling first |
| Quantized deployment | Predictor weights through the ladder (`.quant` wire formats, exact byte budgets) and `.qckpt` for training state | Embedding-space quality gates (staircase-style) before any dominance language |
| Anti-forgetting (SFT) | Downsampled pretraining replay (paper recipe) plus ECC/Fisher continual engine | Three continual stacks stay unconsolidated by ruling; choose hooks, do not merge stacks |

## 11. Gated implementation plan (future work, in order)

| Phase | Work | Exit gate (evidence required) |
|---|---|---|
| 0. Contract reproduction | Frozen-encoder adapter, embedding-space interfaces, InfoNCE loss unit tests, small caption-pair smoke run | Interfaces tested; no quality claim made |
| 1. Predictor training | Bidirectional predictor over frozen vision embeddings; LR-multiplier sweep at 0.05/0.10; causal-vs-bidirectional ablation | Ablation table reproduced at small scale with logs |
| 2. Discriminative heads | Nearest-embedding classification, retrieval, discriminative VQA evaluation harness | Harness scores on named public splits, dated |
| 3. Decoder and selective decoding | Lightweight Y-Decoder readout; pooled stream stabilization; variance-triggered decoding | Uniform-vs-selective curve on a long-video set; decode-count reduction measured, not asserted |
| 4. SFT with anti-forgetting | Paper-style SFT mixture with downsampled pretraining replay; ECC hooks evaluated | VQA scores plus retained classification/retrieval scores in the same run report |
| 5. Quantized deployment | Predictor exported through ladder formats; backend verification per matrix (CPU first, then verified backends only) | Wire-budget checks pass; backend claims match matrix evidence |
| 6. Controlled comparison | Paper-style matched comparison against a token-prediction baseline (same encoder/data/steps) | Superiority language allowed only from this gate's measured table |

Non-goals for every phase: no claim of paper-scale parity from
workstation-scale runs; no backend support claim beyond matrix
evidence; no hallucination-solved language from POPE-class scores;
no merging of the three continual stacks.

## 12. Risks and open questions (recorded before implementation)

1. **Compute gap.** Paper scale is 24 nodes x 8 H200 for weeks.
   Fusion reproduction must be staged and small first; host
   constraints recorded in the master plan apply.
2. **Appearance-centric weakness.** Paper reports relative
   weakness on appearance-centric classification; Fusion eval
   must include such a slice before generalist language is used.
3. **Artifact availability.** Paper is CC BY 4.0; code, checkpoint,
   and dataset terms must be verified separately at landing time.
4. **Selective-decoding thresholds.** Clustering cost and segment
   granularity trade against latency; measure on long streams.
5. **Y-Encoder trade-offs.** Ablations show encoder choice moves
   classification/retrieval and VQA in opposite directions
   sometimes; the choice is an experiment, not a default.
6. **Embedding storage.** Retrieval at scale needs an embedding
   index budget (1,536-dim float16 is about 3 KB per item before
   compression); quantized embedding storage is its own design item.

## 13. Decision record for this documentation

- Recorded 2026-12-18 from the arXiv abstract page and full HTML
  text (v2), cross-checked section by section.
- Status: **research recorded; implementation later, gated by
  section 11.** No code in this repository implements VL-JEPA yet.
- Next action when scheduled: Phase 0 contract reproduction under
  the multimodal trainer ownership, with test names proposed in
  the implementing change (proposed names are not existing tests).
- Related project programmes: NCM/DSpine generation design (same
  research family line), continual learning (ECC), ladder
  quantization for deployment, harness selective-decode surfacing
  in CodeFusion.

## Cross-references

Research index: `README.md` in this folder. Engine multimodal
records: `transformers/docs/codec-and-model/README.md`.
Continual learning: `fusion/docs/research-and-theorems/README.md`
(catastrophic-forgetting section in the root README feature map).
Training: `fusion/docs/training/README.md`. Inference stream:
`fusion/docs/inference-and-serving/README.md`.

## Latest-commit audit addendum (2026-12-18)

Re-checked during the superproject outdated-claims audit against
engine HEAD `c13a9f52` (subject: backend provenance documentation):

- Search for `JEPA` (case-insensitive) across `transformers/src/`
  and `transformers/include/` returns **zero matches**. No VL-JEPA
  encoder, predictor, embedding loss, or selective-decoding code
  exists in the engine today.
- Recent engine commits since this record was written are grammar
  bounds/CI hardening, chat universal-shim routing, folded-basis
  quantization fixes, and documentation commits. None of them
  starts VL-JEPA implementation.
- Status therefore remains exactly section 13: **research
  recorded; implementation later, gated by the Phase 0-6 plan.**
  Phase 0 (frozen-encoder adapter contract plus embedding-loss
  smoke tests) remains the next action when scheduled.
- Live counts re-read at audit: `FORMAT_COUNT = 156`, headers 164
  files (165 entries), `tests/` 152 entries, `src/multimodal/` 3
  files, `src/fusion_mtmd/` 26 entries including `models/`.
