# Mixture-of-Recursions (MoR) — Benchmark Target for Fusion's Loop/Grill Routing

- **Date:** 2026-11-29
- **Scope:** five questions on arXiv 2507.10524 (Mixture-of-Recursions, v3): (1) routing
  mechanism, (2) KV-cache strategies, (3) quality-vs-compute versus uniform-depth loops,
  (4) training recipe (end-to-end router training), (5) what Fusion's Loop/Grill routing
  (G/S design, loop-exit policies) must benchmark against it.
- **Evidence status:** PAPER-ONLY (literature pass). Primary source: arXiv abstract page +
  full HTML v3, fetched live 2026-11-29. Every number below was read from that fetch the
  same day; nothing is from memory or secondary summaries. Per `.plan/RESEARCH-INDEX.md`
  conventions this item needs 3 audit passes before promotion.
- **Related Fusion items:** R-02 (Loop Transformers research, G/S OPEN-RESEARCH #4);
  master plan §5c.6 G/S design note (G1–G8, S1–S6); OPEN-DECISIONS #6 (learned gate vs
  post-hoc readout), #18 (loop-exit policy), #20 (work-shrinking routing seam), #22
  (KV policy); Track B loop-aware quantisation (§5d/§5f, LoopQ/LoopQuant);
  `.plan/inference-gauntlet/BASELINE.md` (benchmark honesty rules).

---

## 0. TL;DR

