# W7 Architecture Notes — Loop Quantization and EIN

Design notes for the two world-first research tracks in
`implementation-plan-2027-01-01.md` W7, written against the live tree on
2027-01-01. Both designs are measurement-first: no quality number is claimed
here; each track names the measured bars that decide whether it works.

## Part A — Loop Quantization (D-75: shared weights, shared KV)

### The problem it exists to solve

A looped model runs the same block T times. Single-pass quant error compounds:
one weight error ε is amplified by the block map's Jacobian every iteration,
so a 7 dB-PSNR format that is fine at T=1 breaks PPL at T=8. "Pick a 1.5 BPW
format" is not a loop-quant design — the error path is different.

### The three levers (and where each lives in the engine)

1. **Sharing (memory).** Parameter count is 1/T of a dense model. Per-block
   framing overhead is the real sub-1-bit wall (`fusion_imatrix.h` D-69
   defect-C `effective_bpw`); the win comes from sharing, not from a new
   codec. The ladder stays the 156-format contract.
2. **Error re-absorption.** Iterative refinement partially re-absorbs noise
   when the loop map is contractive in the error direction. Precision goes
   where early-iteration error compounds; sign-only tiers cover late-stage
   detail. This is measured, not assumed (A4).
3. **Loop-aware saliency — the actual quality lever.**
   `fusion_imatrix_weight_priority_hessian()` computes `a_i² · w_i²` from one
   forward pass. Loop quant needs:

   ```
   S_i = Σ(t=1..T) λ(t) · (a_i(t))² · w_i²
   ```

   with `a_i(t)` captured per iteration across T calibration iterations and
   `λ(t)` **measured** by quantizing one group and recording the output drift
   contribution per iteration. API impact is minimal: the hessian entry point
   already accepts a priority vector; the vector becomes loop-weighted. The
   menu is the existing 24-format menu (D-70).

### The engine-specific angle: exit-margin parity

The exit policy (D-72: U-curve depth first) reads logits margin to choose
depth. Quantization shifts the margin → the model exits at the wrong depth →
quality cliff that per-tensor MSE does not see. So the allocation objective
carries an explicit **exit-statistic fidelity** term alongside weight MSE.
Testable: exit-depth distribution of the quantized model vs the FP model on
the same prompts.

### KV policy

Shared KV (D-75) means T writes + T reads — KV error compounds too. Per-
iteration KV budgets follow the same saliency framework: early iterations get
more KV precision (they seed later ones), late iterations less. No separate
codec.

### Build order and bars

```
A1  Looped reference model (D-72/D-73)       one G/S pair, U-curve exit
A2  Loop-aware calibration                   per-iteration activation capture
A3  Loop-aware allocator                     hessian priority + exit-margin term
A4  Measured bars                            staircase 1.0/1.25/1.5/1.75/2.0 BPW
                                             per-sample PPL, exit-depth parity,
                                             per-iteration logit drift bounded
A5  World-first claim                        only after A4 numbers exist
```

Honest framing: `fusion_imatrix.h` itself states `quality% = 100 − NMSE%`
does not reach 99.99 for FP sources near 2 BPW (physics). The deliverable is
"best measured format mix at exact 1.0 BPW, monotone, exit-parity-verified",
never a percentage slogan.

Dependencies: W1 kernel shapes (decode must stay native, or the 1 BPW gain
evaporates in dequant-to-float); looped model (W7 first slice). Grill park
(D-71) has no effect on this track — the loop runs on the U-curve/G-S pair.

## Part B — EIN (Enhanced Intelligence Neurons; D-76)

### Current ground truth (live, 2027-01-01)

| Piece | Where | State |
|---|---|---|
| Unit model | `include/quant/research_ein.h`, `src/trainer/research_ein.cpp` | `EinUnits` toy: threshold dead zone, per-unit importance decay, RPE local rule; **not wired into DenseModel** |
| ECC / Fisher | `include/quant/continual_engine.h` | `ECCState` fisher diagonal, `CompressedReplayBuffer` fisher-weighted replay, `ForgettingBenchmark` |
| Quant router hook | `src/codec/mx_ha.cpp` Stage 3 | `g_router` permutation hook, default identity no-op, budget re-enforced in Stage 4 |
| Tests | `test_research_modules` | dead zone, importance growth+decay, RPE sign, importance-gated plasticity, toy end-to-end learning — all pass |

