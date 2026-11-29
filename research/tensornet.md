# Tensor-Network LLM Compression — research input for design note A5

**Date:** 2026-11-29 · **Scope:** six primary sources (fetched 2026-11-29, browser pass 1 of 3) ·
**Evidence status:** PAPER-ONLY. Every number below is quoted from the paper's own abstract or
full text; anything we infer for Fusion is marked **[inference]**. Local anchors:
`.plan/docs/operation-clean/LADDER.md:32-33` (Q_1 = binary, slot-sign, exact 1.00; K_H = pure
ternary −1/0/+1), `:104-106` (Q_1_K_M / Q_1_K_H tier ids), `:156-157` (gate: measured ordering
Q_1 < Q_1_K_M < Q_1_K_H). Note: the 69-format LADDER contract places Q_1_K_M at 1.25 BPW and
pure ternary at Q_1_K_H (1.50); the 137-format K-shift scheme places tiers at +0/.25/.5/.75 per
base (Q_1_K_M = 1.5). This note uses the semantics both documents agree on: Q_1_0 = binary
payload at 1.0 BPW, Q_1_K_M = the ternary-leaning K-shift hybrid above it.

---

## 1. Executive summary

Tensor-network (TN) compression is **structural** (fewer parameters via factorized cores), so it
is orthogonal to Fusion's bit-depth ladder and composes with Q_1_0/Q_1_K_M multiplicatively —
but only in the order *tensorize dense FP weights first, then quantize the cores*. All six
papers replace the dense matmul with a TN contraction at inference; every paper that measured
real throughput (Minima, Saten's limitation section) shows naive contraction loses to dense
matmul and custom kernels are mandatory. **Best fit for the binary/ternary hybrid: a
sparse-augmented TT/MPO layer — TN cores quantized to Q_1_0 with per-core FP16 scales, plus a
Saten-style sparse residual (itself a Q_1_K_M/ternary candidate) — deployed behind an
Activation-Aware (AWT-style) calibration preconditioner.** CompactifAI supplies the at-scale
precedent for stacking quantization on tensorized weights; KARIPAP (iPEPS) is the weakest fit
(2D contraction cost, unverified headline numbers). No paper quantizes TN cores below 4-bit —
1-bit/ternary cores are uncharted; that is Fusion's actual research contribution and its main
risk **[inference]**.

---

## 2. Per-paper findings

### 2.1 Minima — A Practical Tensor-Network Compression Pipeline for Production-Scale LLMs
- **Source:** Kozyrev & Maiboroda, Minima AI, Inc., arXiv:2602.01613, submitted 2026-02-02
  ([abstract](https://arxiv.org/abs/2602.01613), [full text](https://arxiv.org/html/2602.01613v1)).
- **TN type:** mixed **Tucker / Tensor-Train / Tensor-Ring**, chosen per weight *patch* by a
  learned CNN sensitivity predictor (full text §3.3: Tucker for moderately rectangular matrices
  grouping heads×features, TT for long skinny/fat, TR for cyclic symmetry). Block-term
  decomposition appears only as related work (Ma et al., BTD attention) — the pipeline itself
  does not use it. Five stages: Analyze → Compress → Heal → Optimize kernels → Spec-decode.
- **Compression ratio:** parameters −35–40% (≈36%); peak VRAM 64 GiB → 40 GiB (−37%) at 8k
  context on Qwen3-32B (abstract + full text §3.3, §5.1). Design target explicitly a balanced
  ~2×, not extreme compression.
- **Quality retention:** perplexity +≤3% relative; benchmark accuracy within ±1 pp of baseline
  (abstract, full text intro bullet list). Healing fine-tune: a few thousand steps, TN ranks
  frozen, cores updated, optional distillation (§3.4).
- **Inference behavior:** yes — contraction replaces the dense matmul ("TN-structured
  matmuls"), executed by **custom Triton/CUDA kernels** that fuse core contractions and factor
  multiplications; naive TN layers are slower than dense even with fewer FLOPs (§3.5). With
  kernels: 40 → 50 TPS single-request (1.25×), 75 TPS with speculative decoding (1.9×); under
  50-way concurrency 34 → 44 → 53 TPS (abstract, §5.2). Sensitivity CNN produces a full
  compression plan for a 32B model in ~20 minutes (§3.2) — the same shape as Fusion's
  allocator deciding per-tensor formats.
- **Quantization link:** "our compressed TN factors can be quantized independently" (§2.3) and
  §6 suggests applying 4-bit quantization to TN cores. No sub-4-bit core experiment.

### 2.2 CompactifAI — quantum-inspired MPO compression (ESANN 2025, Multiverse Computing)
- **Sources:** Tomut et al., ESANN 2025 proceedings
  ([ES2025-8 PDF](https://www.esann.org/sites/default/files/proceedings/2025/ES2025-8.pdf));
  extended preprint arXiv:2401.14109 ([abs](https://arxiv.org/abs/2401.14109), v1 full text read).
- **TN type:** **Matrix Product Operator (MPO)** with bond dimension χ≈100, tensorizing the
  Self-Attention and MLP weight matrices of LLaMA-2 7B (fp16); truncation via sequential SVDs
  retaining the largest χ singular values; **layer sensitivity profiling** decides which layers
  are tensorized (conservative on early blocks and block-output layers, per Minima §3.2's
  description of their procedure).
- **Compression ratio:** 7B → 2B parameters, 3.7 GB = **30% of the fp16 size** (15% of fp32,
  i.e. ≈−85% vs fp32), plus the fp16 quantization itself (v1 body). The widely cited headline
  "93% memory / 70% parameter reduction with quantization" comes from the current arXiv
  abstract and is echoed by Minima §2.2 — note it is **not reproducible from v1's own
  arithmetic** (24 GB → 3.7 GB ≈ −85%); likely different accounting. Cite both, prefer the body
  numbers.
- **Quality retention:** recovers >90% of original accuracy after brief distributed retraining
  ("healing") on XSum/GigaWord Rouge (abstract + conclusions); abstract-level sources report
  2–3% accuracy loss. Layer-local truncation is explicitly sub-optimal (their "simple update"
  analogy) — healing is mandatory.
- **Inference behavior:** yes — MPO chain contraction replaces the SA/MLP matmul. Measured
  speedups: training ~2× faster (reduced GPU-CPU transfer in distributed retraining);
  inference speedup is modest — Minima §2.2 cites "1.25× inference speed-ups in some settings".
  Follow-up production study: Fovet et al., arXiv:2507.08836 (Llama 3.1 8B energy/latency).

### 2.3 Saten — Sparse Augmented Tensor Networks (EMNLP 2025 Findings, Amazon + UCSB)
- **Sources:** Solgi, Zhen, …, Zhang, Findings of EMNLP 2025
  ([ACL anthology](https://aclanthology.org/2025.findings-emnlp.1287/),
  [PDF](https://aclanthology.org/2025.findings-emnlp.1287.pdf));
  arXiv:2505.14871 ([abs](https://arxiv.org/abs/2505.14871), v2 HTML full text read). Code:
  [github.com/rmsolgi/saten](https://github.com/rmsolgi/saten).
- **TN type:** **Tensor-Train + sparse error matrix**: W ≈ W_TT + E, with error-based TT-SVD
  (automatic per-layer ranks) and a tensor-shape optimization step; two sparsity variants —
  Saten(u) unstructured (95% sparsity on linear layers) and Saten(2:4) GPU structured
  sparsity; embedding error uses row sparsity over frequent tokens. Fine-tunes directly in the
  compressed format via autograd (no dense reconstruction).
- **Compression ratio:** BERT-Base GLUE — highest compression among SVD / TT / SVD-ARS
  baselines "by nearly a factor of two" at preserved quality; linear layers: 95% sparsity +
  40% low-rank parameters → **1.9× MAC reduction** (Saten(u)), 1.7× (Saten(2:4), performance
  comparable to base). LLaMA-3.2-1B: embedding = 170M low-rank params with 92% sparsity;
  Saten(2:4) −40% model size; **Saten(u) >3× model size and >4× MAC reduction** (§4).
- **Quality retention:** matches or beats base on several GLUE/SuperGLUE tasks; Saten(2:4)
  outperforms the base model on CB and WSC; state-of-the-art vs SVD and SVD-ARS (§4.1-4.2).
  The sparse residual is exactly what rescues post-training compression of *high-rank*
  pretrained weights — the stated motivation of the paper.
- **Inference behavior:** formally yes — y = Eᵀx + TT-contraction f(X, G₁…G_{d+k}); MAC count
  C_Saten = C_TT + (ρN+1)M < dense when ranks and ρ are small (§3.2). **But their own
  limitations section states mainstream platforms are not optimized for TT+sparse ops and the
  actual inference speedup "requires both software- and hardware-level optimization"** — no
  wall-clock speedup is demonstrated. This is the most honest counterweight to TN enthusiasm.

### 2.4 KARIPAP — iPEPS + TRG contraction (arXiv:2510.21844)
- **Source:** arXiv:2510.21844, submitted 2025-10-22 ([abs](https://arxiv.org/abs/2510.21844)).
  **Abstract-level evidence only** (no full-text read, no code link on the arXiv page).
- **TN type:** **iPEPS** (infinite Projected Entangled Pair States, a 2D tensor network) with
  **Tensor Renormalization Group (TRG)** contraction; quantum-inspired; pitched as capturing
  multi-directional correlations that 1D chains (MPO/TT) miss.
- **Compression ratio (claimed):** LLaMA-2 7B: up to 93% memory and 70% parameter reduction,
  50% faster training, 25% faster inference, 2–3% accuracy loss (abstract).
- **Quality retention (claimed):** 2–3% accuracy loss; layer-wise "entanglement profiling"
  finds deeper layers more redundant.
- **Inference behavior:** TRG contraction of the iPEPS replaces the dense matmul, claimed
  polynomial-time and 25% faster inference. **Confidence: LOW.** The headline numbers mirror
  CompactifAI's reported LLaMA-2 7B results (93% memory / 70% params / 2-3% accuracy), and
  2D-TN contraction cost per layer is in practice far above a matmul — the 25% inference claim
  is unverified at abstract level. Do not design against this paper without a full-text pass.

### 2.5 MPO / PicoGPT — Matrix Product Operator decomposition case study (arXiv:2603.28534)
- **Source:** Javanmard, Pandit, Mardani, arXiv:2603.28534, submitted 2026-03-30
  ([abs](https://arxiv.org/abs/2603.28534)). Abstract-level evidence (abstract carries all key
  numbers).
- **TN type:** **MPO chains** as an `MPOLinear` module replacing every `nn.Linear` in PicoGPT
  (~1M-param GPT-2-style char-level model); cores initialized by **TT-SVD from pretrained
  dense weights** or randomly, then trained with standard autograd (no custom backward);
  balanced factorizations for the five distinct weight shapes; three-site factorizations beat
  two-site at equal χ.
- **Compression ratio:** up to **13× per transformer block at χ=4**; at χ=16 the whole model
  uses 191,872 params vs 1,020,224 (5.3×); χ is the single compression dial.
- **Quality retention:** at χ=16, 97.7% of baseline token accuracy (51.6% vs 52.8% on Tiny
  Shakespeare); χ=8 is the best accuracy-per-parameter point (2.7× the dense baseline on that
  metric).
- **Inference behavior:** yes — MPO chain contraction replaces the matmul inside MPOLinear.
  **Scale caveat: this is a 1M-parameter toy model**; ratios and accuracy retention do not
  transfer automatically to 7B+.

### 2.6 AWT — Activation-Aware Weight Tensorization (arXiv:2610.10085)
- **Source:** Beatini, Maronese, Rodolà, arXiv:2610.10085, submitted 2026-10-07
  ([abs](https://arxiv.org/abs/2610.10085)). Abstract-level evidence.
- **TN type:** not a new network — a **training-free calibration-time preconditioner** for
  existing TT / Tree Tensor Network pipelines: precondition each weight matrix with a diagonal
  activation-derived scale *before* an unchanged TT/TTN solver, deploy with only an input-side
  elementwise rescaling (negligible runtime cost).
- **Compression ratio:** operates at **2–6× compression** settings on Llama 3.1 8B, Ministral
  8B, Qwen2.5 7B (it improves tensorization; it does not add compression of its own).
- **Quality retention:** closes **12–35% of the WikiText perplexity gap** to dense under
  single-operator replacement, **27–60%** under multi-operator Llama suffix replacement;
  gains transfer to HellaSwag and ARC-Challenge. The paper's own analysis: diagonal
  preconditioning is a robustness–modularity tradeoff — a dense full-covariance oracle wins
  its own weighted objective in 80/81 cases, yet diagonal AWT gives better held-out functional
  fidelity in 53/81.
- **Inference behavior:** contraction (TT/TTN operator) replaces the matmul; AWT adds only the
  input-side elementwise rescale. **Training-free** — no healing run needed, unlike
  CompactifAI/Minima/Saten fine-tunes.

---

## 3. Cross-paper comparison

| Paper | TN type | Scale | Compression | Quality | Contraction replaces matmul? | Real speedup shown? |
|---|---|---|---|---|---|---|
| Minima (2602.01613) | Tucker/TT/TR mixed, CNN-guided | Qwen3-32B | −35–40% params, −37% VRAM | PPL +≤3%, ±1 pp | yes, custom Triton/CUDA | yes, 1.25× (1.9× w/ spec-decode) |
| CompactifAI (2401.14109 / ESANN 2025) | MPO, χ≈100 | LLaMA-2 7B | →30% of fp16 size (~3.3×); +fp16 ⇒ ~15% of fp32 | >90% accuracy after healing | yes | training 2×; inference ~1.25× (via Minima) |
| Saten (2505.14871) | TT + sparse error (u / 2:4) | BERT-Base, LLaMA-3.2-1B | 1.7–1.9× MACs; >3× size (u) | matches/beats base on many tasks | yes, formally | **no wall-clock speedup shown** (their own limitation) |
| KARIPAP (2510.21844) | iPEPS + TRG (2D) | LLaMA-2 7B (claimed) | −93% memory, −70% params (claimed) | 2–3% loss (claimed) | claimed | claimed 25%, **unverified, LOW confidence** |
| MPO/PicoGPT (2603.28534) | MPO chains, TT-SVD init | PicoGPT ~1M params | up to 13×/block at χ=4; 5.3× at χ=16 | 97.7% of baseline accuracy (χ=16) | yes | not measured |
| AWT (2610.10085) | preconditioner for TT/TTN | 7–8B models | 2–6× settings (improves fidelity, no added ratio) | closes 12–35% (single-op) / 27–60% (multi-op) of PPL gap | yes (underlying TT/TTN) | rescale only; training-free |

Convergent facts across sources: (1) contraction replaces matmul in every proposal; (2) where
wall-clock was honestly measured, custom kernels were required and naive TN loses (Minima §3.5,
Saten limitations); (3) compression dial = bond dimension χ / TT ranks, controllable per layer;
(4) healing/retraining recovers most quality (CompactifAI, Minima, Saten fine-tune; AWT avoids
it by construction).

---

## 4. Fit analysis — which approach fits Fusion's Q_1_0/Q_1_K_M binary/ternary hybrid

**Verdict: sparse-augmented TT/MPO cores + AWT-style activation-aware preconditioning.**
**[inference, built strictly on the evidence above]**

1. **TN is orthogonal to BPW; the ladder gains a new axis, not a replacement.** TN cuts
   parameter *count* (structural), Q_1_0/Q_1_K_M cut *bits per weight*. Composed, they
   multiply: e.g. a 4× structural reduction with Q_1_K_M cores ≈ 16× memory vs fp16 dense.
   This matches Minima §2.3/§6 ("compressed TN factors can be quantized independently",
   4-bit cores suggested) and is proven at fp16 by CompactifAI. No paper quantizes TN cores
   below 4-bit — **1-bit/ternary cores are uncharted territory**; Fusion's Staircase Contract
   (measurable quality at every +0.25 BPW step) is the right instrument to de-risk it.

2. **Order of operations is forced by the evidence: tensorize dense FP weights first, then
   quantize cores.** CompactifAI and Minima both tensorize fp16/bf16 weights; none tensorizes
   already-quantized weights. Quantize-then-tensorize would destroy the exact sign/slot payload
   contract of Q_1_0 (a TT approximation of a sign matrix is no longer a sign matrix) **[inference]**.

3. **The sparse residual is the bridge to binary/ternary cores.** Saten's central result —
   pretrained LLM weights are high-rank, and a sparse error term is what makes post-training
   tensorization survivable — maps directly onto Fusion's existing pattern of keeping FP16
   scales beside 1-bit payloads (LADDER.md:56). Proposed composition **[inference]**:
   TT/MPO cores stored at Q_1_0 (binary, per-core FP16 scale) + sparse residual E stored at
   Q_1_K_M (ternary-leaning) or as sparse FP16 outliers, mirroring Saten's W ≈ W_TT + E.
   Saten's evidence supports E at 92–95% sparsity; whether ternary E survives is an open
   measurement (Saten kept E in higher precision).

4. **AWT is the cheapest adoptable piece.** Training-free, solver-agnostic, measured on 7–8B
   models: apply the diagonal activation-aware preconditioner inside Fusion's tensorization
   pass and inherit the 12–35%/27–60% gap-closure for free. It also matches the
   activation-aware lineage Fusion's calibration tooling already uses.

5. **Sensitivity-driven allocation is the natural allocator extension.** CompactifAI's layer
   sensitivity profiling and Minima's CNN patch-wise planner are the structural analogue of
   Fusion's Hybrid Edge-Seeking allocator: assign TN type + χ/rank per patch instead of a
   format per tensor. Minima's ~20-minute full-model plan for 32B shows this scales.

6. **MPO vs TT:** MPO has the strongest at-scale + quantization-stacking evidence
   (CompactifAI) and a single continuous dial (χ) that maps cleanly onto ladder rungs; TT
   brings error-based automatic rank selection and the sparse-error framework (Saten) plus
   AWT's measured gains (AWT uses TT/TTN). Recommend supporting **both chains** — MPO and TT
   are the same 1D-chain family with different boundary conditions, so one contraction kernel
   covers both. Avoid: iPEPS/TRG (KARIPAP) for now — 2D contraction cost and unverifiable
   claims; training-in-the-loop tensorization (PicoGPT) — toy-scale evidence only.

7. **Inference budget is a hard prerequisite.** Fusion's C++20/SIMD engine must implement
   contraction kernels before any TN format can pass the dominance bar vs industrial
   baselines: Minima needed fused Triton/CUDA kernels just to match dense throughput at only
   2× compression, and Saten showed no speedup at all without them. TT/MPO contraction
   decomposes into a sequence of small GEMMs — a plausible fit for SIMD, but unproven here
   **[inference]**.

---

## 5. Open questions / next steps

1. **Core-quantization experiment (highest value):** TT-SVD/MPO on FP16 master weights at
   2×/4×/8× per layer with AWT preconditioning, then quantize cores to Q_1_0 and Q_1_K_M with
   per-core scales; measure the Staircase gate per +0.25 BPW step. No paper has done this.
2. **Ternary residual:** can the sparse error E live at Q_1_K_M (ternary) instead of FP16?
   Sweep sparsity ρ at fixed TT ranks on the 4 fuzz distributions + real weights
   (LADDER.md:156 protocol).
3. **KARIPAP full-text pass** before any 2D-TN consideration — verify the 93%/70%/25% claims
   and look for code; currently LOW confidence.
4. **Contraction cost model** for Fusion's SIMD backend (MAC count formulas: Saten Eq. 8-9 are
   the starting point) — decide whether TN formats enter the ladder only with a kernel win.
5. **Governance:** TN formats would be new ladder entries (format count changes beyond 137);
   needs a DECISIONS ruling and its own gate measurements before implementation.

## 6. Sources

- Minima: <https://arxiv.org/abs/2602.01613> · <https://arxiv.org/html/2602.01613v1> (fetched 2026-11-29)
- CompactifAI: <https://www.esann.org/sites/default/files/proceedings/2025/ES2025-8.pdf> · <https://arxiv.org/abs/2401.14109> (v1 full text fetched 2026-11-29)
- Saten: <https://aclanthology.org/2025.findings-emnlp.1287/> · <https://arxiv.org/abs/2505.14871> (v2 HTML fetched 2026-11-29)
- KARIPAP: <https://arxiv.org/abs/2510.21844> (abstract fetched 2026-11-29)
- MPO/PicoGPT: <https://arxiv.org/abs/2603.28534> (abstract fetched 2026-11-29)
- AWT: <https://arxiv.org/abs/2610.10085> (abstract fetched 2026-11-29)
- Local: `.plan/docs/operation-clean/LADDER.md:32-33,104-106,156-157`; `.plan/RESEARCH-INDEX.md` (R-04, R-11/R-13 context)
