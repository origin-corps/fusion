# LittleBit Research Notes — Samsung Sub-1-Bit Quantization (Fusion sub-1-bit roadmap input)

Compiled: 2026-11-29. All web sources fetched and read on this date. All numbers below are
quoted from the cited source; cross-verified numbers are marked. Evidence tiers:
**[P]** = primary paper (arXiv HTML, current version), **[B]** = official Samsung Research blog,
**[R]** = official GitHub repo, **[L]** = local Fusion repo code (verified in this workspace).

---

## Sources (all accessed 2026-11-29)

| # | Source | What it is |
|---|--------|------------|
| S1 | [arXiv 2506.13771](https://arxiv.org/abs/2506.13771) (v5, 2026-02-05) | LittleBit paper, NeurIPS 2025. v1 2025-05-30. Authors: Banseok Lee, Dongkyu Kim et al. (Samsung) |
| S2 | [arXiv 2506.13771 full text v5](https://arxiv.org/html/2506.13771v5) | HTML full text incl. Appendices A–F |
| S3 | [Samsung blog: LittleBit](https://research.samsung.com/blog/LittleBit-Ultra-Low-Bit-Quantization-via-Latent-Factorization) | Official method/results walkthrough (NeurIPS 2025 version) |
| S4 | [Samsung blog: LittleBit-2](https://research.samsung.com/blog/LittleBit-2-Maximizing-the-Spectral-Energy-Gain-in-Sub-1-Bit-LLMs-via-Latent-Geometry-Alignment) | Official walkthrough of LittleBit-2 (ICML 2026) |
| S5 | [ICML 2026 poster 65850](https://icml.cc/virtual/2026/poster/65850) | LittleBit-2 venue listing (title/abstract only) |
| S6 | [github.com/SamsungLabs/LittleBit](https://github.com/SamsungLabs/LittleBit) | Official code: LittleBit (NeurIPS 2025) + LittleBit-2 (ICML 2026) |
| S7 | [arXiv 2602.06694](https://arxiv.org/abs/2602.06694) (v3, 2026-06-14) | NanoQuant paper, ICML 2026. v1 2026-02-06. Authors: Hyochan Chong*, Dongkyu Kim*, Changdong Kim, Minseop Choi |
| S8 | [github.com/SamsungLabs/NanoQuant](https://github.com/SamsungLabs/NanoQuant) | Official NanoQuant code (Apache 2.0) |
| S9 | Local: `transformers/include/quant/qat.h`, `transformers/include/quant/ste_quantizer.h`, `transformers/README.md` | Fusion Inferno training-engine current state |

Note: the LittleBit-2 paper's own arXiv ID was not captured (S4 says "Link to the paper" without
resolving it in the fetched text); S5 confirms the ICML 2026 venue. See §10 open items.

---

## 1. Method components (LittleBit, NeurIPS 2025) — task item (1)

### 1.1 Low-rank binary latent factorization [P]

- Weight `W ∈ R^{dout×din}` is approximated `W ≈ U Vᵀ` with `U ∈ R^{dout×r}`, `V ∈ R^{din×r}`,
  `r ≪ min(din, dout)`; the factors are then binarized: `U_sign = sign(U)`, `V_sign = sign(V) ∈ {−1,+1}`
  (S2 §3.1, Eqs. 1–2).
- Rationale: LLM weights are strongly low-rank; SVD-based compression beats pruning at extreme
  ratios (Appendix E: Wanda vs SVD-LLMv2 on Llama-7B; at 25% parameter retention SVD wins;
  FP16 PPL 5.68). Vanilla SVD suffices for init — QAT recovers the rest (S2 App E).
- Bit budget is decoupled from matrix dimensions: BPW is controlled by rank `r` alone (§1.5 below).

### 1.2 Multi-scale compensation: row / column / latent [P]

- Effective weight (primary path): `Ŵ_pri = diag(h) · U_sign · diag(ℓ) · V_signᵀ · diag(g)` (Eq. 4), with
  three learnable FP16 scale vectors (Eq. 3):
  - row scale `h ∈ R^{dout}`,
  - column scale `g ∈ R^{din}` (standard, cf. OneBit/ARB-LLM),
  - **latent scale `ℓ ∈ R^r`** — the novelty: learns the relative importance of each of the `r`
    latent dimensions (columns of the binary factors).
- Forward pass is restructured (Prop. 1, Eq. 5): `Y = ((((X ⊙ g) V_sign) ⊙ ℓ) U_signᵀ) ⊙ h`
  — one large FP16 GEMM becomes two smaller binary matmuls + element-wise scaling.

### 1.3 Dual-SVID initialization [P]

Dual Sign-Value-Independent Decomposition (S2 §3.2, Eqs. 6–8):
1. Truncated SVD of `W` → `U′, V′`.
2. Binary factors initialized from signs: `U_sign,0 = sign(U′)`, `V_sign,0 = sign(V′)`.
3. Magnitudes decomposed by separate rank-1 SVDs: `|U′| ≈ h₀ (ℓ_u,0)ᵀ`, `|V′| ≈ g₀ (ℓ_v,0)ᵀ`;
   row scale `h₀ = s_U,0`, column scale `g₀ = s_V,0`, latent scale `ℓ₀ = ℓ_u,0 ⊙ ℓ_v,0` (element-wise product).
- The latent FP factors `U, V` themselves start at `U′, V′`; scales start at `h₀, g₀, ℓ₀`.
- Purpose: a starting `Ŵ_pri,0` that already approximates `W`, so QAT is stable.

### 1.4 Residual compensation [P]

- Second parallel LittleBit-structured path
  `Ŵ_res = diag(h_res) · U_res,sign · diag(ℓ_res) · V_res,signᵀ · diag(g_res)` (Eq. 9),
  initialized by Dual-SVID applied to the primary path's initial error `W − Ŵ_pri,0`;
  final effective weight `Ŵ = Ŵ_pri + Ŵ_res` (Eq. 10). Both paths jointly optimized in QAT (S2 §3.3).
- **No total budget increase**: the fixed bit budget of one higher-rank approximation is
  reallocated into two lower-rank paths (S2 §3.3).
- Ablation nuance (S2 App B.1, OPT-1.3B): at 0.1 BPW residual *hurts* on this small model
  (with residual PPL 60.011 vs without 48.512), but at 0.3–1.0 BPW and on larger models residual
  consistently wins; hence adopted as standard.

### 1.5 BPW accounting (Appendix D) [P]

For a layer with primary + residual paths:
`total bits = 2r(dout + din) + 32(dout + din) + 32r`;
`b = total bits / (dout·din)`; solving for rank:
`r = (b·dout·din − 32(dout+din)) / (2(dout+din) + 32)` (Eqs. 16–17).
Worked examples from the paper: 4096×4096 @ 0.55 → r = 546 (b ≈ 0.5498);
4096×11008 @ 0.1 → r = 133 (b ≈ 0.0999).
Caveat: quantization covers Transformer blocks only; embeddings and `lm_head` stay FP16 —
this is why memory compression factor > nominal BPW ratio (S2 Table 3 caption).

---

## 2. Quality numbers — task item (2)

### 2.1 WikiText-2 PPL, Llama2-7B (headline ask) [P, cross-verified with B]

| BPW | LittleBit | STBLLM (prior SOTA) | 1-bit baselines |
|-----|-----------|---------------------|-----------------|
| 1.0 | 9.08 | — | OneBit 8.36; BinaryMoS 7.74; BiLLM competitive |
| 0.55 | **10.47** | 30.67 | — |
| 0.3 | **12.00** | 1.8×10³ (collapse) | — |
| 0.1 | **15.92** | — | LittleBit@0.1 beats STBLLM@0.7 (19.17) |

Sources: 10.47/30.67 and 12.00/15.92/9.08/8.36/7.74 in S2 §4.2 prose; identical values in S3 §4.1.
The 19.17 (STBLLM @ 0.7) figure is from S3 §4.1 [B] only.

- **Quantization cliff** (S2 §4.2): degradation is minimal down to ≈0.55 BPW, cliff between
  0.3 and 0.1 BPW; paper positions **0.3–0.55 BPW as the sweet spot**.
- Other models (S2 §4.2): Llama2-13B @ 0.8 BPW → 8.52 (STBLLM 11.90); Llama3-8B @ 0.55 → 18.47
  (STBLLM 241.95 with 4:8 sparsity). Extra corpora (App C, Table 8): C4/PTB trends confirm WikiText-2;
  LittleBit robust at 0.1 BPW on all three.

### 2.2 Reasoning accuracy — zero-shot mean [P]

Benchmark set (S2 §4.1): WinoGrande, OpenBookQA, HellaSwag, BoolQ, ARC-Easy, ARC-Challenge, PIQA.

| Model | BPW | LittleBit | STBLLM |
|-------|-----|-----------|--------|
| Llama2-7B | 0.55 | **47.26%** | 44.29% |
| Llama2-7B | 0.3 | **45.20%** (≥ STBLLM @0.55) | — |
| Phi-4 14B | 0.55 | ~52.3% | 54.2% |
| Phi-4 14B | 0.3 | **48.7%** | 40.3% |
| Phi-4 14B | 0.1 | **43.6%** | — |

(S2 §4.2 and §4.3.) Qualitative note (S2 App F): at 0.1 BPW generated text keeps superficial
coherence but factual recall degrades sharply (hallucinations in Mona Lisa/Turing samples).

### 2.3 LittleBit-2 (ICML 2026) numbers [B]

Evaluated on Llama-2 7B/13B, Llama-3 8B (+ Gemma-3 27B, Qwen3 4B/8B), WikiText-2 PPL + mean
zero-shot over five tasks (HellaSwag, ARC-E, ARC-C, PIQA, WinoGrande):

- Llama-3 8B @ 1.0 bpp: **11.53 PPL** (LittleBit 16.30, OneBit 13.09); zero-shot **57.33%** vs OneBit 52.23%.
- Llama-2 7B @ 1.0 bpp: **8.27 PPL** — matches OneBit 8.36, closing the 1-bit gap (was 9.08).
- Llama-3 8B @ 0.55 bpp: **14.01** (LittleBit 18.47, STBLLM 241.96).
- Llama-3 8B @ 0.1 bpp: **23.74** (LittleBit 26.11; Tiny-Rank FP16 baseline collapses at 59.44).
  Model body ≈ 0.1 GB for an 8B model (~1% of original).
- Gemma-3 27B @ 0.1 bpp: 16.38 PPL, 47.06% avg (Tiny-Rank FP16 > 35 PPL).
- Qwen3 8B @ 1.0 bpp: 11.73 vs LittleBit 13.60.
- Fixes LittleBit's scaling anomaly: Llama-2 13B/7B zero-shot now 60.53%/55.79% (was 51.49%/52.81%,
  i.e. 13B used to underperform 7B).
- Ablation, Llama-3 8B @ 1.0 bpp: base 16.30 → +random rotation 12.63 → +Joint-ITQ **11.53**.
- Training dynamics: sign-flipping ratio (binary params flipping per step) reduced **~3.8×** early
  in QAT; fastest convergence, lowest final loss.

---

## 3. Memory & speed — task item (3)

### 3.1 Memory footprint [P+B]

| Model | FP16 | LittleBit footprint | Factor |
|-------|------|--------------------|--------|
| Llama2-7B | 13.49 GB | 0.79 GB @ 0.3 BPW | >17× |
| Llama2-7B | 13.49 GB | 0.63 GB @ 0.1 BPW | >21× |
| Llama2-13B | 26.06 GB | **0.84 GB @ 0.1 BPW** | **31.02×** (the "31×" claim) |
| Llama2-70B | 138.04 GB | 1.98 GB @ 0.1 BPW | 69.72× |

(31× headline: S1 abstract + S3 §5.1; per-model numbers S3 Table 3 + S2 §4.4/§5 prose.)

### 3.2 KV cache ("free" bonus) [P+B]

Because K/V projections are factorized, the cache stores the latent state (dim `r`) instead of
`d_model` → reduction ≈ `d_model/r`. Llama2-7B measured (S2 Fig. 5 table): 0.8 BPW → r=1624, ≈2.5×;
0.55 → r=1112, ≈3.7×; 0.3 → r=600, ≈6.8×; **0.1 BPW → ≈21.3×** (S3 §5.2).

### 3.3 Kernel & end-to-end speed [P+B]

- Custom 1-bit GEMV CUDA kernel, Llama2-70B MLP layer: speedup inversely correlates with bit-width,
  peaking at **11.6× over an optimized FP16 baseline at 0.1 BPW** (S2 §5; S3 says NVIDIA A100,
  vs cuBLAS FP16). Paper caveat: practical latency gap vs theoretical FLOPs gain — the factorized
  path is memory-bound and the kernel is not yet at cuBLAS optimization level (S2 §5).
- End-to-end decoding, Llama2-7B @ 0.1 BPW: **203.20 tok/s vs 82.56 tok/s FP16 = 2.46×** (S3 §5.3, Table 5).
- LittleBit-2 inherits all of this unchanged — the rotation is folded into the factors at init,
  **zero inference overhead** (S4 §5.2). Joint-ITQ is offline: converges in ≤50 iters,
  ~3 s per layer on top of ~4 s SVD (S4 §3.4).

### 3.4 NanoQuant speed/memory claims [R+P]

Up to **3× faster decoding** (optimized binary GEMV/GEMM CUDA kernels; matmul-free GEMV without
Tensor Cores; beats GemLite Triton binary kernels and VQ kernels on H100 with 128 input tokens)
and **10× smaller footprint** vs FP16. Llama2-70B compressed **25.8× in 13 h on a single H100**,
runs on a consumer 8 GB GPU (S7 abstract, S8 README).

---

## 4. QAT requirement — what Fusion's Inferno engine would need — task item (4)

### 4.1 LittleBit's exact QAT recipe [P]

(S2 §4.1 "Training Details".)
- **KD-based QAT**: teacher = original FP16 model; loss `L_QAT = L_out + λ·L_inter` with
  `L_out` = output KL divergence, `L_inter` = intermediate-layer hidden-state MSE, **λ = 10** (Eq. 11).
- Data: WikiText-2 + selected C4 partitions (following BinaryMoS protocol); **seq len 2048**;
  **5 epochs**; Adam (β₁=0.9, β₂=0.999); cosine LR decay with **2% warm-up**.
- Gradient through `sign(·)`: **SmoothSign** — forward `sign(x)`, backward `d/dx tanh(100·x)`
  (k=100); beats plain STE, adopted for all QAT (App B.2; notable advantage at 0.1 BPW).
- GQA/MQA models (Llama3, Phi-4, QwQ): K/V projection latent rank multiplied **4×** vs the
  standard formula to avoid an information bottleneck (r≈20 otherwise at 0.1 BPW); cost <10%
  relative BPW on transformer layers (App B.3).
- Init: Dual-SVID (needs truncated SVD + two rank-1 SVDs per layer); LittleBit-2 adds Joint-ITQ
  (~50 alternating iterations, seconds per layer).

### 4.2 Current Inferno state in this repo [L — verified 2026-11-29]

- `transformers/include/quant/qat.h`: fake-quant STE node (`FakeQuantize`, clamp/round);
  `QATConfig` with `bits` (1..8 typical), symmetric/asymmetric, **per-tensor only**
  (`per_channel` flag exists but comment says per-tensor is what is implemented), LSQ trainable
  scale, MinMax/MovingAverage/KL observers.
- `transformers/include/quant/ste_quantizer.h`: `STEQuantizer` — per-format fake-quant with
  codebook training, mixed-format per-block forward, `quantize_Q1` binary-with-scale.
- `transformers/README.md` (lines 287–288, 170): "STE quantizer … the trainable codebook path";
  "QAT (`qat.h`) quantization-aware training"; Inferno = kernel + training engine
  (`inferno/`: bench, format info, scheduler, training sim).
- Ladder currently bottoms out at `Q_1` = binary slot-sign, **exact 1.00 BPW** (README §Q_1 family);
  there is no sub-1-bit rung.

### 4.3 Gap list to reach LittleBit-class sub-1-bit (inference from 4.1+4.2 — marked as inference)

1. **Structural factorized format family**: `diag(h)·U_sign·diag(ℓ)·V_signᵀ·diag(g)` (+ residual path)
   as a new representation — BPW is continuous 0.1–1.0 via rank `r` (Eq. 17), not a per-weight code.
   Needs an FP32/FP16 SVD primitive (truncated + rank-1) in the engine.
2. **Dual-SVID init module** (signs from SVD factors; rank-1 magnitude decomposition for h₀/g₀/ℓ₀);
   optionally Joint-ITQ alignment (LittleBit-2) on top.
3. **SmoothSign gradient node** — backward `tanh(100x)` derivative, replacing identity-STE for the
   sign path (current STE is identity).
4. **Scale training beyond per-tensor**: true per-row + per-column FP16 scales plus the latent
   scale `ℓ ∈ R^r` — today only per-tensor LSQ exists.
5. **KD QAT loop**: KL-output + 10·MSE-intermediate vs an FP16 teacher; current QAT is
   format-level (LSQ/codebook), not model-level distillation. Data mix, seq 2048, 5 epochs,
   Adam, cosine+2% warmup as the reference configuration.
6. **Residual path support** (second factorized structure, joint optimization; budget split).
7. **GQA K/V rank ×4 rule** for models with GQA/MQA.
8. **Kernel**: binary GEMV path (two small binary matmuls + element-wise scaling) and a KV-cache
   mode storing latent dim r — neither exists in the current kernel set.
9. Cheaper alternative: NanoQuant shows the **PTQ route** (calibration-only: 128 samples, ADMM
   400 outer iters, 8+8 block epochs) reaching binary/sub-1-bit without full QAT — relevant if
   building the full KD-QAT stack is out of near-term scope. Llama2-70B in 13 h on one H100.

---

## 5. LittleBit-2: spectral energy gain contribution — task item (5)

All from S4 (official Samsung blog; paper ID not yet captured — see §10).

- **Diagnosis — Latent Geometry Misalignment**: SVD latent factors are "spiky"/coherent — the
  worst-case geometry for `sign(·)` binarization. Measured on Llama-2 7B layer-15 q_proj:
  kurtosis ≈ 16.8, max local distortion λ_max ≈ 0.88 (theoretical failure at λ ≈ 1.0). On Llama-3 8B,
  **0 of 225 linear layers** satisfy λ_max < 0.4 under plain SVD init — systematic, not an artifact.
- **Distortion law**: `λ(u) = 1 − (1/r)·(‖u‖₁/‖u‖₂)²` — minimizing binarization noise ⇔ maximizing
  vector denseness (L1/L2 ratio). Sparse axis-aligned vectors → λ→1 (failure); dense vectors → λ→0.
- **Spectral Break-Even Condition**: model spectra as power law `σ_k ∝ k^(−γ)`; low-rank binary
  (Strategy B, ~16× rank at 1 bit) beats tiny-rank FP16 (Strategy A) exactly when tail energy
  recovered by rank expansion outweighs 1-bit quantization cost — i.e. heavy tails (small γ).
  Llama-2 7B: γ ∈ [0.19, 0.47], median 0.27; break-even γ* ≈ 0.36; **73% of layers below γ*** —
  the architecture choice is empirically justified for LLMs.
- **The contribution**: the only free variable left is Λ (binarization distortion). LittleBit-2
  minimizes it by rotating latents (factorization is rotationally invariant:
  `W ≈ ÛV̂ᵀ = (ÛR)(V̂R)ᵀ`):
  1. Random orthogonal rotation → isotropy; mean distortion → Gaussian limit 1−2/π ≈ 0.36;
     layer max λ 0.88 → 0.43. Extends synthetic break-even γ* 0.36 → 0.41.
  2. **Joint-ITQ** — solves the joint orthogonal Procrustes problem
     `min_{R,B} ‖B − ZR‖²_F  s.t. RᵀR = I, B ∈ {±1}` over the concatenated manifold `Z = [Û; V̂]`
     by alternating minimization (project to binary vertices; SVD update `BᵀZ`); provably
     `λ_ITQ ≤ λ_rot < λ_SVD` with monotone L1 increase; produces a bimodal distribution sitting on
     the ±1 vertices (mean distortion 0.30 < Gaussian limit 0.36). Extends break-even
     **γ* 0.36 → 0.41 → 0.51** — covering 90% of Llama-2 7B layers (γ ∈ [0.19, 0.47]).
- **Cost**: none at inference — the rotation is absorbed into the factors before binarization;
  offline seconds per layer. Unlike QuIP#/QuaRot/SpinQuant, no online Hadamard transforms.
- Bottom line: LittleBit-2 adds **no new architecture** — it is an initialization-geometry
  preconditioner that converts the provable spectral advantage of low-rank binary into realized
  PPL gains (16.30 → 11.53 on Llama-3 8B @ 1.0 bpp) and stabilizes QAT (3.8× less sign flipping).

---

## 6. NanoQuant (ICML 2026) — the PTQ branch of the same line [P+R]

- arXiv 2602.06694 (S7), code SamsungLabs/NanoQuant (S8, Apache 2.0).
- **First PTQ method for binary and sub-1-bit** levels: low-rank binary factorization formulated
  as PTQ; novel **non-factored/factored decomposition** of weight matrices + **learnable
  mixture-of-rank binary bases**; **ADMM** solver initializes latent binary matrices and scales
  (400 outer iters), then block- and model-level reconstruction tuning (8+8 epochs); per-layer
  quantization-error compensation. Calibration: 128 samples. No retraining of the base model.
- Results: new Pareto frontier in low-memory PTQ (Qwen3 family 0.6B–14B shown as Pareto plot);
  Llama2-70B 25.8× in 13 h on one H100; 8 GB consumer GPU operation; ~3× decode speedup,
  ~10× memory vs FP16.
- Model coverage (S8): OPT, Llama-1/2/3, Qwen-2.5/3, Gemma-2/3, Rnj-1; custom CUDA GEMM (prefill)
  and GEMV (decode) kernels.
- Relation to LittleBit: same lab, same factorization direction, but **drops the QAT requirement** —
  the strongest signal that Fusion could get a sub-1-bit ladder rung without first building
  full KD-QAT infrastructure.

---

## 7. Mapping to the Fusion ladder / Staircase Contract (inference — marked)

- Published sub-1-bit Pareto data exists at exactly **0.55 / 0.3 / 0.1 BPW** (LittleBit &
  LittleBit-2). These are the natural anchor points for sub-1-bit ladder tiers below `Q_1` (1.00);
  the paper's own cliff analysis says quality per bit is best in **0.3–0.55 BPW** and degrades
  sharply 0.3 → 0.1 — a Staircase Contract step between 0.3 and 0.1 will show a *large* quality
  drop, so intermediate rungs (e.g. 0.2) may not have published support points.
- LittleBit BPW is **rank-controlled and continuous**, so it is not a per-weight format like the
  K-shift INT tiers; it fits the ladder as a separate structural axis (or as sub-1-bit tiers
  parameterized by r) with its own BPW accounting (§1.5).
- Dominance bar for any Fusion sub-1-bit rung should be LittleBit / LittleBit-2 PPL at
  0.55/0.3/0.1, not INT4-era baselines.
- Free quality lever from LittleBit-2: rotation/ITQ alignment at init — zero runtime cost;
  adoptable independently of everything else.
- Note: memory compression factors (31×/69×) exceed the nominal BPW ratio because embeddings and
  lm_head stay FP16 — mirror this accounting convention when quoting Fusion sub-1-bit budgets.

---

## 8. Evidence-tier summary

- Paper-prose numbers (S2): 10.47, 30.67, 12.00, 1.8e3, 15.92, 9.08, 8.36, 7.74, 18.47, 241.95,
  8.52, 11.90, 47.26%, 45.20%, 44.29%, 52.3/54.2/48.7/40.3/43.6% (Phi-4), 0.79/0.63 GB, <2 GB/70×,
  11.6×, KV table r values, BPW formulas, QAT recipe, SmoothSign, GQA ×4, residual ablation.
- Blog-only numbers (S3/S4): 0.84 GB & 31.02× (13B), 1.98 GB & 69.72× (70B), 19.17 (STBLLM@0.7),
  21.3× KV @0.1, 203.20/82.56 tok/s & 2.46×, A100 hardware, all LittleBit-2 results (§2.3, §5).
  Where both exist, paper and blog agree (10.47, 12.00, 15.92, 9.08 vs 8.36, 18.47, 47.26%, 45.20%).
- Repo claims (S8): NanoQuant features/hyperparameters/kernels/model list; S7 abstract for
  25.8×/13 h/8 GB.
- Local code (S9): Inferno current capability (§4.2) — read directly, not inferred.

## 9. Confidence

- High confidence: LittleBit method structure and headline numbers (paper v5 HTML + blog agree;
  NeurIPS 2025 venue). LittleBit-2/NanoQuant claims are official-blog/repo/abstract level — the
  LittleBit-2 full paper was not independently opened (only blog + ICML listing), so LittleBit-2
  numbers are high-confidence-in-source but single-source.
- Inference (clearly marked): §4.3 gap list and §7 ladder mapping — derived, not sourced.

## 10. Open items / next steps

1. Retrieve the LittleBit-2 paper (arXiv ID TBD) for exact Table 1/2/3 values and the Joint-ITQ
   convergence proof; S4 references it without an ID in the fetched text. Search:
   `site:arxiv.org LittleBit-2 spectral energy gain latent geometry alignment`.
2. Pull exact Table 1/2 rows from S2's rendered tables (values above came from prose; the HTML
   table cells were images/split in the fetched text).
3. Inspect `SamsungLabs/LittleBit` and `SamsungLabs/NanoQuant` code (licenses confirmed Apache 2.0
   for NanoQuant only) to extract the exact BPW-to-rank implementation and kernel benchmarks.
4. If Fusion pursues this: prototype PTQ-style ADMM path first (NanoQuant recipe) before the
   full KD-QAT stack; the ITQ rotation initializer is the cheapest high-value piece.
