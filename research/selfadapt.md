# Self-Adapting / Test-Time Cluster for Fusion's Grill Transformers

- **Date:** 2026-11-29
- **Scope:** four self-adapting / test-time mechanisms (SEAL, In-Place TTT, ZOA, DMR),
  each scored on mechanism, quality cost/benefit, compute overhead, and relevance to
  Fusion's quant-native delta updates — ternary sparse patches carried in the wire format.
- **Evidence status:** PAPER-ONLY (literature pass, primary sources fetched 2026-11-29).
  All numbers below were read from the cited primary sources on that date; the GitHub SEAL
  repo could not be fetched (marked unverified). Per `.plan/RESEARCH-INDEX.md` conventions
  this item needs 3 audit passes before it can be promoted.
- **Related Fusion items:** R-11 (INT×FP programme, codebook merger: ternary vs binary),
  R-04 / Track A (69-format ladder, `FORMAT_COUNT = 69` at
  `transformers/include/quant/types.h:147`; design target in the current brief: 137 formats),
  D-02 / D-10 (ternary wire contract), Gate-Lift lifecycle, Staircase Contract
  (every +0.25 BPW step must show measurable quality).

---

## 0. TL;DR

| Method | One-line mechanism | Weight-update form | Quality evidence | Runtime compute overhead |
|---|---|---|---|---|
| SEAL (MIT, arXiv 2506.10943) | Model generates its own finetuning data + directives ("self-edits"); RL trains the edit policy | Persistent deltas from SFT/LoRA on self-generated data | SQuAD no-passage 33.5%→47.0% (Qwen2.5-7B) | Very high: 30–45 s per self-edit eval; RL round ≈ hours |
| In-Place TTT (ByteDance Seed, arXiv 2604.06169, ICLR 2026 Oral) | MLP down-projection `W_down` becomes fast weights, updated chunk-wise at inference | Dense FP fast-weight deltas (in-place) | Qwen3-4B-Base strong to 128k ctx (RULER); RULER-16k 6.58→19.99 from-scratch | One chunk-wise grad step per chunk on `W_down` only; needs TTT-aware continual training (~20B+15B tokens) |
| ZOA (arXiv 2508.02180, ACM MM '25) | Forward-only TTA of quantized models via SPSA zeroth-order gradients, 2 forward passes | Continuous side-parameters + reusable domain-knowledge bank (no BP through quantized weights) | W6A6 ViT-B +5.0% over FOA on ImageNet-C; beats FP-model BP-TTA | ≈2× inference FLOPs; memory ≈ quantized inference; +2 MB knowledge bank |
| DMR (arXiv 2602.02711; paper acronym DMR, not "DMPR") | Step-level router picks FP vs quantized model per decision step | **No weight updates** — routing only | WebShop 1.7B GPTQ 30.5%→57.0%, recovers 93% of FP gap; matches BF16 in several cells | Router ≈2–3% of routed LLM params, 8 layers; per-step router forward |

**Relevance ranking for Fusion's ternary-sparse-patch goal:** ZOA > DMR > SEAL > In-Place TTT
(justification in §5). ZOA is the only one that already adapts *quantized* weights with
forward passes only; DMR is the zero-delta alternative that routes across precision tiers —
the closest analogue to routing across Fusion's K-shift ladder.

---

## 1. SEAL — Self-Adapting Language Models (MIT)

- **Identity:** "Self-Adapting Language Models", Zweiger, Pari, Guo, Akyürek, Kim, Agrawal
  (Improbable AI Lab, CSAIL MIT). arXiv 2506.10943 (v1 2025-06-12, v2 2025-09-18).
  <https://arxiv.org/abs/2506.10943> · website <https://jyopari.github.io/posts/seal>.
- **Mechanism.** Two nested loops (paper §3.1):
  1. *Inner loop:* given a context C, the model emits a **self-edit (SE)** — natural-language
     directives that specify finetuning data (e.g., "implications" derived from a passage,
     augmentations) and optimization hyperparameters (lr, epochs, selective loss over token
     types). SFT on the self-edit produces a persistent weight update `θ′ ← SFT(θ, SE)`
     (LoRA in the knowledge-incorporation instantiation).
  2. *Outer loop:* reinforcement learning on the self-edit generation policy. Reward is
     binary: 1 if applying SE improves downstream performance on the held-out probe τ.
     GRPO and PPO were tried and found unstable; the shipped algorithm is
     **ReSTEM^EM** — rejection-sampling + filtered behavior cloning (SFT on reward-positive
     self-edits only).
- **Quality evidence (primary, paper §4):**
  - Knowledge incorporation, Qwen2.5-7B, SQuAD no-passage QA: frozen base 32.7%; finetune on
    raw passage 33.5% (negligible); GPT-4.1-generated synthetic implications 46.3% (+12.8 pp);
    base-model self-generated data 39.7% (+6.2 pp); **SEAL after RL 47.0%** — a 13.5 pp gain
    over passage-only finetuning and better than GPT-4.1-generated data from a much smaller
    model. A Qwen2.5-3B variant shows the same pattern (paper App. B).
  - Few-shot generalization on a **curated ARC-AGI subset** (Llama-3.2-1B-Instruct; 11 train
    + 8 eval tasks, *filtered so they are solvable under optimal TTT configuration* — an
    important caveat on generality): SEAL beats ICL and non-RL self-editing; 15 self-edits
    sampled per training task, only reward-positive ones reinforced.
  - Honest limitation (paper §5): **catastrophic forgetting** — performance on earlier tasks
    declines as successive edits accumulate; and a context-dependent-evaluation caveat.
- **Compute overhead (paper §5 + App. A/B):** the TTT reward loop is "significantly more
  computationally expensive" than ordinary RL loops — each self-edit evaluation (finetune +
  eval) takes **≈30–45 s**. ARC ReSTEM^EM: **≈2–3 h on a single A100/H100/H200**.
  Knowledge incorporation E-step: 750 inner-loop iterations (50 passages × 5 completions ×
  3 runs) ≈ **6 h on 2×2×H100/H200** (as printed in the paper).
