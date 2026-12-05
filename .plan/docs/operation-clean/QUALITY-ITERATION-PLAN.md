# Quality Iteration Plan — universal quality floor + monotonic ladder (D-61)

**Created:** 2026-12-05 (AutoClaw session). **Status:** PLANNED wave — spec + acceptance
criteria locked; no implementation until operator opens the wave (like D-60, but with fixed,
measurable acceptance criteria). **Operator spec, restated without dropping anything:**

1. Quality Iteration covers **every** format in the ladder (target **153** after D-59).
2. Every format delivers quality **~94%+ to ~99.99%+**.
3. Even the **worst** format (the 1 BPW family) must sit at **~94% minimum**.
4. **Every single format change** must produce a quality difference — kuch points ka farq.
5. **Every single BPW / +0.25 increment** must measurably improve quality — strictly monotonic
   ladder, no flat spots, no regressions anywhere.

---

## 1. Metric (working definition — operator overrideable at wave start)

The repo already measures per-format quality as **NMSE caps** (`kCaps` in `test_fuzz_codec`;
caps like `Q_1_K_M → 3.00`, `Q_4_K_M → 0.60`, `Q_16 → 1e-5`). Mapping:

```
quality% = 100 − NMSE%        (cap 3.00 → 97.0%, cap 6.00 → 94.0%, cap 1e-5 → 99.999%+)
```

- **Floor 94% ⇒ NMSE cap ≤ 6.00 for every format** — including 1 BPW points.
- **Ceiling 99.99%+ ⇒ caps in the 1e-3..1e-5 range** at high BPW (already reached by Q_16/Q_24).
- End-to-end confirmation at **staircheck** level: real-PPL (WikiText-2) monotonicity across the
  ladder (now unblocked via operator's Kaggle/Colab GPU+TPU setup).
- Operator may redefine the metric (e.g. PPL-retention %) at wave start; the floor/monotonic
  requirements stay.

## 2. Current honest baseline (from live caps, sessions + tests)

- Most live formats already sit **above the 94% floor** (worst visible cap 3.00 → 97%).
- The floor therefore mainly stresses: **1-BPW points** (`Q_1`, `Q_1_K_L/M/H`, `Q_MX_1_*`,
  `Q_G_MX_1_*`) and the **new D-59 base-1/2 MX points**.
- `test_tier_order` already pins per-family ordering (`MSE(K_H) ≤ MSE(K_M) ≤ MSE(K_L) ≤ MSE(L)`);
  D-61 **extends this to a whole-ladder strict ordering**.

## 3. Toolbox to hit the 94% floor — HARD at every format including 1.00 BPW

**Operator ruling (2026-12-05, firm):** the ~94% floor holds at EVERY format — including exactly
1.00 BPW. The earlier "floor at 1.25 instead" fallback is **REJECTED**. No renegotiated floor,
no silently weakened caps (R-HARD-008).

**Physics fact stated openly (no fake):** for STRAIGHT post-training reconstruction, the
rate-distortion bound applies: Gaussian-like sources need ≈ 2.03 bits/weight for 94% quality
(NMSE 6%); 1-bit scalar coding tops out near ~75% quality. **No algorithm — Hadamard, imatrix,
trellis — can beat this bound**; they only approach it. So sub-2-BPW floors are NOT delivered by
codec magic.

**Delivery mechanism that genuinely works — Native Low-Bit Pre-training (Sunforge, D-62) — NOT
fake-quant QAT.** The model pre-trains natively at ~1.75/~2.00 BPW from initialization: no
fake-quantization simulation, no FP master-weight copy, no FP pre-train-then-compress pipeline
(the standard flow is REVERSED — operator: "jo sab karte hai uska ulta"). BitNet (JMLR 2025) is
precedent for from-scratch low-bit training but NOT proof of this stricter no-master-weight
methodology (its documented implementation uses FP trainable weights + STE) — honest distinction
per the operator's artifact. Gradients/optimizer may use higher precision; the parameter
representation stays native low-bit; checkpoints preserve it (`.qckpt`, D-63).

**Dual-track measurement (honest, both reported):**
- **Track PT (post-training reconstruction):** per-format NMSE caps reported honestly; sub-2-BPW
  PT caps carry the physics bound — stated, never hidden.
- **Track QAT (model-level floor):** 94%+ floor measured at model level (staircheck
  PPL/task-retention) with the format trained-in — this is where the D-61 floor is judged for
  sub-2-BPW formats.

Other mechanisms (apply at every BPW level):

1. **fusion-imatrix** saliency allocation — important weights get precision first (the user's
   stated mechanism: imatrix decides quality per format and mix composition).
2. **Hadamard rotations** — repo already carries PrismML Hadamard machinery + QTIP §6b
   codebook research; rotations spread outliers → low-bit NMSE drops drastically.
3. **Optimal per-group scale search** (fit_scale_true_mse already wired — L5/Q1 heritage).
4. **Mixed tiers** (D-40 precedent) — saliency-guided bit allocation inside blocks.
5. **Native low-bit pre-training via Sunforge/INFERNO (D-62)** — the floor mechanism for
   sub-2-BPW formats (no fake quant, no FP master weights; measured, not assumed).

## 4. Interaction with MX scale budgets (MX-SCALE-BUDGET-PLAN.md §4)

Mixed `_0` designs (Fix B group-downgrades) must be **saliency-guided (imatrix)**, not uniform,
so the **global monotonic ordering still holds** — e.g. `Q_MX_2_0` (2.00, mixed) must measure
strictly better than `Q_MX_1_K_H` (1.75, mixed). If uniform downgrades break ordering, that is
a design bug caught by the extended `test_tier_order`, not something to loosen.

## 5. Acceptance criteria (wave done = all true)

- [ ] `kCaps` rows for all 153 formats, every cap ≤ 6.00 (floor) where physics allows (≥ ~2.25
      BPW straight-reconstruction); sub-2-BPW PT caps reported honestly with the bound stated
      — no cap loosened vs measured values (R-HARD-008).
- [ ] **Sunforge native-training path demonstrated (D-62):** model pre-trained natively at
      ~1.75/~2.00 BPW (no fake-quant, no FP master weights) → model quality ≥ 94% measured
      (staircheck/task).
- [ ] Strictly decreasing caps across every +0.25 step, whole ladder (extended
      `test_tier_order`), zero flat spots.
- [ ] High-BPW formats at 99.99%+ (1e-3..1e-5 caps) — no regression vs current caps.
- [ ] staircheck real-PPL monotonicity across the ladder (adjacent pairs, D-41 protocol).
- [ ] fusion-imatrix calibration pipeline measured and wired (the floor mechanism).
- [ ] Telemetry `Gate` state honestly reported; D-55 report per session.

## 6. Sequence

Runs **after/with** the T-KS3 codec wave (caps derivation needs codecs for 153 formats) and
**with** staircheck (end-to-end PPL). imatrix saliency feeds both the `_0` mixed designs
(scale-budget doc §4) and the floor push. **Native-training track (sub-2-BPW floor, D-62
Sunforge) runs on the operator's TPU/GPU compute (Kaggle/Colab; TRC proposal) once codecs + the
native low-bit training loop are wired.**
Parallelizable with MX-SCALE-BUDGET implementation once codecs exist.
