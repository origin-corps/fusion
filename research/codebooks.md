# Codebook / PTQ Landscape — Fusion Dominance Baselines

**Date:** 2026-11-29 · **Status:** research note (evidence-cited) · **Scope:** the quality bar
that Fusion's uniform-INT + MX format ladder must beat in the two dominance zones
(**Zone A: 2–3.75 BPW**, **Zone B: 4–5.75 BPW**), per the 137-format ladder design context.

Methods covered: **AQLM, QuIP#, VPTQ** (learned-codebook vector quantization),
**GGUF IQ-K quants** (llama.cpp hand-designed codebook/lookup quants),
**AWQ, GPTQ** (scalar grouped PTQ, the industrial floor),
**QTIP** (trellis-coded quantization, NeurIPS 2024 — added in the second verification pass, §6b).

Evidence tiers used below:
- **[T1] primary paper table** — number read directly from the paper's own result table (arXiv HTML/ar5iv, fetched 2026-11-29).
- **[T1-code] primary code** — number read from llama.cpp source/PR text (fetched 2026-11-29).
- **[T2] same-harness quote** — baseline number re-measured by another paper (VPTQ Tab.4/5 re-measures QuIP#/AQLM/GPTQ; AQLM Tab.1 re-measures QuIP#/GPTQ/SpQR). Useful for apples-to-apples, but the harness differs from the original paper's.
- **[T3] unverified-in-this-pass** — cited by community/secondary sources or table rendered as image in the primary source; needs a follow-up browser pass before being treated as a hard bar.

**Second pass (2026-11-29):** the five [T3] to-verify items of §8 were re-verified from primary sources — the arXiv PDFs **and their LaTeX e-print sources** (tables read from the papers' own .tex), plus llama.cpp PR bodies and comment threads fetched as raw markdown via api.github.com. Every number below carries its tier; the remaining [T3]s are listed in §8 with the reason a primary source cannot provide them.

---

## 0. Reading conventions (critical — numbers are NOT comparable across harnesses)

Two WikiText-2 perplexity conventions coexist and differ by ~0.3–0.5 PPL at equal quality:

| Convention | Users | Llama-2-7B FP16 | Llama-2-13B FP16 | Llama-2-70B FP16 |
| --- | --- | --- | --- | --- |
| **A: "2048-ctx"** (LLaMA-1-style eval, wikitext-2 test, seq 2048) | AWQ, OmniQuant, GPTQ-for-LLaMa era | ≈ 5.47 | — | — |
| **B: "native-ctx"** (wikitext-2, model-native seq: 4096 for Llama-2, 2048/8192 others) | AQLM, QuIP# (final), VPTQ, QTIP (2048 for Llama-1, 4096 for Llama-2, 8192 for Llama-3/3.1) | **5.12** | **4.57** | **3.12** |

Sources: FP16 row-B values are the AQLM paper's Table 1 [T1] and VPTQ paper's Table 4 [T1] (identical: 5.12/4.57/3.12); QTIP Table 5 confirms 5.12/4.57/3.12 for Llama-2 [T1]. QTIP's Llama-3 harness is different again: BF16 Llama-3-8B = 5.54 at ctx 8192 vs VPTQ's 6.14 at ctx 2048 — never mix them. QuIP# paper explicitly warns: "OmniQuant and AWQ use 2048 for Llama 2 while AQLM uses 4096; we report both sets of numbers" (QuIP# §6.1, ar5iv capture) [T1]. **Rule for Fusion baselines: only compare within one convention; when quoting a bar, name its convention.**

Additional conventions:
- **AQLM "Avg bits" includes codebook + finetuned-parameter overhead** (e.g. "2.02" for nominal 2-bit) [T1].
- **GGUF nominal bpw** is the `llama-quantize` tool's own description string [T1-code]: IQ1_S 1.56, IQ1_M 1.75, IQ2_XXS 2.06, IQ2_XS 2.31, IQ2_S 2.5, IQ2_M 2.7, IQ3_XXS 3.06, IQ3_XS 3.3, IQ3_S 3.44, IQ3_M 3.66 (mix), IQ4_XS 4.25, IQ4_NL 4.50. `_M`/`_L` k-quant mixes are model-dependent (~Q4_K_M ≈ 4.85 bpw on 8B; 4.58 GiB file for Llama-3-8B, 8.03 B params → ≈4.9 bpw computed).
- **llama.cpp ppl deltas** in `quantize.cpp` are Δ vs FP16 on Llama-3-8B [T1-code]; llama.cpp does **not** publish the FP16 base for Llama-3-8B — 6.14 is VPTQ's HF-harness value @ ctx 2048, not llama.cpp's (see §4b for llama.cpp's measured FP16 bases on other models).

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
Baselines in AQLM's own harness [T2]: GPTQ 3.00b→8.06, GPTQ 4.00b→5.49 (7B); SpQR 2.98b→6.20, 3.98b→5.28 (7B); QuIP# (outdated version at AQLM submission) 2.02b→8.22 (7B), 2.01b→6.06 (13B), 2.01b→4.16 (70B). AQLM's 8.22 exactly equals QuIP#'s own *no-FT* 4096-ctx Table 4 value (§2) — the AQLM snapshot most likely measured the no-FT variant [inference from matching values, not stated by either paper].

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

**BPW–quality points — the paper's own tables**, verified 2026-11-29 from the arXiv LaTeX source of 2402.04396v2 (`tab/ppl_2048.tex` = paper Table 2, ctx 2048; `tab/ppl_4096.tex` = paper Table 4, ctx 4096) [T1]. W2 columns:

Table 2 (ctx 2048, convention A):

| Model | FP16 | AWQ 4b | OmniQ 4b | QuIP# 4b | QuIP# 3b | QuIP# 2b |
| --- | --- | --- | --- | --- | --- | --- |
| Llama-2-7B | 5.47 | 6.15 | 5.74 | **5.56** | **5.79** | **6.66** |
| Llama-2-13B | 4.88 | 5.12 | 5.02 | **4.95** | **5.10** | **5.74** |
| Llama-2-70B | 3.32 | — | 3.47 | **3.38** | **3.56** | **4.16** |
| Llama-1-7B | 5.68 | 6.08 | 5.86 | **5.76** | **5.98** | **6.86** |
| Llama-1-65B | 3.53 | 3.76 | 3.71 | **3.60** | **3.78** | **4.36** |

Table 4 (ctx 4096, convention B; QuIP# rows are **e2e-finetuned** unless marked):

| Model | FP16 | QuIP# 4b | QuIP# 3b | QuIP# 2b | 2b no-FT | 2b no-E8 | QuIP (v1) 2b | AQLM 2b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Llama-2-7B | 5.12 | 5.19 | 5.41 | **6.19** | 8.22 | 11.2 | — | 6.93 (2.02b) |
| Llama-2-13B | 4.57 | 4.63 | 4.78 | **5.35** | 6.06 | 7.04 | 13.5 | 5.70 (1.97b) |
| Llama-2-70B | 3.12 | 3.18 | 3.35 | **3.91** | 4.16 | 4.58 | 5.90 | 3.94 (2.07b) |

3/4-bit no-FT (7B/13B/70B): 3-bit 5.60/4.90/3.41; 4-bit 5.22/4.65/3.18. C4 columns extracted likewise (2-bit @4096: 8.16/7.20/5.71).

**This closes the old 8.22-vs-6.19 conflict:** 6.19 is QuIP#'s own fine-tuned 4096-ctx 2-bit value, 8.22 is the *no-FT* variant of the same table — which is what the AQLM harness measured. **Use 6.19 as the 2-bit bar among FT methods and 8.22 as the no-FT bar** [T1]. Cross-check: VPTQ Tables 4/5 quote QuIP#'s numbers identically (6.19/5.35/3.91 @2b; 5.19/4.63/3.18 @4b; 5.41/4.78/3.35 @3b) [T1, two independent papers]. Cross-harness [T2] snapshots kept for provenance: AQLM T6/T10/T13 quote QuIP#★ 3.00→3.35 (70B, = QuIP#'s own 3.35), 3.04→5.41 (7B, = own 5.41), 4.02→5.29 (7B), 2.01→6.02 (Mistral), 4.01→4.85 (Mistral).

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
| Llama-2-7B | 5.12 | 2.02→**6.13** | 2.26→**5.95** | 3.02→**5.43** | 4.01→**5.26** |
| Llama-2-13B | 4.57 | 2.02→**5.32** | 2.18→**5.28** | 3.03→**4.79** | 4.02→**4.64** |
| Llama-2-70B | 3.12 | 2.07→**3.93**; 2.11→**3.92** | — | 3.01→**3.34** | 4.01→**3.19** |
| Llama-3-8B | 6.14 | 2.08→**9.29**; 2.24→9.19 | — | 3.03→**6.97** | 4.03→**6.42** |
| Llama-3-70B | 2.90 | 2.02→**5.60**; 2.07→5.66 | — | 3.01→**3.81** | 4.05→**3.15** |
| Mistral-7B | 4.77 | 2.04→**5.64** | — | 3.03→**4.96** | 4.03→**4.81** |

Same-harness baselines from VPTQ Tables 4/5/6 (all [T2], verified against the LaTeX tables): GPTQ 2.125b → 50.75 (7B, T4) / 43.84 (13B, T4) / NaN (70B, T4) / 2.1·10² (L3-8B, T6) / 11.9 (L3-70B, T6); GPTVQ 2.25b → 6.71 (7B), 4.25 (70B); DB-LLM 2.01b → 7.23 (7B); QuIP (v1) 2b → 85.1 (L3-8B), 13 (L3-70B). **GPTQ-class scalar quantization collapses below ~3 bits** — the entire 2–3.75 zone belongs to codebook methods.

**Second-pass verification:** arXiv id confirmed from the PDF stamp (2409.17066v2, [cs.AI], 22 Oct 2024); every cell in the table above re-read from the paper's LaTeX result tables (`result_table/*.tex`) — all match; the Llama-2 3/4-bit cells (previously blank) come from Table 5 [T1].

---

## 4. GGUF IQ-K quants (llama.cpp) — hand-designed codebooks + importance matrix

**Sources:** `tools/quantize/quantize.cpp` QUANT_OPTIONS table [T1-code, re-fetched from master 2026-11-29 and re-verified string-by-string]; PR bodies (+ selected comment threads) fetched as raw markdown via api.github.com on 2026-11-29: PRs [#4773](https://github.com/ggml-org/llama.cpp/pull/4773) (IQ2_XXS), [#4856](https://github.com/ggml-org/llama.cpp/pull/4856) (IQ2_XS + PPL table), [#4897](https://github.com/ggml-org/llama.cpp/pull/4897) (imatrix quantization), [#4872](https://github.com/ggml-org/llama.cpp/pull/4872) (Q2_K_S), [#5196](https://github.com/ggml-org/llama.cpp/pull/5196) (IQ3_XXS, "SOTA 3-bit quants", merged 2024-01-30 — text PPL tables), [#5590](https://github.com/ggml-org/llama.cpp/pull/5590) (IQ4_NL, merged 2024-02-21 — text PPL tables incl. FP16 bases), [#5676](https://github.com/ggml-org/llama.cpp/pull/5676) (IQ3_S/IQ3_M, merged 2024-02-24 — body graph + @Artefact2 KL-delta table in comments), [#5747](https://github.com/ggml-org/llama.cpp/pull/5747) (IQ4_XS, merged 2024-02-27 — body graph + @Artefact2 KL-delta table in comments), [#5453](https://github.com/ggml-org/llama.cpp/pull/5453) (IQ1_S, "1.5 bit quantization", merged 2024-02-18 — text table), [#6302](https://github.com/ggml-org/llama.cpp/pull/6302) (IQ1_M, 1.75 bpw, merged 2024-03-26 — text table), ik_llama.cpp [discussion #8](https://github.com/ikawrakow/ik_llama.cpp/discussions/8) (IQK design analysis).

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

(b) K-quant ΔPPL vs FP16 on **Llama-3-8B** (`quantize.cpp` descriptions, re-verified against master 2026-11-29) [T1-code]: Q2_K +3.5199, Q2_K_S +3.1836, Q3_K_S +1.6321, Q3_K_M +0.6569, Q3_K_L +0.5562, Q4_K_S +0.2689, Q4_K_M **+0.1754**, Q5_K_S +0.1049, Q5_K_M **+0.0569**, Q6_K +0.0217, Q8_0 +0.0026; legacy Q4_0 +0.4685. (The absolute FP16 base for Llama-3-8B is not published by llama.cpp — still [T3]; 6.14 is VPTQ's HF-harness number, not comparable. For scale: llama.cpp's own measured FP16 WT2 bases @4096 (PR #5590 Table 3) are Llama-2-7B 4.9352, 13B 4.4173, 70B 3.0262, Mistral-7B 4.7920 — i.e. llama.cpp's harness reads ~0.2–0.4 PPL lower than paper harnesses (L2-7B 4.94 vs 5.12); never mix the two.)

(c) IQ3/IQ4 PPL — verified numbers [T1-code]:
- **IQ3_XXS (3.0625 bpw, PR #5196)** — text tables in the PR body. PPL @ ctx 512 (imatrix from wiki.train.raw): Llama-2-7B Q3_K_XS 6.3633 → **6.3013**; 13B 5.5148 → **5.4469**; 70B 3.7808 → **3.7268**; Mistral-7B 6.1632 → **6.0578**; Mixtral-8x7B 4.5174 → **4.4570**. PPL @ ctx 4096 (IQ3_XXS only): Llama-2-7B **5.3724**, Mistral-7B **5.0700**, 13B **4.6948**, Mixtral **3.7689**, 70B **3.2757** (llama.cpp harness; its FP16 L2-7B base is 4.9352, not the papers' 5.12).
- **IQ3_S / IQ3_M (PR #5676)**: the body's result table is a graph image — no absolute PPL in text. Verified text claims: IQ3_S (3.4375 bpw, same size as Q3_K) cuts quantization error vs Q3_K_S by **40–70%** depending on model; **IQ3_M ≈ Q3_K_M PPL at −0.15 bpw**; Q3_K_XS redefined as an IQ3_XXS+IQ3_S mix ≈3.25 bpw — this mix is what `quantize.cpp` now ships as IQ3_XS (3.3 bpw). @Artefact2's independent KL-delta table (PR #5676 comment, Mistral-7B wikitext): ln(PPL(Q)/PPL(FP16)) — IQ3_XXS 3.21 eff. → **+6.1%**; IQ3_XS mix 3.32 → **+4.7%**; Q3_K_S 3.50 → **+5.2%**; IQ3_S 3.52 → **+3.1%**; IQ3_M 3.63 → **+2.7%**; Q3_K_M 3.89 → **+2.6%**.
- **IQ4_XS (PR #5747)**: body graph only; text: routing attn_k/attn_q through IQ3_S would give ~4.1 bpw at +0.3% PPL (rejected for CPU speed). @Artefact2 (PR #5747 comment, Mistral-7B): IQ4_XS 4.32 eff. → **+0.79%** PPL; IQ4_NL 4.56 → +0.74%; Q4_K_S 4.57 → +0.81%; Q4_K_M 4.83 → +0.60%; Q5_K_S 5.52 → +0.05%; Q6_K 6.57 → −0.08%.
- **IQ4_NL (PR #5590)** — absolute text tables (imatrix, llama.cpp harness) @ctx 4096 (2048 for Llama-1): FP16 4.9352 (L2-7B) / 4.4173 (13B) / 3.0262 (70B) / 4.7920 (Mistral); Q4_K_S 4.9831 / 4.4526 / 3.0616 / 4.8291; Q4_0 5.0259 / 4.4733 / — / 4.8570; IQ4_NL (4.5 bpw) 4.9894 / 4.4641 / 3.0699 / 4.8338. Also quotes the QuIP# paper's 4-bit quantization errors: 7B QuIP# **1.37%** / AQLM 1.76%; 70B QuIP# 1.92% / AQLM 1.60% [T2 for the quoted QuIP# values].

(d) IQ1_S (1.56) / IQ1_M (1.75) — verified PPL tables [T1-code]:
- **IQ1_S (PR #5453, "1.5 bit quantization", merged 2024-02-18)** — final-version table (context not stated in the PR): Llama-1-7B **17.93**, 13B **9.619**, 30B **7.564**; Llama-2-7B **15.33**, 13B **9.167**, 70B **5.675**; Mistral-7B **10.80**; Mixtral-8x7B **7.261**. Beats PB-LLM (1.7 bpw, L2-7B 69.20) and BiLLM (~1.1 bpw, L2-7B 32.48) at 1.56 bpw. Codebook: 512 selected 8-D ternary points (−1/0/1), not an E8 lattice.
- **IQ1_M (PR #6302, merged 2024-03-26)** — 2048-entry codebook, blocks of 16, per-8 shifts, 1.75 bpw (ctx 2048 for Llama-1, 4096 otherwise; rms_norm_eps tuned per model): Llama-1-7B IQ1_S 12.83 → IQ1_M **10.13**; 13B 8.338 → **7.236**; 30B 6.722 → **6.053**; Llama-2-7B 11.86 → **9.335**; 13B 7.741 → **6.842**; 70B 5.211 → **4.829**; Mistral-7B 10.42 → **8.162**; Mixtral 6.168 → **5.574**. (The IQ1_S column here beats PR #5453's numbers because of the tuned rms_norm_eps — both tables quoted as published.)
- Constraint confirmed: default FTYPE mixes raise IQ1_S to **1.78 bpw effective**, still ×2.52 PPL on Mistral-7B (@Artefact2 KL table) — IQ1 is a large-model format, not a 7B bar [T1-code].

---

## 5. AWQ — Activation-aware Weight Quantization (MLSys 2024)

**Paper:** arXiv [2306.00978](https://arxiv.org/abs/2306.00978) (v2, MIT Han Lab) · **Code:** https://github.com/mit-han-lab/llm-awq (+ casper-hansen/AutoAWQ kernels)

**Core mechanism** [T1]:
- Observation: **0.1–1% of weight channels ("salient") carry most of the quality**; salience is determined by *activation* magnitude, not weight magnitude (Table 1: INT3-g128 OPT-6.7B, keeping 1% salient channels in FP16: 43.2 → 13.0 PPL).
- Instead of mixed precision (hardware-hostile), **per-channel equivalent scaling**: scale salient channels up by s and inversely scale activations — relative quantization error of salient channels shrinks by 1/s; s = s_X^α with a single grid-searched α ∈ [0,1] (Eq. 4), plus MSE-optimal weight clipping. **No backprop, no reconstruction** → resists calibration overfitting.
- **Group size 128** default (asymmetric, fp16 scales + zeros); applied to linear layers; fused kernels give 2.7–3.9× decode speedup vs HF FP16.
- Limitation (paper §App.C): with no grouping, AWQ can protect only one channel — grouping is essential. QuIP# paper (§6.1) reports "AWQ falls apart at even 2.15 bits" [T2].

**BPW–quality points (paper Table 4, verified 2026-11-29 from the arXiv LaTeX source `figure_text/tab_opt_acc.tex`; convention A, 2048 ctx)** [T1]:

| Model | FP16 | RTN w3g128 | GPTQ w3g128 | GPTQ-R w3g128 | **AWQ w3g128** | RTN w4g128 | GPTQ w4g128 | GPTQ-R w4g128 | **AWQ w4g128** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Llama-2-7B | 5.47 | 6.66 | 6.43 | 6.42 | **6.24** | 5.73 | 5.69 | 5.63 | **5.60** |
| Llama-2-13B | 4.88 | 5.52 | 5.48 | 5.41 | **5.32** | 4.98 | 4.98 | 4.99 | **4.97** |
| Llama-2-70B | 3.32 | 3.98 | 3.88 | 3.86 | **3.74** | 3.46 | 3.42 | 3.43 | **3.41** |
| LLaMA-1-7B | 5.68 | 7.01 | 8.81 | 6.53 | **6.35** | 5.96 | 6.22 | 5.83 | **5.78** |
| LLaMA-1-65B | 3.53 | 4.24 | 4.17 | 4.21 | **3.95** | 3.67 | 3.66 | 3.66 | **3.62** |

FP16 5.47/4.88/3.32 matches QuIP#'s Table 2 FP16 row exactly — same convention confirmed [T1 cross-check]. At w4g128 AWQ beats GPTQ-R by 0.02–0.09 PPL and RTN by 0.13–0.22 — the old "AWQ ≈ GPTQ ± 0.1" guess is confirmed [T1]. **Harness conflict documented:** QuIP#'s Table 2 re-measures AWQ far worse (L2-7B 6.15 @ 4-bit, 24.0 @ 3-bit; 13B 5.12 @ 4-bit) — a ~0.5 PPL disagreement with AWQ's own 5.60 that neither paper reconciles; quote AWQ's own Table 4 as its claim and QuIP#'s re-measurement as an adversarial data point [T1/T2 conflict, documented]. **Llama-3: no primary AWQ numbers exist** — the v2 PDF is stamped 2023-10-03, before Llama-3 (Apr 2024); any AWQ-on-Llama-3 figure would be community-run [T3, reason: the source cannot exist]. Verified in-text data points (unchanged): OPT-6.7B INT3-g128 23.54 (s=1, RTN) → **11.92** (s=2, Table 2) [T1].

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
| Llama-3-8B | 2.1·10² (VPTQ T6) | 8.2 (VPTQ T6) | 6.5 (VPTQ T6) |
| Llama-3-70B | 11.9 (VPTQ T6) | 5.2 (VPTQ T6) | 3.3 (VPTQ T6) |
| Mistral-7B | 1535 (2.125b) | — | 4.83 (4.125b, VPTQ T7) |

**GPTQ 4-bit (g128) is the Zone-B scalar floor: ≈ 5.5–5.7 WT2 on Llama-2-7B (5.49 in AQLM/VPTQ harnesses [T2]; 5.69 in AWQ's own harness [T1]), ≈ 3.3 on Llama-3-70B.** Below 3 bits it collapses — no scalar-uniform format can dominate Zone A.

---

## 6b. QTIP — Quantization with Trellises and Incoherence Processing (NeurIPS 2024; post-2024 codebook SOTA)

**Paper:** arXiv [2406.11235](https://arxiv.org/abs/2406.11235) (v4, PDF stamp verified) · **Code:** https://github.com/Cornell-RelaxML/qtip (repo metadata verified 2024-06-17 creation; Cornell-RelaxML = QuIP#'s authors). **Caution:** arXiv 2409.17166 is a different paper (ScriptSmith, IBM) — do not use that id.

**Core mechanism** [T1]:
- Replaces the VQ codebook with **trellis-coded quantization (TCQ)**: codewords are nodes of a stateful trellis, so effective dimensionality is unbounded (T_x×T_y = 16×16 weight blocks quantized as one sequence, matching 16×16 MMA tiles) instead of QuIP#'s 16-dim groups. The paper attributes the quality gain to dimensionality: at 3/4-bit 70B, fine-tuning changes nothing and "the improvement over QuIP# is purely from dimensionality" (§6).
- Hardware recipe: **"bitshift" trellis** (from RPTC) — the next group of V weights decodes by a kV-bit shift, no stored trellis structure, parallel decode; **compute-based random Gaussian codes** — 1MAD / 3INST (lookup-free, ~2 instructions/weight) and HYB (differentiable 2 KiB LUT that fits L1) — producing the pseudo-random decorrelated code without storing codebooks.
- Incoherence processing as in QuIP# (RHT); TCQ used inside BlockLDLQ (drop-in VQ replacement for any rounding framework). Table 5 = HYB code **fine-tuned with QuIP#'s methodology**; Table 3 = pure-computed codes, **no fine-tuning**.

**BPW–quality points (WT2)** [T1, paper Tables 5/3/7/8, read from the arXiv LaTeX source]:

| Model (ctx) | FP16 | QTIP 4b | QTIP 3b | QTIP 2b | QuIP# 2b (FT) | QTIP 2b no-FT |
| --- | --- | --- | --- | --- | --- | --- |
| Llama-2-7B (4096) | 5.12 | **5.17** | **5.28** | **5.86** | 6.19 | 6.82 (3INST) |
| Llama-2-13B (4096) | 4.57 | **4.61** | **4.69** | **5.11** | 5.35 | 5.52 (3INST) |
| Llama-2-70B (4096) | 3.12 | **3.16** | **3.26** | **3.70** | 3.91 | 3.87 (1MAD) |
| Llama-1-7B (2048) | 5.68 | 5.72 | 5.85 | **6.52** | 6.86 | — |
| Llama-3-8B (8192) | 5.54 | 5.67 | **6.01** | **7.33** | 7.84 | — |
| Llama-3-70B (8192) | 2.59 | **2.75** | **3.18** | **4.97** | 5.77 | — |

Every QTIP cell beats QuIP# at equal nominal bits (2-bit 7B −0.33, 3-bit 70B −0.33, 2-bit 70B −0.21). No-FT QTIP beats *fine-tuned* QuIP#/AQLM on almost all sizes (Table 3 caption; AQLM publishes no no-FT numbers). QTIP's Llama-3 harness (BF16 8B = 5.54 @ 8192) differs from VPTQ's (6.14 @ 2048) — not comparable.

**Beyond-Llama anchors (instruct-tuned, ctx 8192, paper Table 8)** [T1]: Llama-3.1-405B: QTIP 4b → 1.79 / 3b → 2.05 / **2b → 3.29** W2 (Meta FP8 reference 1.70); 70B-Inst: 2b → **5.08** vs PV-Tuning (2.01b) 5.70; 8B-Inst: 2b → **7.82** vs PV-Tuning 8.45.

---

## 7. The bar Fusion's uniform+MX formats must beat

### 7.1 Zone A — 2.00–3.75 BPW (codebook regime)

Best-published anchors (WT2, convention B unless noted; each row names its source):

| BPW anchor | Llama-2-7B | Llama-2-13B | 70B-class | GGUF scalar floor (llama.cpp harness) |
| --- | --- | --- | --- | --- |
| ~2.0–2.1 | **5.86** QTIP 2.00b [T1]; 6.13 VPTQ 2.02b [T1]; 6.19 QuIP# 2.00 [T1]; 6.59 AQLM 2.02b [T1] | **5.11** QTIP [T1]; 5.32 VPTQ 2.02b [T1]; 5.35 QuIP# [T1]; 5.60 AQLM 1.97b [T1] | **3.70** QTIP [T1]; 3.91 QuIP# [T1]; 3.93 VPTQ [T1]; 3.94 AQLM [T1] | IQ2_XXS 2.06 → 7.07 (7B), 4.08 (70B) [T1-code] |
| ~2.3 | **5.95** VPTQ 2.26b [T1]; 6.29 AQLM 2.29b [T1] | 5.37 AQLM 2.19b [T1] | 3.78 IQ2_XS 2.31 [T1-code] | IQ2_XS 2.31 → 6.31 (7B), 5.29 (13B) [T1-code] |
| ~2.5–2.8 | 5.64 VPTQ-Mistral 2.04 (Mistral) [T1] | **4.94** AQLM 2.76b [T1]; 5.28 VPTQ 2.18b [T1] | — | IQ2_S 2.55 eff. → +18.8%, IQ2_M 2.76 eff. → +13.0%, Q2_K_S 2.79 eff. → +17.4% PPL (Mistral-7B KL-deltas, Artefact2) [T1-code] |
| ~3.0–3.1 | **5.28** QTIP 3.00b [T1]; 5.41 QuIP# 3.00 [T1]; 5.46 AQLM 3.04b [T1]; GPTQ 3.00 → 8.06 [T2] | **4.69** QTIP [T1]; 4.78 QuIP# [T1]; 4.78 AQLM★ 3.03b [T1] | **3.26** QTIP [T1]; 3.35 QuIP#★ [T1]; 3.36 AQLM★ [T1]; VPTQ L3-70B 3.01→3.81 [T1] | IQ3_XXS 3.06 → 5.3724 (7B @4096, llama.cpp harness) [T1-code]; Q3_K_S +1.6321 @ L3-8B [T1-code] |
| ~3.3–3.75 | — | — | — | IQ3_XS 3.30 → +4.7%, IQ3_S 3.44 → +3.1%, IQ3_M 3.66 → +2.7% vs Q3_K_S 3.50 → +5.2% PPL (Mistral-7B KL-deltas) [T1-code] |

**Dominance bar statements (Zone A):**
1. At ≤2.1 BPW the best-published bar is now **QTIP 2.00b (FT): 5.86 WT2 (7B) / 5.11 (13B) / 3.70 (70B)** [T1]; pre-QTIP it was ~6.1 / ~5.3 / ~3.9 (VPTQ/QuIP#). QTIP *without* fine-tuning: 6.82 / 5.52 / 3.87 [T1]. A uniform scalar format cannot reach this; beating it requires vector/codebook/trellis structure or equivalent entropy coding. Fusion's uniform formats should *not* be expected to dominate ≤2.1 BPW; the MX mixed formats (E2M1/E4M3/E8M0 regions) are the contenders there.
2. At 2.3–2.6 BPW the bar tightens to **~5.95 (7B) / ~5.28 (13B) / ~3.78 (70B)**.
3. At 3.0–3.1 BPW the learned-codebook bar is **~5.28–5.46 (7B)** (QTIP 5.28 / QuIP# 5.41 / AQLM 5.46) and the **70B bar is ~3.26–3.36** (QTIP 3.26) — inside 5% of FP16 (3.12). GGUF's IQ3_S (3.4375) beats Q3_K_S by measured KL-delta (+3.1% vs +5.2% PPL on Mistral) [T1-code].
4. Every ~0.25–1.0 BPW step in this zone historically buys **0.1–0.8 PPL** (7B: 6.13→5.95→(≈5.5)→5.46; QTIP 2→3-bit −0.58, 3→4-bit −0.11; 70B IQ2: 4.079→3.783) — the Staircase Contract must show ≥0.1–0.2 PPL per 0.25-BPW step here to stay credible vs. these curves.

### 7.2 Zone B — 4.00–5.75 BPW (near-lossless regime)

| BPW anchor | Best-known quality (WT2) | Source |
| --- | --- | --- |
| ~4.0–4.1 | **5.17** QTIP 4.00b [T1]; 5.19 QuIP# 4.00b [T1]; 5.21 AQLM 4.04b [T1]; 5.28 SpQR 3.98b [T2]; 5.49 GPTQ 4.00b [T2] (QuIP# 4.02b @ 5.29 in AQLM's harness [T2]) | convention B |
| ~4.25 | IQ4_XS 4.25 bpw — measured **+0.79% PPL vs FP16** @ Mistral-7B (4.32 eff. bpw), between IQ4_NL (+0.74% @ 4.56) and Q4_K_S (+0.81% @ 4.57): beats Q4_K_S at 0.25 bpw less [T1-code; @Artefact2 KL table, PR #5747] | llama.cpp |
| ~4.5–4.9 | IQ4_NL 4.50 → 4.9894 @ L2-7B (llama.cpp harness, FP16 4.9352, +1.10%) [T1-code]; Q4_K_M ≈4.85–4.9 eff., **+0.1754 PPL @ Llama-3-8B** [T1-code]; AWQ/GPTQ w4g128 ≈4.25–4.3 eff. bpw (4 + 2·16/128 for scales/zeros, computed); AWQ **5.60** / GPTQ-R 5.63 @ 7B (AWQ's own 2048-ctx harness [T1]); GPTQ 5.49 (AQLM/VPTQ harness [T2]) | mixed |
| ~5.0 | AQLM 5.02b → **5.16** (7B) [T1]; GPTQ 3.94b 13B → 4.65 [T1] | convention B |
| ~5.5–5.75 | Q5_K_S +0.1049, **Q5_K_M (+0.0569 PPL @ Llama-3-8B ≈ 0.9% rel.)** [T1-code]; Mistral KL-deltas: Q5_K_M 5.67 eff. +0.05%, Q6_K 6.57 eff. −0.08% [T1-code]; AQLM 4.14b 70B → 3.19 (vs FP16 3.12) [T1] | mixed |

**Dominance bar statements (Zone B):**
1. At 4.0–4.3 BPW the bar is **~5.17–5.29 WT2 (7B)** (QTIP 5.17 / QuIP# 5.19 / AQLM 5.21 / SpQR 5.28) — within ~0.05–0.2 PPL of FP16 (5.12). GPTQ w4g128 (5.49–5.69 across harnesses) is the *scalar floor*; Fusion uniform formats must land ≤5.5 here and MX formats should target ≤5.3.
2. At ~4.85 BPW (Q4_K_M point) the industry bar is **+0.18 PPL ≈ 2.9% relative error on Llama-3-8B**; a Fusion format that matches Q4_K_M quality at ≤4.5 BPW dominates the most-deployed point in the ecosystem.
3. At 5.5–5.75 BPW the bar is **+0.057 PPL ≈ 0.9% relative** (Q5_K_M) — near-lossless; the Staircase Contract at these steps must demonstrate measurable-but-tiny deltas (KL/PPL on ≥2 models) to prove the step is worth 0.25 BPW.
4. Zone B is also where **VQ/trellis gains shrink to ≈0.2–0.3 PPL** (QTIP 5.17 / QuIP# 5.19 / AQLM 5.21 vs GPTQ 5.49 in the same-harness family [T1/T2]) and where scale-precision (fp16 vs 6-bit scales, MX E8M0 shared scales) and group size become the levers.

### 7.3 Group-size cheat sheet (per method)

| Method | Vector/group | Codebook | Scale storage | Adaptive |
| --- | --- | --- | --- | --- |
| AQLM | 8 weights | learned, 2^16 entries, 1–2 books (additive sum) | fp16 embed-scales | beam search + FT |
| QuIP# | 16 weights | fixed E8-lattice (E8P / RVQ variants) | sign vectors <0.01 bpw | BlockLDLQ + FT |
| QTIP | 16×16 trellis sequences (T_x=T_y=16); V weights per step | computed random-Gaussian bitshift-trellis codes (1MAD/3INST lookup-free, ~2 instr/weight; HYB = differentiable 2 KiB LUT) | sign vectors <0.01 bpw (RHT incoherence) | BlockLDLQ + optional QuIP#-style FT (HYB codebook) |
| VPTQ | v = 6–8 weights | learned per-attribute, up to 2^16–2^18 centroids + residual books | per-layer allocation | Hessian-guided, no weight FT |
| GGUF IQ | 8 (lattice) / 4–32 (lookup) | hand-designed E8/D4 subsets or 16-value grid | 6-bit / fp16 per block | imatrix-weighted error |
| GGUF Q_K | 16–256 super-blocks | uniform grid | 4–8 bit scales/mins | tensor mixes (_S/_M/_L) |
| AWQ | 128 | uniform grid (asym) | fp16 scales+zeros | per-channel scale search |
| GPTQ | 128 (or none) | uniform grid | fp16 scales | Hessian rounding + act-order |

---

## 8. Gaps / to-verify

Status after the second pass (2026-11-29): original items 1 (QuIP# Table 2/4), 2 (AWQ Llama-2 rows), 3 (IQ1/IQ3/IQ4 PPL tables), 5 (QTIP) are **verified** — see §2, §5, §4(c)/(d), §6b. Remaining to-verify, each with the reason a primary source is missing:

1. **GPTQ paper's own OPT-family numbers** (OPT-175B 4-bit ≈ 8.28 WT2, commonly cited [T3]) — worth one fetch if Fusion reports OPT-family comparisons.
2. **AWQ on Llama-3/3.x** — no primary numbers can exist (AWQ paper v2 stamped 2023-10-03, predates Llama-3); if Fusion needs the comparison, run AutoAWQ locally on Llama-3-8B and label the harness [T3-until-measured].
3. **Absolute PPL for IQ3_S/IQ3_XS/IQ4_XS** — the PR tables are graph images; only KL-delta percentages are published in text (§4c). Absolute bars need a local `llama-perplexity` run on reference GGUFs (llama.cpp harness; its FP16 bases run lower than paper harnesses — §4b).
4. **llama.cpp FP16 base for Llama-3-8B** — never published; only needed to convert quantize.cpp ΔPPLs to absolute values. Run locally or keep deltas-only [T3].
5. **ik_llama.cpp IQK/IQ*_K trellis types** — not verified in this pass (fork docs/discussions only); one browser pass if Fusion targets GGUF parity.

## 9. Sources (fetched 2026-11-29)

- AQLM: https://arxiv.org/abs/2401.06118 (v3 HTML; Tables 1, 2, 6, 7, 10, 13) · repo https://github.com/Vahe1994/AQLM
- QuIP#: https://arxiv.org/abs/2402.04396 (ar5iv HTML capture; §3–6) · repo https://github.com/Cornell-RelaxML/quip-sharp (README, codebook names E8P12/E8P12RVQ3B/E8P12RVQ4B)
- VPTQ: https://arxiv.org/abs/2409.17066 (v2 HTML; Tables 2–7) · repo https://github.com/microsoft/VPTQ (tech-report early-results table, model-naming/bpw convention)
- llama.cpp: `tools/quantize/quantize.cpp` QUANT_OPTIONS (bpw + Llama-3-8B ΔPPL) · PRs #4773, #4856 (IQ2 PPL table), #4897 (imatrix), #4872 (Q2_K_S 2.5625 bpw), #5676 (IQ3_S 3.4375), #5747 (IQ4_XS 4.25) · ik_llama.cpp discussion #8 (IQK design, Llama-3 information-density analysis)
- AWQ: https://arxiv.org/abs/2306.00978 (v2 HTML; §2, Tables 1–3, App. C)
- GPTQ/OPTQ: https://arxiv.org/abs/2210.17323 (mechanism as described in AQLM/AWQ/VPTQ papers; numbers via their re-measurements)
- OmniQuant (context for AWQ/OmniQuant-class scalar baselines): https://arxiv.org/abs/2308.13137

**Second-pass sources (2026-11-29; primary PDFs + arXiv LaTeX e-print sources; PR bodies via api.github.com):**
- QuIP# 2402.04396**v2** — tables read from `tab/ppl_2048.tex` (paper Table 2) and `tab/ppl_4096.tex` (paper Table 4). NOTE: 2310.06237 is QuIP v1, **not** QuIP#.
- AWQ 2306.00978**v2** (stamp: 3 Oct 2023) — Table 4 read from `figure_text/tab_opt_acc.tex`.
- VPTQ 2409.17066**v2** (stamp verified) — Tables 4/5/6/7 read from `result_table/llama2_2bit_all.tex`, `llama2-34bit.tex`, `llama3-234bit.tex`, `mistral-7b-234bit.tex`.
- QTIP **2406.11235**v4 (NeurIPS 2024) — Tables 5 (hybft), 3 (compnoft), 7 (llama3), 8 (llama31) read from the e-print source; repo https://github.com/Cornell-RelaxML/qtip. arXiv 2409.17166 is ScriptSmith, not QTIP.
- llama.cpp PR bodies + comment threads (raw markdown): #5196, #5453, #5590, #5676 (+ @Artefact2 KL table), #5747 (+ @Artefact2 KL table), #6302; `tools/quantize/quantize.cpp` re-fetched from master and re-verified.
- Extraction scratch (untrusted inputs, verified outputs): `.ztmp/t3-verify/` (fresh PDFs in `pdf2/`, LaTeX in `src2/`, PR bodies in `prb/`).