- **Fusion relevance.** SEAL is an *offline patch-synthesis* pattern, not a runtime one:
  a SEAL-style RL loop could train the **generator of ternary sparse patches** — the policy
  proposes what to patch (which blocks, which trit flips, which K-shift tier), the inner loop
  materializes the patch in Fusion wire format, and the reward is the Staircase-Contract
  probe delta (measurable quality per +0.25 BPW step). The 30–45 s per evaluation and
  hour-scale RL rounds make this a synthesis-time cost, never inference-time. The
  catastrophic-forgetting result is direct evidence that a patch bank needs Gate-Lift-style
  lifecycle semantics (activate, monitor probe regressions, roll back).

## 2. In-Place TTT — Test-Time Training inside standard Transformer blocks (ByteDance Seed)

- **Identity:** "In-Place Test-Time Training", Feng, Luo, Hua, Zhang, Huang, He, Cai
  (ByteDance Seed + Peking University). ICLR 2026 **Oral**. arXiv 2604.06169 (v1 2026-04-07).
  <https://arxiv.org/abs/2604.06169> · code <https://github.com/ByteDance-Seed/In-Place-TTT>
  (Apache-2.0; training/inference/eval stack on VeOmni + FSDP2).
- **Mechanism (paper §3):**
  1. *In-place fast weights:* the gated MLP's down-projection `W_down` is repurposed as the
     fast-weight state; `W_gate`/`W_up` stay frozen. One gradient-descent step per chunk
     updates `W_down` in place — no new layers, no from-scratch pretraining, warm-startable
     from an off-the-shelf checkpoint.
  2. *LM-aligned objective:* prior TTT reconstructs the current token's representation; this
     work sets the target to `V̂ = Conv1D(X₀)·W_target` carrying **future-token** information
     (Next-Token-Prediction-aligned), loss = negative inner product, with a theoretical
     argument that this stores predictively useful information.
  3. *Chunk-wise update:* because attention stays intact there is no per-token causality
     constraint on the update; ablation shows **chunk sizes 512–1024 are optimal** (1.7B
     model, RULER). Repo training config uses `ttt_chunk: 4096` with `ttt_layers:
     [0,6,12,18,24,30,36]` (every 6th layer) and `ttt_lr: 3` for Qwen3-8B / LLaMA-3.1-8B.
