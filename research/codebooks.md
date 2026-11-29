# Codebook / PTQ Landscape — Fusion Dominance Baselines

**Date:** 2026-11-29 · **Status:** research note (evidence-cited) · **Scope:** the quality bar
that Fusion's uniform-INT + MX format ladder must beat in the two dominance zones
(**Zone A: 2–3.75 BPW**, **Zone B: 4–5.75 BPW**), per the 137-format ladder design context.

Methods covered: **AQLM, QuIP#, VPTQ** (learned-codebook vector quantization),
**GGUF IQ-K quants** (llama.cpp hand-designed codebook/lookup quants),
**AWQ, GPTQ** (scalar grouped PTQ, the industrial floor).

Evidence tiers used below:
- **[T1] primary paper table** — number read directly from the paper's own result table (arXiv HTML/ar5iv, fetched 2026-11-29).
- **[T1-code] primary code** — number read from llama.cpp source/PR text (fetched 2026-11-29).
- **[T2] same-harness quote** — baseline number re-measured by another paper (VPTQ Tab.4/5 re-measures QuIP#/AQLM/GPTQ; AQLM Tab.1 re-measures QuIP#/GPTQ/SpQR). Useful for apples-to-apples, but the harness differs from the original paper's.
- **[T3] unverified-in-this-pass** — cited by community/secondary sources or table rendered as image in the primary source; needs a follow-up browser pass before being treated as a hard bar.

---

## 0. Reading conventions (critical — numbers are NOT comparable across harnesses)

Two WikiText-2 perplexity conventions coexist and differ by ~0.3–0.5 PPL at equal quality:

| Convention | Users | Llama-2-7B FP16 | Llama-2-13B FP16 | Llama-2-70B FP16 |
| --- | --- | --- | --- | --- |
| **A: "2048-ctx"** (LLaMA-1-style eval, wikitext-2 test, seq 2048) | AWQ, OmniQuant, GPTQ-for-LLaMa era | ≈ 5.47 | — | — |
| **B: "native-ctx"** (wikitext-2, model-native seq: 4096 for Llama-2, 2048/8192 others) | AQLM, QuIP# (final), VPTQ | **5.12** | **4.57** | **3.12** |

Sources: FP16 row-B values are the AQLM paper's Table 1 [T1] and VPTQ paper's Table 4 [T1] (identical: 5.12/4.57/3.12). QuIP# paper explicitly warns: "OmniQuant and AWQ use 2048 for Llama 2 while AQLM uses 4096; we report both sets of numbers" (QuIP# §6.1, ar5iv capture) [T1]. **Rule for Fusion baselines: only compare within one convention; when quoting a bar, name its convention.**

Additional conventions:
- **AQLM "Avg bits" includes codebook + finetuned-parameter overhead** (e.g. "2.02" for nominal 2-bit) [T1].
- **GGUF nominal bpw** is the `llama-quantize` tool's own description string [T1-code]: IQ1_S 1.56, IQ1_M 1.75, IQ2_XXS 2.06, IQ2_XS 2.31, IQ2_S 2.5, IQ2_M 2.7, IQ3_XXS 3.06, IQ3_XS 3.3, IQ3_S 3.44, IQ3_M 3.66 (mix), IQ4_XS 4.25, IQ4_NL 4.50. `_M`/`_L` k-quant mixes are model-dependent (~Q4_K_M ≈ 4.85 bpw on 8B; 4.58 GiB file for Llama-3-8B, 8.03 B params → ≈4.9 bpw computed).
- **llama.cpp ppl deltas** in `quantize.cpp` are Δ vs FP16 on Llama-3-8B (FP16 WT2 ≈ 6.14 in convention-B style; llama.cpp's own harness) [T1-code].

---

## 1. AQLM — Additive Quantization of Language Models (ICML 2024)

**Paper:** arXiv [2401.06118](https://arxiv.org/abs/2401.06118) (v3) · **Code:** https://github.com/Vahe1994/AQLM

**Core mechanism** [T1]:
- Multi-codebook quantization (classic Additive Quantization from ANN retrieval) applied to weight rows: each group of **g = 8 consecutive weights** is represented as the **sum of M codewords** from M learned codebooks, each codebook holding 2^B vectors (B-bit codes; typical: B = 16 → 65 536-entry codebooks, M = 1–2). Per-group cost = M·B bits → 1 codebook of 16-bit codes at g=8 = 2.0 bpw.
- Three phases: (1) residual-k-means init, (2) beam-search code assignment + codebook update against **layer-input-adaptive MSE** (‖WX − ŴX‖²), (3) **joint intra-block fine-tuning** of codebooks over calibration data (contributes the largest gain: 7B 2.02b without FT = 8.18 WT2, with full FT = 6.93; Table 7 ablation) [T1].
- Homogeneous format (no outlier split); expensive to quantize (70B: 183 h on 4×A100 per VPTQ Table 4 [T2]).

**BPW–quality points (WT2 PPL, convention B)** [T1, Table 1/2/6/10/13]:

| Model | FP16 | AQLM 1.97b | AQLM 2.02b | AQLM 2.19–2.29b | AQLM 2.53b | AQLM 2.76b | AQLM 3.04b | AQLM★ 3.01b | AQLM 4.04b | AQLM 5.02b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Llama-2-7B | 5.12 | — | **6.59** | 6.29 | — | — | **5.46** | 5.38 | **5.21** | 5.16 |
| Llama-2-13B | 4.57 | **5.60** | — | 5.37 | 5.13 | **4.94** | — | 4.78 | 4.65 (3.94b) | — |
| Llama-2-70B | 3.12 | — | — | — | — | — | — | **3.36** | 3.19 (4.14b) | — |
| Mistral-7B | 4.77 | — | 6.32 | — | — | — | 5.02 | — | 4.89 | — |

★ = end-to-end fine-tuned variant. C4 follows WT2 closely (e.g. 7B 2.02b: C4 8.54) [T1].
Baselines in AQLM's own harness [T2]: GPTQ 3.00b→8.06, GPTQ 4.00b→5.49 (7B); SpQR 2.98b→6.20, 3.98b→5.28 (7B); QuIP# (outdated version at AQLM submission) 2.02b→8.22 (7B), 2.01b→6.06 (13B), 2.01b→4.16 (70B).

**Group size:** vector group g=8; 16-bit code indices; 1–2 codebooks; optional fp16 embeddings.

---

## 2. QuIP# — Hadamard incoherence + lattice codebooks (ICML 2024)

**Paper:** arXiv [2402.04396](https://arxiv.org/abs/2402.04396) · **Code:** https://github.com/Cornell-RelaxML/quip-sharp

**Core mechanism** [T1]:
- **Incoherence processing with the Randomized Hadamard Transform** (two Hadamard multiplies + random sign vectors S_U/S_V; <0.01 bpw overhead) — makes weights/Hessians sub-Gaussian so a *tiny fixed* codebook suffices.
- **E8-lattice codebooks** ("E8P" = E8 with pairwise structure, 16-dim groups, 2 bits/weight; `E8P12` for 2-bit, `E8P12RVQ3B`/`E8P12RVQ4B` residual-VQ variants for 3/4-bit — repo README [T1]). E8 is the optimal 8-dim sphere packing; hardware-friendly dequant.
- **BlockLDLQ** block adaptive rounding (LDLQ with linear error feedback; provably better than RTN) + **inter-layer and end-to-end fine-tuning** (sign vectors, layernorms, LM head trainable).
- Headline scaling claim: "QuIP# is the first PTQ method where 3-bit models scale better than theoretically lossless 4-bit models" (repo + paper §6.2) [T1].
- Inference cost: 2 Hadamard transforms per layer; VPTQ measures 1.9 tok/s vs VPTQ 9.7 on 70B with naive kernels (real QuIP# kernels recover most of it — footnote in VPTQ Tab.4) [T2].

**BPW–quality points:** the paper's own result tables render as images in the arXiv/ar5iv HTML and were **not extractable in this pass** [T3 — re-verify]. Verified cross-harness numbers:

| Source harness | Model | QuIP# bits | WT2 PPL |
| --- | --- | --- | --- |
| VPTQ Table 4 (convention B, 2024-09 QuIP#) [T2] | Llama-2-7B | 2.0 | **6.19** |
| VPTQ Table 4 [T2] | Llama-2-13B | 2.0 | **5.35** |
| VPTQ Table 4 [T2] | Llama-2-70B | 2.0 | **3.91** |
| AQLM Table 6 e2e-FT (convention B) [T2] | Llama-2-70B | 3.00 (QuIP#★) | **3.35** |
| AQLM Table 6 [T2] | Llama-2-7B | 3.04 (QuIP#★) | 5.41 (vs AQLM★ 5.38) |
| AQLM Table 10 [T2] | Llama-2-7B | 4.02 | 5.29 (vs AQLM 5.21) |
| AQLM Table 13 [T2] | Mistral-7B | 2.01 | **6.02** (best 2-bit Mistral) |
| AQLM Table 13 [T2] | Mistral-7B | 4.01 | 4.85 (vs AQLM 4.89) |

Note the spread on 7B 2-bit QuIP#: 8.22 (AQLM harness, older QuIP#) vs 6.19 (VPTQ harness, latest) — the method improved between snapshots; **use 6.19 as the current 2-bit bar, 8.22 only as history** [T2 conflict, documented].

**Group size:** 16-dim vectors; fixed (non-learned) lattice codebooks; RVQ residuals at 3/4-bit.

---

## 3. VPTQ — Vector PTQ (EMNLP 2024, Microsoft)

**Paper:** arXiv [2409.17066](https://arxiv.org/abs/2409.17066) (v2) · **Code:** https://github.com/microsoft/VPTQ

**Core mechanism** [T1]:
- Formulates layer VQ with **second-order (Hessian) optimization**; quantizes column-by-column with error compensation (GPTQ-style feedback loop), then **Channel-Independent Second-Order refinement** for granular VQ.
- **Residual VQ (two-level indices)** + outlier quantization extension; **attribute-based codebook allocation** (different vector length v and codebook size per tensor/layer by importance).
- Codebook init via decomposition of the optimization problem; **no backprop-based finetuning of weights** → quantization cost 10.4–18.6% of AQLM (70B: 19 h vs 183 h, 4×A100) [T1].
- Naming convention of released models encodes geometry: `v8-k65536-256` = vector length 8, 2^16 main centroids (16 bits / 8 dims = 2.0 bpw) + 2^8 residual centroids (8/8 = 1.0 bpw) → 3 bpw nominal; community models run **1.375–2.25 bpw** (Llama-3.1 70B/405B/Mistral-123B collections, repo table) [T1].

**BPW–quality points (WT2, convention B)** [T1, Tables 4/5/6/7]:

| Model | FP16 | VPTQ ~2.0–2.1b | VPTQ ~2.2b | VPTQ ~3.0b | VPTQ ~4.0b |
| --- | --- | --- | --- | --- | --- |
| Llama-2-7B | 5.12 | 2.02→**6.13**; 2.07→(70B row n/a) | 2.26→**5.95** | — | — |
| Llama-2-13B | 4.57 | 2.02→**5.32** | 2.18→**5.28** | — | — |
| Llama-2-70B | 3.12 | 2.07→**3.93**; 2.11→**3.92** | — | — | — |
| Llama-3-8B | 6.14 | 2.08→**9.29**; 2.24→9.19 | — | 3.03→**6.97** | 4.03→**6.42** |
| Llama-3-70B | 2.90 | 2.02→**5.60**; 2.07→5.66 | — | 3.01→**3.81** | 4.05→**3.15** |
| Mistral-7B | 4.77 | 2.04→**5.64** | — | 3.03→**4.96** | 4.03→**4.81** |

Same-harness baselines from VPTQ Tables 4/5 (all [T2]): GPTQ 2.125b → 50.75 (7B) / NaN (70B) / 2.1·10² (L3-8B); GPTVQ 2.25b → 6.71 (7B), 4.25 (70B); DB-LLM 2.01b → 7.23 (7B); QuIP (v1) 2b → 85.1 (L3-8B). **GPTQ-class scalar quantization collapses below ~3 bits** — the entire 2–3.75 zone belongs to codebook methods.

---

## 4. GGUF IQ-K quants (llama.cpp) — hand-designed codebooks + importance matrix

**Sources:** `tools/quantize/quantize.cpp` QUANT_OPTIONS table [T1-code, fetched from master 2026-11-29]; PRs [#4773](https://github.com/ggml-org/llama.cpp/pull/4773) (IQ2_XXS), [#4856](https://github.com/ggml-org/llama.cpp/pull/4856) (IQ2_XS + PPL table), [#4897](https://github.com/ggml-org/llama.cpp/pull/4897) (imatrix quantization), [#4872](https://github.com/ggml-org/llama.cpp/pull/4872) (Q2_K_S), [#5676](https://github.com/ggml-org/llama.cpp/pull/5676) (IQ3_S/IQ3_M), PR #5747 (IQ4_XS, 2024-03-14 — body table not extractable in this pass [T3]), ik_llama.cpp [discussion #8](https://github.com/ikawrakow/ik_llama.cpp/discussions/8) (IQK design analysis).

**Core mechanism** [T1-code]:
- **K-quants** (Q2_K…Q6_K): 256-weight super-blocks with 8/16-weight sub-blocks, fp16 or 6-bit scales, quantization *mixes* across tensors (`_S`/`_M`/`_L` differ in which tensors get more bits; e.g. Q2_K after PR #4872 is "mostly 3-bit" while **Q2_K_S is a pure 2.5625 bpw quant** — ikawrakow, PR #4897 comment).
- **IQ ("i-quants")**: sub-4-bpw types quantize groups of **8 weights on E8/D4 lattice codebooks** (idea credited to QuIP#/AQLM) and groups of 4/32 on non-linear lookup tables; **quantization error weighted by an importance matrix** (imatrix from calibration tokens) — mandatory below ~3 bpw: "you get garbage without taking into account the different importance of model weights" (ikawrakow, PR #4897). IQ4_XS/IQ4_NL use a 16-entry non-linear grid (`kvalues_iq4nl`) instead of a lattice.
- Geometry deltas inside the family: IQ2_XS = IQ2_XXS + 512 instead of 256 E8 points (+0.125 bpw) + 16-blocks instead of 32 (+0.125 bpw) → 2.3125 bpw (PR #4856 body). IQ3_S is "3.4375 bpw … same size as Q3_K, significantly lower PPL than Q3_K_S"; `Q3_K_XS` was redefined as an IQ3_XS+IQ3_XXS mix at 3.25 bpw (PR #5676).
- Trade-off (ik_llama.cpp discussion #8): lattice lookups are fine on modern GPUs but slow on CPU/older GPUs → the fork's IQK types replace big codebooks with 4–32-entry SIMD-friendly tables at equal accuracy; also documents that **Llama-3/3.1 models carry ~1 bpw more information** than Llama-2 at equal PPL error (Q6_K error 0.65% on L3.1-70B vs 0.1–0.15% pre-Llama-3) [T1-code].

**Effective-BPW ladder (llama.cpp `quantize.cpp`, nominal)** [T1-code]:

| Type | bpw | Type | bpw |
| --- | --- | --- | --- |
| IQ1_S | 1.56 | IQ3_XXS | 3.06 |
| IQ1_M | 1.75 | IQ3_XS | 3.30 |
| IQ2_XXS | 2.06 | IQ3_S | 3.44 |
| IQ2_XS | 2.31 | IQ3_M | 3.66 (mix) |
| IQ2_S | 2.50 | IQ4_XS | 4.25 |
| IQ2_M | 2.70 | IQ4_NL | 4.50 |

**BPW–quality points**:

(a) IQ2 table, ikawrakow PR #4856 (PPL at ctx 4096, llama.cpp perplexity tool) [T1-code]:

| Model | IQ2_XXS (2.06 bpw) | IQ2_XS (2.31 bpw) |
| --- | --- | --- |
| LLaMA-v2-7B | 7.067 | **6.308** |
| LLaMA-v2-13B | 5.728 | **5.288** |
| LLaMA-v2-70B | 4.079 | **3.783** |
| Mistral-7B | 6.446 | 5.822 |
| Mixtral-8x7B | 4.948 | 4.514 |

(b) K-quant ΔPPL vs FP16 on **Llama-3-8B** (`quantize.cpp` descriptions) [T1-code]: Q2_K +3.5199, Q2_K_S +3.1836, Q3_K_S +1.6321, Q3_K_M +0.6569, Q3_K_L +0.5562, Q4_K_S +0.2689, Q4_K_M **+0.1754**, Q5_K_S +0.1049, Q5_K_M **+0.0569**, Q6_K +0.0217, Q8_0 +0.0026; legacy Q4_0 +0.4685. (FP16 Llama-3-8B ≈ 6.1–6.2 in llama.cpp's harness → Q4_K_M ≈ 6.3, Q5_K_M ≈ 6.2 absolute; exact FP16 base not stated in the table [T3 for the absolute conversion].)

(c) IQ3/IQ4 PPL tables: PR bodies render as images in this pass [T3]. Verified qualitative claims: IQ3_S beats Q3_K_S at equal 3.4375 bpw (PR #5676 title/summary); IQ4_XS is a 4.25 bpw quant introduced to slot between Q4_K_S (4.58) and lower types (PR #5747 title; ggerganov tweet 2024-03-14). **Not yet hard bars — re-verify with a browser pass.**

(d) IQ1_S (1.56) / IQ1_M (1.75): bpw confirmed [T1-code]; published PPL table not located in this pass [T3]. Known constraints: imatrix mandatory, extreme error at 7B scale; mainly useful for very large models.

---

## 5. AWQ — Activation-aware Weight Quantization (MLSys 2024)

**Paper:** arXiv [2306.00978](https://arxiv.org/abs/2306.00978) (v2, MIT Han Lab) · **Code:** https://github.com/mit-han-lab/llm-awq (+ casper-hansen/AutoAWQ kernels)

**Core mechanism** [T1]:
- Observation: **0.1–1% of weight channels ("salient") carry most of the quality**; salience is determined by *activation* magnitude, not weight magnitude (Table 1: INT3-g128 OPT-6.7B, keeping 1% salient channels in FP16: 43.2 → 13.0 PPL).
- Instead of mixed precision (hardware-hostile), **per-channel equivalent scaling**: scale salient channels up by s and inversely scale activations — relative quantization error of salient channels shrinks by 1/s; s = s_X^α with a single grid-searched α ∈ [0,1] (Eq. 4), plus MSE-optimal weight clipping. **No backprop, no reconstruction** → resists calibration overfitting.
- **Group size 128** default (asymmetric, fp16 scales + zeros); applied to linear layers; fused kernels give 2.7–3.9× decode speedup vs HF FP16.
- Limitation (paper §App.C): with no grouping, AWQ can protect only one channel — grouping is essential. QuIP# paper (§6.1) reports "AWQ falls apart at even 2.15 bits" [T2].

**BPW–quality points:** the Llama-2 result table (paper Table 4) renders as an image in arXiv HTML and OmniQuant's comparison table likewise — **AWQ's exact Llama-2 WT2 PPL rows were not re-verified in this pass** [T3]. Verified in-text data points: OPT-6.7B INT3-g128 with AWQ scaling: 23.54 (s=1, RTN) → **11.92** (s=2, Table 2) [T1]. Community/cited figure (unverified here, convention A): w4g128 Llama-2-7B ≈ 5.6. **Treat AWQ 4-bit ≈ GPTQ 4-bit ± 0.1 PPL until re-verified** [T3].

---

## 6. GPTQ / OPTQ (ICLR 2023) — the scalar PTQ floor

**Paper:** arXiv [2210.17323](https://arxiv.org/abs/2210.17323) (OPTQ) · **Code:** AutoGPTQ / GPTQ-for-LLaMa lineage

**Core mechanism** [T1 via AQLM/AWQ/VPTQ descriptions]:
- Layer-wise **Hessian-based adaptive rounding** (OBQ approximation): quantize columns sequentially, compensate each column's error into the remaining weights using the inverse Hessian; minimizes ‖WX − ŴX‖² proxy. Sequential layer-by-layer on calibration data (128 sequences C4 standard).
- **Group size 128** (optional; g-1 = per-channel), optional **act-order** (quantize columns in descending diag-Hessian order — large quality gain at 3-bit), optional static groups.
- First method shown to quantize a 175B-param model (OPT-175B) with small loss; runs in ~1–4 GPU-hours.

**BPW–quality points** (convention B, re-measured by AQLM/VPTQ) [T2]:

| Model | GPTQ 2.0–2.125b | GPTQ 3.0b | GPTQ 4.0b |
| --- | --- | --- | --- |
| Llama-2-7B | 50.75 (2.125b, VPTQ T4) | 8.06 (AQLM T2) | 5.49 (AQLM T10) |
| Llama-2-70B | NaN (VPTQ T4) | — | 3.35 (AQLM T10) |
| Llama-3-8B | 2.1·10² (VPTQ T5) | 8.2 (VPTQ T5) | 6.5 (VPTQ T5) |
| Llama-3-70B | 11.9 (VPTQ T5) | 5.2 (VPTQ T5) | 3.3 (VPTQ T5) |
| Mistral-7B | 1535 (2.125b) | — | 4.83 (4.125b, VPTQ T5) |

**GPTQ 4-bit (g128) is the Zone-B scalar floor: ≈ 5.5 WT2 on Llama-2-7B (5.49–5.65 across harnesses [T2, T3]), ≈ 3.3 on Llama-3-70B.** Below 3 bits it collapses — no scalar-uniform format can dominate Zone A.

---

## 7. The bar Fusion's uniform+MX formats must beat

### 7.1 Zone A — 2.00–3.75 BPW (codebook regime)

Best-published anchors (WT2, convention B unless noted; each row names its source):

| BPW anchor | Llama-2-7B | Llama-2-13B | 70B-class | GGUF scalar floor (llama.cpp harness) |
| --- | --- | --- | --- | --- |
| ~2.0–2.1 | **6.13** VPTQ 2.02b [T1]; 6.19 QuIP# 2.0 [T2]; 6.59 AQLM 2.02b [T1] | **5.32** VPTQ 2.02b [T1]; 5.60 AQLM 1.97b [T1] | **3.91–3.94** QuIP# 3.91 / AQLM 3.94 / VPTQ 3.93 [T1/T2] | IQ2_XXS 2.06 → 7.07 (7B), 4.08 (70B) [T1-code] |
| ~2.3 | **5.95** VPTQ 2.26b [T1]; 6.29 AQLM 2.29b [T1] | 5.37 AQLM 2.19b [T1] | 3.78 IQ2_XS 2.31 [T1-code] | IQ2_XS 2.31 → 6.31 (7B), 5.29 (13B) [T1-code] |
| ~2.5–2.8 | 5.64 VPTQ-Mistral 2.04 (Mistral) [T1] | **4.94** AQLM 2.76b [T1]; 5.28 VPTQ 2.18b [T1] | — | IQ2_M 2.7, Q2_K_S 2.5625 pure [T1-code; PPL T3] |
| ~3.0–3.1 | **5.46** AQLM 3.04b [T1]; GPTQ 3.00 → 8.06 [T2] | 4.78 AQLM★ 3.03b [T1] | **3.35–3.36** QuIP#★ 3.00 / AQLM★ 3.01 (70B) [T2]; VPTQ L3-70B 3.01→3.81 [T1] | IQ3_XXS 3.06 [T1-code; PPL T3]; Q3_K_S +1.6321 @ L3-8B [T1-code] |
| ~3.3–3.75 | — | — | — | IQ3_XS 3.3, IQ3_S 3.44 (beats Q3_K_S), IQ3_M 3.66 [T1-code] |

**Dominance bar statements (Zone A):**
1. At ≤2.1 BPW the bar is **~6.1 WT2 (7B)** (VPTQ/QuIP#) and **~3.9 (70B)** — a uniform scalar format cannot reach this; beating it requires vector/codebook structure or equivalent entropy coding. Fusion's uniform formats should *not* be expected to dominate ≤2.1 BPW; the MX mixed formats (E2M1/E4M3/E8M0 regions) are the contenders there.
2. At 2.3–2.6 BPW the bar tightens to **~5.95 (7B) / ~5.28 (13B) / ~3.78 (70B)**.
3. At 3.0–3.1 BPW the learned-codebook bar is **~5.46 (7B)**, but the **e2e-finetuned 70B bar is ~3.35** — inside 5% of FP16 (3.12). GGUF's IQ3_S (3.4375) claims to beat Q3_K_S at equal bpw [T1-code].
4. Every +0.25 BPW step in this zone historically buys **0.3–0.8 PPL** (e.g. 7B: 6.13→5.95→(≈5.5)→5.46; 70B IQ2: 4.079→3.783) — the Staircase Contract must show ≥0.1–0.2 PPL per step here to stay credible vs. these curves.

### 7.2 Zone B — 4.00–5.75 BPW (near-lossless regime)

| BPW anchor | Best-known quality (WT2) | Source |
| --- | --- | --- |
| ~4.0–4.1 | **5.21** Llama-2-7B (AQLM 4.04b) [T1]; 5.28 SpQR 3.98b [T2]; 5.29 QuIP# 4.02b [T2]; 5.49 GPTQ 4.00b [T2] | convention B |
| ~4.25 | IQ4_XS (4.25 bpw) — designed to beat Q4_K_S (4.58, +0.2689 @ L3-8B) at lower bpw [T1-code; T3 for exact PPL] | llama.cpp |
| ~4.5–4.9 | IQ4_NL 4.50 [T1-code]; Q4_K_M ≈4.85–4.9 eff., **+0.1754 PPL @ Llama-3-8B** [T1-code]; AWQ/GPTQ w4g128 ≈4.25–4.3 eff. (4 + 2·16/128 bits for scales/zeros, computed) with ≈5.5 @ 7B [T2] | mixed |
| ~5.0 | AQLM 5.02b → **5.16** (7B) [T1]; GPTQ 3.94b 13B → 4.65 [T1] | convention B |
| ~5.5–5.75 | Q5_K_S +0.1049, **Q5_K_M (+0.0569 PPL @ Llama-3-8B ≈ 0.9% rel.)** [T1-code]; AQLM 4.14b 70B → 3.19 (vs FP16 3.12) [T1] | mixed |

**Dominance bar statements (Zone B):**
1. At 4.0–4.3 BPW the bar is **~5.2–5.3 WT2 (7B)** — i.e. within ~0.1–0.2 PPL of FP16 (5.12). GPTQ w4g128 (5.49) is the *floor*, AQLM/SpQR/QuIP# the ceiling; Fusion uniform formats must land ≤5.5 here and MX formats should target ≤5.3.
2. At ~4.85 BPW (Q4_K_M point) the industry bar is **+0.18 PPL ≈ 2.9% relative error on Llama-3-8B**; a Fusion format that matches Q4_K_M quality at ≤4.5 BPW dominates the most-deployed point in the ecosystem.
3. At 5.5–5.75 BPW the bar is **+0.057 PPL ≈ 0.9% relative** (Q5_K_M) — near-lossless; the Staircase Contract at these steps must demonstrate measurable-but-tiny deltas (KL/PPL on ≥2 models) to prove the step is worth 0.25 BPW.
4. Zone B is also where **VQ methods stop helping** (AQLM/QuIP# ≈ GPTQ ± 0.1 at 4-bit [T1/T2]) and where scale-precision (fp16 vs 6-bit scales, MX E8M0 shared scales) and group size become the levers.

### 7.3 Group-size cheat sheet (per method)

| Method | Vector/group | Codebook | Scale storage | Adaptive |
| --- | --- | --- | --- | --- |
| AQLM | 8 weights | learned, 2^16 entries, 1–2 books (additive sum) | fp16 embed-scales | beam search + FT |
| QuIP# | 16 weights | fixed E8-lattice (E8P / RVQ variants) | sign vectors <0.01 bpw | BlockLDLQ + FT |
| VPTQ | v = 6–8 weights | learned per-attribute, up to 2^16–2^18 centroids + residual books | per-layer allocation | Hessian-guided, no weight FT |
| GGUF IQ | 8 (lattice) / 4–32 (lookup) | hand-designed E8/D4 subsets or 16-value grid | 6-bit / fp16 per block | imatrix-weighted error |
| GGUF Q_K | 16–256 super-blocks | uniform grid | 4–8 bit scales/mins | tensor mixes (_S/_M/_L) |
| AWQ | 128 | uniform grid (asym) | fp16 scales+zeros | per-channel scale search |
| GPTQ | 128 (or none) | uniform grid | fp16 scales | Hessian rounding + act-order |

---

## 8. Gaps / to-verify (do not cite as hard bars yet)

1. **QuIP# paper's own Table 2/4 numbers** (2/2.5/3/3.5/4-bit ladder for Llama-2 7B/13B/70B, convention A 2048) — tables are images in arXiv/ar5iv HTML. Verify via the ICML/OpenReview PDF. Expected to anchor the 2.5/3.5-bit midpoints Fusion's K-shift tiers step through.
2. **AWQ Llama-2 numeric rows** (w4g128/w3g128 WT2) — paper Table 4 is an image; OmniQuant Table 1 likewise. Fetch the MLSys proceedings PDF or OmniQuant appendix tables.
3. **IQ3_XXS/IQ3_XS/IQ4_XS/IQ1_S/IQ1_M published PPL tables** — PR bodies (#5747 etc.) contain tables that render as images; extract via browser or by running `llama-perplexity` locally on Llama-2-7B/Llama-3-8B reference GGUFs.
4. **GPTQ paper's own OPT-family numbers** (OPT-175B 4-bit ≈ 8.28 WT2, commonly cited [T3]) — worth one fetch if Fusion reports OPT-family comparisons.
5. **Post-2024 codebook SOTA** (QTIP — trellis quantization, Cornell-RelaxML's successor to QuIP#; ik_llama.cpp IQK/IQ*_K trellis types) — out of scope for this note's method list but relevant before freezing the 137-format ladder: QTIP claims better-than-QuIP# at 2–4 bits (repo banner: "Our latest method, QTIP … even higher quality" [T1]).

## 9. Sources (fetched 2026-11-29)

- AQLM: https://arxiv.org/abs/2401.06118 (v3 HTML; Tables 1, 2, 6, 7, 10, 13) · repo https://github.com/Vahe1994/AQLM
- QuIP#: https://arxiv.org/abs/2402.04396 (ar5iv HTML capture; §3–6) · repo https://github.com/Cornell-RelaxML/quip-sharp (README, codebook names E8P12/E8P12RVQ3B/E8P12RVQ4B)
- VPTQ: https://arxiv.org/abs/2409.17066 (v2 HTML; Tables 2–7) · repo https://github.com/microsoft/VPTQ (tech-report early-results table, model-naming/bpw convention)
- llama.cpp: `tools/quantize/quantize.cpp` QUANT_OPTIONS (bpw + Llama-3-8B ΔPPL) · PRs #4773, #4856 (IQ2 PPL table), #4897 (imatrix), #4872 (Q2_K_S 2.5625 bpw), #5676 (IQ3_S 3.4375), #5747 (IQ4_XS 4.25) · ik_llama.cpp discussion #8 (IQK design, Llama-3 information-density analysis)
- AWQ: https://arxiv.org/abs/2306.00978 (v2 HTML; §2, Tables 1–3, App. C)
- GPTQ/OPTQ: https://arxiv.org/abs/2210.17323 (mechanism as described in AQLM/AWQ/VPTQ papers; numbers via their re-measurements)
- OmniQuant (context for AWQ/OmniQuant-class scalar baselines): https://arxiv.org/abs/2308.13137