| Question | One-line answer |
|---|---|
| (1) Routing | Two router families: **expert-choice** (each recursion step's router picks top-k% of still-active tokens; hierarchical filtering) and **token-choice** (one top-1 decision at step 1 commits the token to its full depth). Expert-choice wins on quality; it needs a causality fix (aux loss > aux router). |
| (2) KV strategies | **Recursion-wise caching** (only active tokens store KV per depth; KV memory/IO ≈ (N_r+1)/2N_r of vanilla) vs **recursive sharing** (KV cached once at first recursion, reused; memory 1/N_r, IO 1). Sharing degrades expert-choice but helps token-choice. |
| (3) Quality-vs-compute | At equal 16.5e18 training FLOPs, MoR (N_r=2) beats the vanilla baseline (few-shot 43.1 vs 42.3, NLL 2.7511 vs 2.7824) with ~50% fewer parameters; it **consistently beats uniform-depth Recursive transformers** at every scale/budget. At 20B fixed tokens it wins with 25% fewer FLOPs (19% less train time, 25% less peak memory). |
| (4) Training recipe | Routers trained **from scratch, end-to-end, jointly with the LM** — no post-hoc routing stage. Winning config: expert-choice + **auxiliary BCE loss on the main router** + **sigmoid** + **linear** router head; token-choice needs a balancing loss (α=0.1, softmax, linear) + small z-loss (1e-3). |
| (5) Fusion benchmark duty | MoR is the measured reference for **G7 / OPEN-DECISION #20** (routing must shrink attention+KV work, not just depth). Fusion must benchmark Q-exit/gate routing vs MoR's two routers on both equal-FLOP and equal-token axes, with dead-token ratio, exit-distribution assertions, and the KV-policy trade (OD #22) — then close the gap MoR leaves open: **quantisation of a routed loop** (Track B). |

---

## 1. Routing mechanism (paper §2.2.1, §4.2, App A.2/G)

MoR = a Recursive Transformer (one shared parameter block Φ′ applied up to N_r times,
Middle-Cycle sharing: unique first and last layers, shared middle) plus a lightweight
router per recursion step. All tokens pass at least the first recursion.

### 1.1 Expert-choice routing (the paper's winner)

- Each recursion step r is an "expert" with its own routing parameters θ_r. For token t
  with hidden state H_t^r (input to the r-th recursion block), the router computes a
  **scalar** score `g_t^r = G(θ_r^⊤ H_t^r)`, G ∈ {sigmoid, tanh}.
- **Top-k selection via percentile threshold:** the token recurses only if
  `g_t^r > P_β(G^r)` — the β-percentile of all scores at step r. Update:
  `H^{r+1} = g_t^r · f(H^r, Φ′) + H^r` if selected, else `H^{r+1} = H^r` (Eq 2.1; the
  gate value multiplies the block output, residual-style).
- **Hierarchical filtering (the early-exit simulation):** only tokens selected at step r
  may be re-evaluated at step r+1. The active set narrows monotonically with depth —
  this is the "recursion-depth assignment per token": a token's depth = the last step
  that selected it.
- Capacity sequence: with the calibrated budget (§1.3), step j processes
  (N_r−j+1)/N_r of tokens (N_r=3 → steps take 3/3, 2/3, 1/3).
- **Pros/cons (Table 2-left):** static compute budget, perfect load balancing; but top-k
  over the whole sequence **violates causality during training** (information leakage),
  so inference needs a causal stand-in → auxiliary router or auxiliary loss (§1.4).

### 1.2 Token-choice routing

- **One routing decision at the start:** from H_t^1 the router computes scores over all
  N_r experts, `g_t = G(θ_r^⊤ H_t^1)`; the token takes `i = argmax_j g_t^j` (top-1) and
  is committed to applying the recursion block i times — its full compute path is fixed
  upfront (Eq 2.2; at its own step r=i the update re-injects H^1 as a residual).
- No leakage, fully causal; but no static budget → **load imbalance**, which needs a
  balancing loss or a loss-free bias algorithm (§1.4).

### 1.3 Equal-compute calibration between the two

Expert-choice's per-step top-k is sequenced N_r/N_r, …, 1/N_r to match the expected
token distribution of a perfectly balanced token-choice router — the comparison is at
matched compute, not matched architecture.

### 1.4 Router design ablations (360M, N_r=3, recursion-wise caching; Tables 4, 13, 14)

- **Expert-choice — the causality fix.** Two options: (a) *auxiliary router*: a separate
  lightweight net trained with BCE against the main router's top-k targets,
  **gradient-blocked** from the main model, used only at inference; (b) *auxiliary loss*:
  BCE applied to the **main router itself** so it learns to push top-k scores → 1 and the
  rest → 0 during training. **Aux loss wins** (better inference-time behaviour; the aux
  router variant with tanh had a **66.7% dead-token ratio** and one config diverged to
  NaN). Winning config: **aux loss (coeff 0.001) + sigmoid + linear router + no z-loss**:
  dead-token ratio **0.1%**, sampling accuracy **99.2%**, NLL **2.8667**, few-shot
  **40.1%**. MLP and Wide-MLP heads are close (2.8816/2.8716) but not better; z-loss has
  negligible accuracy impact (2.8824 with, 40.0%) though it slightly reduces dead tokens.
- **Token-choice — the balance fix.** Balancing loss `L_Bal = α Σ_i f_i P_i` (f_i =
  fraction routed to expert i, P_i = mean router score for i) vs loss-free router-bias
  (`b_i ← b_i + u·sign(c̄_i − c_i)`). Both reach similar accuracy; explicit balancing
  loss gives much lower **MaxVio** (load violation). Winning config: **balancing loss
  0.1 + softmax + linear + z-loss added back at 1e-3**: MaxVio 0.266, NLL 2.9358,
  few-shot 39.1%. Even so, token-choice "often struggles to balance loads among its
  heterogeneous experts… for nearly half of the training steps" — the experts are
  heterogeneous (depth 1 vs 2 vs 3 of the same block), unlike MoE.
- **Head-to-head (Table 3, N_r=3):** expert-choice 2.7925 NLL / 42.6% avg few-shot vs
  token-choice 2.9163 / 40.0% — routing granularity is pivotal.

### 1.5 The Fusion-relevant pathology: perfect separation kills the deployment knob

With aux loss, router outputs become **near-binary** (selected ≈ 1.0, unselected ≈ 0.0,
Fig 5b) — "perfect separation". The paper's own Limitations (§7.1, *Adaptive capacity
control*) concede the consequence: **top-k capacity cannot be adjusted after training**.
A Fusion exit policy that wants a post-hoc compute/quality knob (Q-exit's `q`; see §5.4)
must keep the score distribution soft — a measured difference, not a stylistic one.

Depth allocation is interpretable: depth tracks the contextual predictability of the
next token (word continuations exit at step 1; openers of "—", "(", "." are easy but
their closes are harder — Table 17).

---

## 2. KV-cache strategies (paper §2.2.2, §4.3, Table 2/15, App H)

The problem: dynamic depth makes deeper-layer KV missing for early-exited tokens; prior
fixes (stale-entry reuse, parallel decoding) add overhead/complexity. MoR compares two
first-class strategies; relative costs vs a vanilla Transformer (Table 2-right,
N_r = recursions, k = selected tokens per layer, N_ctx = context length):

| | Recursion-wise caching | Recursive KV sharing |
|---|---|---|
| Mechanism | Only tokens routed to recursion step r store KV at depth r; attention restricted to those entries | All tokens' KV cached at the first recursion, reused at every later step |
| KV memory | **(N_r+1)/2 N_r** of vanilla | **1/N_r** of vanilla |
| KV cache IO | **(N_r+1)/2 N_r** | **1** (full-length keys every step) |
| Attention FLOPs per layer | **(k/N_ctx)²** | **k/N_ctx** |
| Extra | block-local compute; no distribution mismatch | prefill can run first recursion only (skip shared depths) — compatible **only with Cycle sharing** (YOCO, Sun et al. 2024); promising for >1M-token prompts |

- **Measured trade (§4.3 + Table 15, 10B-token runs):** KV sharing **degrades
  expert-choice MoR** (NLL 2.8667 → 2.8895; a hybrid variant that initialises inactive
  positions with first-recursion KV while updating active ones reached 2.8653 — no real
  gain) but **helps token-choice MoR** (2.9358 → 2.9155): shared context compensates
  weaker routing decisions. Vanilla models can even *improve* under KV sharing
  (2.8471 → 2.7650 with Cycle-2) — regularisation effect.
- **Why the drop is small (App H):** decomposing KV per depth shows consistent magnitude
  patterns and **high cosine similarity** across recursion steps of a shared block
  (keys align better than values) — the states a shared block produces are nearly
  shareable by construction.
- **Fusion anchor:** the naive looped model keeps **T separate KV sets** per position
  (master plan §5d.1); S4 (shared-KV, `2610.33360`, cache sets 15→4, removes 81–89% of
  continuation-loss penalty) is OPEN-DECISION #22. MoR supplies the missing measured
  counterpart for *routed* loops: sharing is not free under precise per-token routing.

---

## 3. Quality-vs-compute vs uniform-depth loops (paper §3, Tables 3/7/8/9, Fig 3/4/5)

Setup: Llama-based (SmolLM configs), FineWeb-Edu deduplicated subset, vocab 49K, ctx 2K;
Middle-Cycle sharing; N_r=3 for Recursive/MoR ⇒ unique params ≈ 1/3 of the vanilla base.
The "Recursive" baseline is a **uniform-depth loop** — every token goes through all N_r
recursions; this is exactly Fusion's fixed-T loop arm.

### 3.1 Equal training FLOPs (16.5e18; 360M-based; Table 3)

| Model | Non-emb params | Tokens | NLL ↓ | Avg few-shot ↑ |
|---|---|---|---|---|
| Vanilla (32L) | 315M | 20B | 2.7824 | 42.3 |
| Recursive M-Cyc N_r=2 | 167M | 20B | 2.8079 | 42.6 |
| Recursive M-Cyc N_r=3 | 118M | 20B | 2.8466 | 41.5 |
| Recursive M-Cyc N_r=4 | 98M | 19B | 2.8781 | 41.0 |
| **MoR Expert-Cache N_r=2** | 167M | 27B | **2.7511** | **43.1** |
| MoR Expert-Cache N_r=3 | 118M | 30B | 2.7925 | 42.6 |
| MoR Expert-Cache N_r=4 | 98M | 30B | 2.8204 | 41.6 |
| MoR Token-Cache N_r=3 | 118M | 30B | 2.9163 | 40.0 |
| MoR Expert-Share N_r=3 | 118M | 31B | 2.7983 | 41.9 |

- MoR N_r=2 **beats the vanilla baseline with ~50% fewer parameters** — routing buys
  enough FLOP efficiency to process more tokens in the same budget.
- Every MoR arm beats the same-depth uniform Recursive arm (e.g. N_r=3: 42.6 vs 41.5;
  N_r=4: 41.6 vs 41.0).

### 3.2 Equal training tokens (20B; Table 3 lower block)

MoR N_r=2 consumes **12.3e18 FLOPs vs vanilla 16.5e18 (25% fewer)** and still wins:
NLL 2.7749 vs 2.7824; avg few-shot 42.9 vs 42.3. Practical translation (paper): **19%
less training time, 25% less peak memory**. The two axes pick different winners, so any
Fusion benchmark must run **both** axes (§5.2).

### 3.3 IsoFLOP / scaling (Table 9, Fig 3; N_r=3, Expert-Cache)

- MoR beats uniform Recursive at **every** scale and budget.
- vs Vanilla: MoR **loses at 135M** (recursive capacity bottleneck; e.g. @16.5e18 NLL
  2.9490 vs 2.8432, few-shot 38.11 vs 42.15), **matches/exceeds from 360M up**,
  especially at low/mid budgets: 360M @16.5e18 — MoR 2.7924/42.68 vs Vanilla
  2.7824/42.49; 730M @16.5e18 — MoR 2.7438/**43.55** vs Vanilla 2.7048/43.43 (MoR wins
  avg accuracy, loses NLL); 1.7B @16.5e18 — MoR 2.8316/**40.97** vs 2.8658/40.54.
- **Honest 1.7B caveat (App C.1, Table 7, 68.5e18):** Vanilla 1.61B reaches **48.9**
  avg few-shot; MoR 0.87B (N_r=2) 48.4; MoR 0.67B (N_r=3) 46.7. The authors flag that
  "the current architecture design of MoR is not suitable for scaling" is not excluded.
- **Compute-optimal scaling (§5.1):** MoR's optimal path under isoFLOPs is flatter —
  it benefits more from **bigger models trained shorter** (less data-hungry) than the
  vanilla/recursive baselines.
- **Test-time scaling (§5.3, Fig 5c):** raising the maximum recursion depth at inference
  improves cumulative log-likelihood — depth is a genuine test-time compute knob.
- **Fixed-parameter depth scaling (Table 8, 118M unique, 10B tokens):** N_r=1→2→3
  improves valid NLL 2.9678 → 2.9205 → 2.9111 and avg few-shot 39.48 → 39.96 → 40.10.
- **Throughput (§3.3, App E):** continuous depth-wise batching + early exit; 360M-based
  MoR-2/3/4 with max batch sizes 42/48/51 (vs 32 for vanilla, from KV-memory headroom):
  **MoR-4 reaches up to 2.06× vanilla throughput** (B=Max), with slight quality loss
  accepted. All MoR variants beat vanilla even though vanilla also gets continuous
  sequence-wise batching. Implementation: FlashAttention 2 for variable-length KV,
  static-sized cache + torch.compile; KV cache/update time **excluded** from timing
  (honesty footnote a Fusion gauntlet must not copy silently).

---

## 4. Training recipe (paper §3, §4.2, App B/D/G)

1. **Data & scale:** FineWeb-Edu deduplicated subset of SmolLM-Corpus (220B tokens);
   four bases (135M/360M/730M/1.7B; Table 6: e.g. 360M = 32L, d_model 960, 15 heads /
   5 KV heads GQA, d_ff 2560; 1.7B = 24L, d_model 2048, 32/32 heads); vocab 49K,
   ctx 2K. Pretrained on 4× H100 or A100.
2. **Parameter sharing:** Middle-Cycle everywhere (`1 + m×N_r + 1` layer layout, e.g.
   360M = 1+10+1×3 → 12 unique / 32 effective layers) — best of four strategies
   (Cycle/Sequence/±Middle; App F). Divisibility fixes: extra layers where needed
   (135M 30→32; MoR-4 34) with training steps reduced to hold the FLOP budget.
3. **LR schedule:** **trapezoid** (warmup ≈5% of the smallest budget's steps, stable
   plateau, cooldown 20% of each budget's steps) for main + isoFLOP runs — enables
   **checkpoint reuse**: train once to 16.5e18 and slice 5e18/2e18 variants from
   mid-training checkpoints. Cosine annealing for the ablation runs.
4. **Router training — end-to-end, from scratch, no post-hoc stage** (the paper's
   central recipe claim, Contribution 2): routers train jointly with the LM loss during
   pretraining. For expert-choice, the **auxiliary BCE loss on the main router** aligns
   training-time top-k with inference-time causal behaviour (replacing the separate
   aux-router net, which is gradient-blocked and inference-only). For token-choice,
   balancing loss (α=0.1) + router z-loss `L_z = (1/B)·Σ (log Σ_j e^{x_j})²` at 1e-3 in
   the final config. There is **no early-exit confidence threshold to calibrate** and no
   second training phase — contrast with post-hoc early-exit methods, whose separate
   phases degrade performance.
5. **FLOPs accounting (App D):** Kaplan approximation, forward-pass-only (backward = 2×
   forward); MoR FLOPs computed from the **actual per-depth sequence lengths** (capacity
   factors; token-choice assumed perfectly balanced); router cost itself is negligible
   (linear head).
6. **Health metrics tracked during training:** dead-token ratio (fraction never selected
   at the final recursion, measured on 500 × 2K samples), sampling accuracy (aux router
   fidelity), MaxVio/entropy (token-choice). Positional-bias failure mode: some configs
   select the **same positions regardless of input** (66.7% dead = always the last
   third dropped).

---

## 5. What Fusion's Loop/Grill routing must benchmark against MoR

### 5.1 MoR is already a named Fusion reference — the duty is pre-committed

Master plan §5c.6 **G7** (`.plan/pasted-content-id-43ed-ye-aur-melodic-puddle.md:1062-1065`):
"Per-token routing where inactive tokens skip deeper recursions **including their
attention and KV work** (Mixture-of-Recursions; T-LoopFormer `2609.15160`). This is a
**design requirement on the `HybridAttnKind` / `build_hybrid_schedule` seam**, not an
optimisation. [OPEN-DECISION #20.]" So question (5) is not exploratory: the seam must
demonstrate MoR-class work-shrinking, measured.

### 5.2 Benchmark matrix (all arms at Middle-Cycle sharing, N_r ∈ {2,3,4})

| Arm | Router | KV policy | What it isolates |
|---|---|---|---|
| A. Uniform loop (= paper's Recursive) | none (fixed T) | per-depth sets | Fusion's current default; the baseline to beat |
| B. MoR Expert + recursion-wise caching | per-step top-k, aux loss | selective per depth | paper winner — the quality target |
| C. MoR Expert + recursive sharing | per-step top-k | first-recursion only | memory-first trade |
| D. MoR Token-choice (+cache) | one-shot top-1 | selective per depth | causal routing without budget |
| E. Fusion G-gate arm | A-MoD score readout (G2, no new router) or learned λ_t (G6) | S4 shared-KV (OD #22) | the Fusion proposal |

Run **both budget axes**: equal-FLOPs (tokens vary — Table 3 upper) and equal-tokens
(FLOPs vary — Table 3 lower). MoR's own results show the axes disagree; an arm that wins
only one axis is not a win.

### 5.3 Metrics protocol (copy MoR's, add Fusion's)

- Validation NLL + 6-benchmark few-shot average (LAMBADA/HellaSwag/PIQA/WinoGrande/
  ARC/MMLU, byte-length-normalised where MoR normalises).
- **Dead-token ratio** (never selected at final recursion; 500 × 2K samples) and
  **sampling accuracy** for any aux-router design; **MaxVio + entropy** for
  token-choice-style routing.
- Throughput under **continuous depth-wise batching** (fixed B=32 and MaxB normalised to
  vanilla), peak training memory, training wall-clock.
- **Router/exit score distributions** (Fig 5b protocol) and the **exit distribution
  itself** — Fusion's G6 already mandates this ("the LM loss will not show the collapse",
  master plan:1060-1061); MoR adds the dead-token-position-bias failure mode (66.7%
  dead = positional collapse) as a second silent-failure to assert against.
- Host honesty per `.plan/inference-gauntlet/BASELINE.md`: throughput re-measured on the
  Zen 3 / Vega 7 host counts only if run there; MoR's 2.06× is an H100-class number with
  KV cache/update time excluded from timing — do not import it as a Fusion claim.

### 5.4 Q-exit vs MoR's router: the deployment-knob experiment (inputs for OD #6/#18)

- Fusion's exit design (G6): `λ_t(x) = σ(Gate(F^(t)(x)))`, inference via the **Q-exit
  rule** — exit when the exit-CDF crosses `q`, a **deployment knob with no retraining**.
- MoR's expert-choice router has **no equivalent knob**: budget is the training-time
  capacity sequence; and its aux-loss training deliberately collapses scores to
  near-binary, which the paper concedes makes post-training capacity adjustment
  impossible (§7.1). Token-choice has no budget knob either (depth = argmax).
- **The benchmark:** sweep `q` on the Fusion arm (and on an Ouro-style learned gate) and
  plot likelihood-vs-compute; on the MoR-style arm, attempt post-hoc capacity rescaling
  and show it fails (or not). Outcome feeds OD #6 (learned gate vs post-hoc readout —
  note `2607.20519` already shows post-hoc confidence readouts match/beat learned gates)
  and OD #18 (loop-exit policy). A router that answers "can I still turn the knob after
  training?" is a property MoR does not provide and Fusion should claim if measured.
- Router cost contract: MoR's router is a **linear head (θ_r ∈ R^d) + sigmoid** — the
  cheapest learned option; Fusion's G2 (zero new parameters, read attention scores) and
  G3 (r-dim routing keys, cost decoupled from width) must be benchmarked as the
  zero-parameter alternative to it, since Fusion has no spare router budget at the
  1.0-BPW side goal (master plan:1034-1038).

### 5.5 KV policy + quantisation: the gap MoR leaves open (OD #22, Track B)

- MoR measures both KV strategies **unquantised**. The structural savings multiply with
  KV bit-width: recursion-wise caching stores (N_r+1)/2N_r volume, recursive sharing
  1/N_r volume; quantising the (single, first-recursion) shared cache at a low-tier
  ladder format compounds the two reductions. Fusion's ladder is the only place this
  product exists — the paper's Limitations explicitly name quantisation as complementary
  future work, and Track B's published numbers (LoopQ W4A4 +68.8% accuracy / −87.7%
  perplexity vs static PTQ; LoopQuant W4A4 −65.3% memory, 1.7× decode) sit on
  Ouro-style gated loops at ~4 BPW, **not** on MoR-style routers, and **not** at 1.5 BPW
  (master plan:2013 — "the gap neither track closes: 1.5 BPW on a looped model").
- Fusion-specific hazards MoR does not face but the benchmark must cover: S5 loop-entry
  identity path (`2609.30820`: non-residual loop-entry adapter fails first on INT4 —
  the router gate path is exactly such a non-residual insertion); S6 put `G` inside the
  quantisation test set from day one at every wire BPW (OD #14); KV sharing × quantised
  KV interaction (shared first-recursion cache quantised once vs per-depth caches
  quantised per tier).
- Staircase Contract hook: run arm B/C/E at successive KV tiers and require measurable
  quality per +0.25 BPW step on a routed loop — nobody has published that curve.

### 5.6 Numbers to beat (360M-class, 16.5e18 FLOPs, FineWeb-Edu)

| Metric | Uniform loop (N_r=3) | MoR Expert-Cache (N_r=3) | MoR Expert-Cache (N_r=2) |
|---|---|---|---|
| Valid NLL | 2.8466 | 2.7925 | **2.7511** |
| Avg few-shot | 41.5 | 42.6 | **43.1** |
| Unique params | 118M | 118M | 167M |
| (equal-token axis) NLL @20B | 2.8466 | 2.8246 | 2.7749 @ 12.3e18 FLOPs |
| Throughput (B=Max, vs vanilla) | — | (MoR-3 class) | up to **2.06×** (MoR-4) |

Vanilla reference: 2.7824 / 42.3 (315M). 1.7B honesty check: Vanilla 48.9 vs MoR-2
48.4 @ 68.5e18 — the architecture's scaling suitability above ~1B is explicitly open.

---

## 6. Open questions / suggested next steps

1. **Router readout under quantisation (deepest-value):** does MoR's aux-loss-trained
   router (near-binary scores) survive INT-quantised activations? Binary scores are
   maximally sensitive to logit perturbation; measure dead-token ratio drift vs tier —
   feeds S6/OD #14 and is unpublished territory.
2. **q-sweep experiment (§5.4)** on a Fusion testbed loop to quantify the
   deployment-knob advantage over MoR-style capacity-locked routing; needs a
   llama.cpp-side or engine-side harness per BASELINE.md rules.
3. **Capacity-factor sensitivity:** MoR fixes the top-k sequence at training time;
   sweep it post-hoc on their released configs to confirm/refute the §7.1 admission
   before relying on it in Fusion's positioning.
4. **MoR + KV quantisation curve:** replicate MoR-360M N_r=3 with the shared cache at
   ladder KV tiers — the concrete Track B deliverable.
5. Paper version drift: v1 (2025-07-14) → v3 (2025-10-25); numbers here are v3. Re-check
   Table 3/9 on any future v4 before citing in dominance-bar docs.

## 7. Sources (accessed 2026-11-29)

- Mixture-of-Recursions: <https://arxiv.org/abs/2507.10524> (abstract, authors: Bae,
  Kim, Bayat, Kim, Ha, Schuster, Fisch, Harutyunyan, Ji, Courville, Yun — KAIST AI /
  Mila / Google Cloud / Google DeepMind / Google Research; v1 2025-07-14, v3 2025-10-25).
  Full text from <https://arxiv.org/html/2507.10524v3>: §1 contributions, §2.1 sharing
  strategies, §2.2.1 routing (Eqs 2.1–2.2), §2.2.2 KV (Table 2), §3 main results
  (Table 3), §3.2 isoFLOP (Fig 3), §3.3 throughput, §4.1–4.3 ablations (Tables 4, 13,
  14, 15), §5 analysis (Fig 5), §6 related work, §7.1 limitations; App A design details,
  App B setup (Table 6), App C (Tables 7–8), App D isoFLOP protocol (Table 9),
  App E throughput setup, App F sharing (Tables 10–12), App H KV decomposition
  (Figs 7–8), App I qualitative routing (Table 17).

## 8. Fusion anchors (disk, re-read 2026-11-29)

- `.plan/pasted-content-id-43ed-ye-aur-melodic-puddle.md:1017` — §5c.6 G/S design note
  (OPEN-RESEARCH #4 deliverable, 2026-11-13); G1–G8/S1–S6 statements.
- `:1034-1038` — G2: no new router module; A-MoD score readout; OPEN-DECISION #6
  (learned gate vs post-hoc readout; readout recommended).
- `:1055-1061` — G6: exit gate `λ_t(x) = σ(Gate(F^(t)(x)))`, Q-exit rule, LR-warmup +
  β ≥ 0.10 + smoothed exit loss (ε = 0.05), monitor the exit distribution.
- `:1062-1065` — G7: work-shrinking per-token routing, **MoR named**, seam =
  `HybridAttnKind` / `build_hybrid_schedule`; OPEN-DECISION #20.
- `:1085-1090` — S4: KV-cache policy, shared-KV (`2610.33360`) recommendation;
  OPEN-DECISION #22.
- `:2337-2349` — OPEN-DECISION on the loop-exit policy (learned gate vs post-hoc
  confidence readout; `2607.20519` evidence) and the exit-gate design spec.
- `:2013` — Track A/B statement: the 1.5-BPW-on-a-looped-model gap; LoopQ/LoopQuant
  numbers; `2609.30820` feedback exposure.
- `:1309` — LoopQ (`2605.16343`) W4A4 results; `:2643` — loop risk triad (exit-gate
  collapse invisible in loss, residual growth, norm drift).
- `transformers/include/quant/types.h:145-151` — `FORMAT_COUNT = 69`, `kFormatValid`
  (implemented ladder; 137 = design target in the current brief).
- `.plan/inference-gauntlet/BASELINE.md` — benchmark honesty rules (verified baseline:
  build-gate 92/92 targets, 77/77 tests; host = Zen 3 5600GT + Vega 7 iGPU, no AVX-512;
  CPU results are CPU results).