- **Quality evidence:**
  - Drop-in enhancement: Qwen3-4B-Base + identical continual-training curriculum (≈20B tokens
    @32k then ≈15B tokens @128k with YaRN): advantage grows with context length, sustained at
    256k extrapolation (paper Table 1, RULER). Also confirmed on LLaMA-3.1-8B (+2.1 RULER avg
    at 64k) and Qwen3-14B-Base (+2.7 at 64k) (paper Table 2).
  - From-scratch (500M/1.5B/4B): RULER-16k **6.58 → 19.99** (Full Attention) and RULER-8k
    **9.91 → 26.80** (SWA) versus competitive TTT-related baselines (paper §4.2).
  - Ablations: bigger fast-weight state (state size) helps; intermediate chunk sizes 512/1024
    optimal; both the convolution and projection parts of the LM-aligned target are needed.
- **Compute overhead:** inference adds one chunk-wise gradient step + apply on `W_down` per
  chunk per adapted layer (a `d_ff × d_model` matrix); the paper reports a throughput figure
  (Fig. 3a) but the number itself was not extracted in this pass. The real cost center is
  *training-side*: TTT-mode continual pretraining on ~35B tokens to unlock the behavior.
- **Fusion relevance.** This is the **strongest long-context mechanism** of the four and the
  one furthest from Fusion's wire-format goal as published: fast-weight deltas are dense FP
  matrices updated every chunk — the opposite of a persistent ternary sparse patch. The
  Fusion-native translation is concrete, though: a chunk-wise gradient step on `W_down`
  produces an update `ΔW = −η·∇W L` whose entries are small and sign-sparse — exactly the
  distribution that **quantizes well into a ternary sparse patch** (trit = sign(Δ) with a
  shared scale, zeros dropped, packed with Fusion's base-3 trit codec at 1.50 BPW
  wire). That encoding is a design proposal (evidence tier: inference from mechanism, not a
  paper claim). Adopting it also implies a **new training-side contract for Grill models**
  (TTT-aware layers, chunk size, fast-weight lr), analogous to how D-02/D-10 pin the ternary
  wire contract today.

## 3. ZOA — Continual Zeroth-Order Adaptation of Quantized Models

- **Identity:** "Test-Time Model Adaptation for Quantized Neural Networks", Deng et al.
  (Zeshuai Deng, Sun Yat-sen University). ACM MM '25 (Dublin, Oct 27–31 2025),
  DOI 10.1145/3746027.3754730. arXiv 2508.02180 (v1 2025-08-04).
  <https://arxiv.org/abs/2508.02180> · code <https://github.com/DengZeshuai/ZOA>.
- **Mechanism (paper §3–4):**
  1. *Motivation (Proposition 1):* for linear models, the quantization-induced loss under
     OOD input perturbation satisfies `ΔL > 0` and **`ΔL ∝ 1/2^(2n)`** — degradation grows
     exponentially as bit-width n shrinks. Quantized models are therefore much more
     shift-sensitive than FP models (theory + ImageNet-C gap measurements).
  2. *Backprop is unavailable:* quantized forward is non-differentiable (vanishing gradients
     through low-bit weights); BP-based TTA (TENT, CoTTA, …) and its activation memory are
     impractical on edge devices. Prior forward-only work (FOA, NeurIPS 2024) needs **up to
     28 forward passes per sample** and assumes a low-dimensional (prompt) adaptation space.
  3. *ZOA:* one-sided SPSA zeroth-order gradient estimation with q=1 — **two forward passes
     per sample** (one standard inference + loss at current parameters, one loss at perturbed
     parameters θ + cε, ε ~ Rademacher / segmented-uniform). Learnable state: a small
     parameter subset θ̃ (θ̃ ⊆ θ) plus aggregation coefficients α; a second perturbation ν
     on α is estimated in the same two passes.
  4. *Continual domain knowledge:* learned adaptation knowledge is accumulated across
     domains and reused via α-weighted aggregation; a management policy stores at most
     **N=32** domain-knowledge entries to cap memory.