### The quality levers (why this improves quality, measurably)

1. **Retention (anti-forgetting).** Importance-gated plasticity means heavily
   used units move slower; ECC's Fisher diagonal gives the per-parameter
   version. EIN adds a per-unit nonlinear gate on top — the two are
   complementary, not duplicates.
2. **Adaptation speed.** The RPE local rule is neuromodulated (reward sign
   selects strengthen/weaken), which is cheaper and faster per step than
   gradient descent alone on small task shifts. Measured as steps-to-loss.
3. **Sparsity at equal quality.** The threshold dead zone makes `active < n`;
   the dead units cost no compute. Bar: sparsity ≥ X% at loss delta ≤ Y%
   (numbers set by the first measured run, never before).
4. **EIN × quant synergy (cross-link to Loop Quant).** Per-unit importance
   feeds the `mx_ha` Stage 3 router: units that matter get more bits at the
   same total BPW. Measured bar: same-BPW NMSE with EIN-driven allocation vs
   saliency-only allocation.

### Architecture (E1 → E5)

```
E1  EinLayer as a real layer              opt-in config in DenseModel;
    (settles F-12)                        forward/backward with a surrogate
                                          gradient on the threshold gate
                                          (straight-through outside the dead
                                          zone, 0 gradient for dead units);
                                          parity test: EIN disabled ⇒
                                          bit-identical to baseline
E2  Fisher-ECC integration                importance_i fused with the Fisher
                                          diagonal as a per-unit prior;
                                          update_fisher() unchanged, the
                                          gate consumes its diagonal
E3  Router hook wiring                    per-unit importance → g_router →
                                          mx_ha Stage 3 → quant allocation;
                                          exact-budget lock (Stage 4) keeps
                                          the wire honest
E4  Measurement harness                   ForgettingBenchmark (A→B task
                                          sequence) + reward-prediction
                                          convergence + sparsity/accuracy
                                          curve; bars fixed only after the
                                          first real run
E5  Consolidation (F-05)                  offline pass freezes importance
                                          above threshold (permanent units,
                                          decay → 0); loud contract: no
                                          silent freeze, every frozen unit
                                          named in the report
```

### Quality bars (all measured, none claimed)

| Bar | Baseline to beat | Instrument |
|---|---|---|
| Forgetting (task A after learning B) | plain fine-tune, and ECC-only | `ForgettingBenchmark` |
| Adaptation speed (steps to loss) | same-task LoRA fine-tune | trainer logs |
| Sparsity at equal loss | dense baseline | `active_count()` per step |
| Same-BPW NMSE | saliency-only allocation | `test_research_modules` + wire budgets |

### Honest limits (kept from R-15)

- The known failure mode is that naive recurrence can be gradient-irrelevant;
  E1's surrogate-gradient, train-through-parity test is exactly what keeps the
  track from being vacuous. If parity fails, the design reports it instead of
  shipping a dead branch.
- The current unit model is toy-scale; scaling to real widths is E1's job, and
  its cost (importance bookkeeping, per-unit thresholds) is measured, not
  assumed zero.
- External bench parity (CS-Bench/D&CC/MQC) waits per D-76 until the subset
  is measured on the engine's own harness.
- Loan from the router hook: a malformed router output is ignored by design
  (`mx_ha.cpp:213` validates and re-sorts), so a bad EIN signal can never
  corrupt the wire — it only loses the improvement.

## Cross-references

Plan: `../planning-audits-and-history/implementation-plan-2027-01-01.md` (W7).
Rulings: D-71 (Grill park), D-72/73/74 (loop), D-75 (shared weights+KV),
D-76 (EIN subset on the training stack) in `../decisions-and-rules/decision-log-detail.md`.
Research basis: R-02, R-12, R-14, R-15 in
`../research-and-theorems/research-index-detail.md`.