- **Quality evidence:** W6A6 ViT-B: **+5.0% over FOA** (both at 2 forward passes) on
  ImageNet-C; on W8A8 ViT-B it beats BP-based TTA run on *full-precision* models
  (MEMO, TENT, CoTTA); works across three architectures (quantized transformer + CNN:
  ViT-B, ResNet-50) and multiple bit-widths; long-term adaptation accumulates knowledge.
- **Compute overhead (paper Tab. 5 + §5.4):** compute ≈ **2× standard quantized inference**
  per sample; memory ≈ same as quantized inference; W4A4 ViT-B adaptation fits in
  **103 MB**; the domain-knowledge bank adds only **≈2 MB** versus the source model.
- **Fusion relevance.** The highest of the four:
  1. ZOA proves **forward-only adaptation of already-quantized weights works** — no BP
     through Fusion's quantized wire format is ever needed. A Fusion variant would keep the
     two-pass SPSA loop and emit the accumulated update as a **ternary sparse patch in wire
     format** (patched blocks addressed like Fusion block codecs; trits for sign(Δ), shared
     scale, zero-drop sparsity). Evidence tier: ZOA's mechanism is measured; the ternary-patch
     encoding is our inference on top of it.
  2. Its domain-knowledge bank (N=32 entries, α-weighted reuse, ~2 MB) is a direct precedent
     for a **patch bank under Gate-Lift**: per-domain patches stored, activated by routing
     coefficients, evicted by the management policy.
  3. Proposition 1 (`ΔL ∝ 1/2^(2n)`) is quotable support for the Staircase Contract's
     premise: quality risk grows steeper as BPW steps down, so each step down the ladder
     needs its own measurable adaptation/quality evidence.

## 4. DMR — Dynamic Mixed-Precision Routing (arXiv 2602.02711)

- **Identity / naming note:** the task brief calls this "DMPR"; the paper's own acronym is
  **DMR** ("Dynamic Mixed-Precision Routing for Efficient Multi-step LLM Interaction"),
  Li, Deng, Hu, Chen, Wang, Yang (Pittsburgh / UNC Chapel Hill / UCF / Arizona).
  arXiv 2602.02711 (v1 2026-02-02, v2 2026-05-14). <https://arxiv.org/abs/2602.02711>.
- **Mechanism (paper §3–4):** for long-horizon agentic episodes, a lightweight Transformer
  router (masked encoder, last-valid-step pooling; default **8 layers**, ≈**2–3%** of the
  routed LLMs' parameters) selects the precision for each decision step — bf16 vs
  quantized (W4A16 AWQ/GPTQ; additionally GPTQ W3A16 g128 for Qwen3-4B ALFWorld). Two-stage
  training:
  1. *KL-ST:* supervised warm start. Step-wise KL divergence between low-precision and
     high-precision action distributions, measured on high-precision ("golden") rollouts,
     is thresholded into binary labels. The KL distribution is bimodal — on WebShop 1.7B
     AWQ, **78% of steps have KL < 1e-2, 17% have KL > 6** — so the threshold must sit in
     the sparse plateau (thresholds inside the dense high-KL mode lose 9–12 pp success).
  2. *GRPO refinement:* trajectory reward `R = 1[succeeds] − λ·C(τ)` with a measured
     latency cost (per-token latencies on a single A6000, 16-shard concurrency). Deployment
     budgets are set post-hoc by a **quantile-calibrated threshold** for high-precision
     budget ρ ∈ {0.20, 0.40, 0.70} — no retraining needed to move along the Pareto front.
- **Quality evidence (paper §5, Table 1):**
  - DMR consistently beats the always-quantized baseline and matches or surpasses BF16 in
    several groups (e.g., ALFWorld 4B AWQ at K=0.4/0.7; WebShop 4B GPTQ at K=0.7).
  - Headline cell: WebShop Qwen3-1.7B GPTQ — always-quantized **30.5%** success at 37.19 s
    episode time; BF16 **19.89 s**; DMR K=0.70 **57.0%** at 20.87 s — recovering **93% of
    the FP–quantized success-rate gap** while staying near-FP runtime.
  - GRPO is best or tied-best operating point in **6/8** settings; router depth ablation:
    full-task success varies < 2.22 pp across L ∈ {2,4,8,12,16}, L=8 optimal (54.90% mean).
  - Evaluation: Qwen3-1.7B / 4B; WebShop 256 tasks, ≤30 steps, 512 tokens/step; ALFWorld
    OOD test split, ≤50 steps, 100 tokens/step; 3 seeds.
- **Compute overhead:** no weight updates at all; runtime cost = per-step router forward +
  mostly-quantized generation. Cost drivers of the *training* stage: KL supervision requires
  paired FP + quantized rollouts on golden trajectories.
- **Fusion relevance.** The **zero-delta anchor** of the cluster, and the most natural
  first product on Fusion's ladder:
  1. DMR routes between two precisions; Fusion's K-shift ladder already defines the tiers
     (`_0` / `K_L` / `K_M` / `K_H` at +0/.25/.5/.75 per integer base, D-02/D-10 wire
     contracts). A DMR-style router over Fusion tiers gives step- or segment-level mixed
     precision **with no patch traffic and no wire changes** — the ladder's quality-vs-BPW
     trade becomes a per-decision runtime choice.
  2. KL-ST's bimodal sensitivity measurement is a reusable methodology: the same step-wise
     KL-vs-tier measurement doubles as **Staircase-Contract evidence** (which +0.25 BPW tier
     actually preserves behavior on which workload), feeding both the router and the
     dominance-bar benchmarks.
  3. The quantile-calibrated budget knob (ρ) maps directly onto a Fusion "quality budget"
     deployment switch without retraining.

## 5. Cross-cluster synthesis → Fusion's quant-native delta design

The four methods sit on a spectrum of how much they move weights:

```
DMR            ZOA                    In-Place TTT            SEAL
no updates  →  continuous side-params → dense FP fast-weight  →  persistent SFT from
(routing)      + knowledge bank        deltas, in-place          self-generated data
0 B delta      ~MB bank, no BP         dense ΔW_down             full LoRA/SFT deltas
```

Reading for Fusion's ternary sparse patches:

1. **ZOA is the template for a quant-native delta loop.** Two forward passes, no BP through
   quantized weights, memory ≈ inference — this is the only published mechanism that adapts
   the deployed quantized artifact itself. Fusion delta design: SPSA-estimated sign/where
   information → ternary sparse patch (`Q_1_K_H`-style trit packing at 1.50 BPW wire,
   ⌈1.5·n/8⌉ byte tail contract already pinned by `tests/test_ternary_tail.cpp`, D-10) →
   patches stored in a Gate-Lift patch bank with α-style activation coefficients and an
   N-capped eviction policy (ZOA: N=32, ≈2 MB).
2. **SEAL supplies the offline outer loop.** RL-trained synthesis of *what to patch* with
   reward = probe improvement (Staircase Contract) is exactly SEAL's shape, transplanted
   from "generate finetuning data" to "generate ternary patches". Costs (30–45 s/eval,
   hours/round, forgetting over sequential edits) confine it to synthesis time and justify
   Gate-Lift rollback semantics.
3. **In-Place TTT shows what to avoid and what to borrow.** Avoid: dense FP delta streams as
   a runtime artifact. Borrow: (a) the NTP-aligned fast-weight objective (a generic
   reconstruction target would waste a patch's bits on non-predictive information —
   directly analogous to their Fig. 3c ablation), (b) chunk-wise rather than per-token
   updates (512–1024 chunks optimal), (c) the layer-selection pattern (every 6th layer).
   Encoding its `ΔW_down` as ternary sparse patches is a Fusion proposal, not a paper claim.
4. **DMR is the shippable zero-delta product.** Tier routing over the K-shift ladder needs
   no new wire formats and no patch machinery, reuses the ladder's exact byte budgets, and
   its KL-ST methodology doubles as ladder-quality evidence. Its measured result —
   quantized-model failures concentrate in a small, identifiable fraction of steps
   (78%/17% bimodal KL split) — is the empirical basis for routing only a minority of
   steps to higher precision (ρ = 0.2–0.7 budgets).
5. **ZOA's Proposition 1 is ladder evidence.** `ΔL ∝ 1/2^(2n)` under OOD shift gives the
   Staircase Contract a theoretical slope: lower-BPW tiers degrade disproportionately under
   shift, so per-tier adaptation (patches) or per-step routing (DMR) is not optional at the
   bottom of the ladder — it is where the quality curve steepens fastest.

## 6. Open questions / suggested next steps

1. **Deepest-value follow-up:** read ZOA's domain-knowledge representation in detail
   (Appendix D / code at github.com/DengZeshuai/ZOA) — the shape of one "domain knowledge
   entry" (what parameter space it spans, how 2 MB / 32 domains decomposes) decides how
   directly it maps onto Fusion patch entries. Not resolved in this pass.
2. **SEAL repo verification:** the GitHub fetch failed twice
   (github.com/continueevolution/SEAL); verify training configs and the CPT-regime numbers
   against the repo before citing them.
3. **In-Place TTT throughput numbers:** paper Fig. 3(a) reports throughput for SWA; extract
   the number if the update-overhead question becomes load-bearing for a Grill TTT contract.
4. **Test the ternary-patch-of-ΔW assumption on Fusion's own bench:** take an Inferno
   training delta on a quantized block, trit-quantize it, and measure probe deltas per
   Staircase Contract — this converts the §5.3 proposal from inference to measurement.
5. **DMR × Fusion ladder experiment:** replicate the KL-bimodality measurement across
   `_0`/`K_L`/`K_M`/`K_H` tiers to see whether the 78%/17% split survives across
   neighboring tiers 0.25 BPW apart (it was measured across bf16-vs-W4, a 12+ bit gap).

## 7. Sources (all accessed 2026-11-29)

- SEAL: <https://arxiv.org/abs/2506.10943> (abstract + submission history);
  full text numbers from <https://arxiv.org/html/2506.10943v2> (§1 results, §3 methods,
  §4.1 ARC setup, §5 limitations + App. A.4/B.5 compute). Code/website links in paper.
- In-Place TTT: <https://arxiv.org/abs/2604.06169> (abstract); full text from
  <https://arxiv.org/html/2604.06169v1> (§3 mechanism, §4 Tables 1–3, §4.3 ablations);
  repo README <https://github.com/ByteDance-Seed/In-Place-TTT> (configs `ttt_layers`,
  `ttt_lr: 3`, `ttt_chunk: 4096`; ICLR 2026 Oral; Apache-2.0; Qwen3-8B / LLaMA-3.1-8B).
- ZOA: <https://arxiv.org/abs/2508.02180> (abstract); full text from
  <https://arxiv.org/html/2508.02180v1> (Prop. 1, §2 FOA 28-pass comparison, §4 mechanism,
  Tab. 5 complexity, §5.4 memory); venue ACM MM '25 DOI 10.1145/3746027.3754730;
  code <https://github.com/DengZeshuai/ZOA>.
- DMR: <https://arxiv.org/abs/2602.02711> (abstract + submission history); full text from
  <https://arxiv.org/html/2602.02711v2> (§4 router/KL-ST/GRPO, §5.2 Table 1 results,
  §5.4–5.5 ablations).

## 8. Fusion anchors (disk, re-read 2026-11-29)

- `transformers/include/quant/types.h:145-151` — `FORMAT_COUNT = 69`, `FORMAT_ID_SLOTS = 105`,
  `kFormatValid` validity table (implemented ladder; 137 is the design target in the brief).
- `.plan/docs/operation-clean/DECISIONS.md:24-31` — D-02: `Q_1` binary exact 1.00;
  `Q_1_K_H` pure ternary exact 1.50.
- `.plan/docs/operation-clean/DECISIONS.md:117-129` — D-10 ternary tail policy:
  `⌈1.5·n/8⌉` bytes for every `n = 1..512`, pinned by `tests/test_ternary_tail.cpp`.
- `.plan/docs/operation-clean/LADDER.md:33,136-154,222` — K-shift tiers; `Q_1_K_H` ternary
  wire contract; `Q_1_5`/`Q_G_1_5` replaced by `Q_1_K_H`.
- `.plan/docs/operation-clean/L2-CLOSEOUT.md:143,180-237` — base-3 trit packing implementation,
  binary fallback below n=12, `test_ternary_tail` gate output.
- `.plan/RESEARCH-INDEX.md:132` — R-11 open question: codebook merger, ternary {0,−1,+1} vs
  binary {0,1} ("a sovereign stack?") — this note's ternary-patch direction lands inside
  that programme.
