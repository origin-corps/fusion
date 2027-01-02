# Pending Decisions — Operator Rulings Needed (2026-12-31)

> **STATUS 2027-01-01: ALL ITEMS RULED.** The operator delegated the sitting
> ("saare ke saare decisions lena start kar!") and every item below was ruled
> and recorded in `decision-log-detail.md` as **D-72…D-81**, with the Grill
> Transformer park recorded as **D-71**. This page stays as the record of the
> questions asked; the rulings themselves are in the decision log.

One page, everything waiting on the operator, so the rulings can be given in
one sitting and the millions-of-LOCs track opens. Each item states the
question, the options, the recommendation, and the blast radius of the
choice. Rulings get recorded in the decision log (`decision-log-detail.md`,
append-only, next free id D-71 onwards).

## Standing rulings already given (recorded here for completeness)

| # | Ruling | State |
|---|---|---|
| R-A | **NCM and DSpine are separate things, both kept**: token-generation speed comes from NCM, DSpine AND DFlash/DFlash-2 — encode/decode speed is a first-class goal ("har jagah speed me beat karna") | **GIVEN 2026-12-31** — replaces the T6 "merger" framing; becomes a speed track, not a merger |
| R-B | **Draft Spark** is part of the engine's formats/quant work (already landed via D-59), its remaining completion rides the formats track | **GIVEN** |
| R-C | **Audits 7-8 = whole repository**, no module excluded | **GIVEN** |
| R-D | **Audit target is 8 now; the 4 beyond (9-12) wait for the operator's word** | **GIVEN** |

## Decisions waiting on the operator

### P-1. Loop Transformers — loop-exit policy (was T1.2 / OPEN-DECISION #6)
- **Question:** when a looped model exits the loop early (adaptive exit), what
  rule governs the exit?
- **Options:** (a) fixed depth T per prompt class; (b) learned exit gate
  (halting head) with a confidence threshold; (c) U-curve optimum from the
  research note (fixed for the reference model, adaptive later).
- **Recommendation:** (c) for the first implementation, (b) as the second
  wave — matches the G/S design note already written.

### P-2. Loop Transformers — S/G depth-axis variant (was T1.3 / OPEN-DECISION #13)
- **Question:** which G/S formulation ships as the reference?
- **Options:** the 8 G-statements + 6 S-statements in master-plan §5c.6 —
  pick one G + one S pair as the concrete kernel.
- **Recommendation:** smallest verifiable pair first (one depth-axis variant),
  the rest stay research until the first one is measured.

### P-3. Loop Transformers — the T1.4 memo set (five rulings in one)
- loop-µP ×1/N scaling: adopt or defer?
- T=2 fixed-depth baseline: run it?
- exit-distribution assert: on which statistic?
- curriculum pick: which schedule first?
- inactive-token skip: enable by default?
- **Recommendation:** defer all five until P-1/P-2 land a runnable loop; they
  are measurement designs, not blockers.

### P-4. Loop Quantization (Track B, world-first) — weights & KV policy
- **Question:** shared vs separate weights across T loops; KV-cache policy
  (naive vs shared-KV 15→4 sets).
- **Recommendation:** shared weights + shared-KV (the memory argument is the
  entire point of looped inference at 1.0 BPW).

### P-5. EIN — scope, stack, benches (T7.1–T7.3)
- **Question:** which implementable subset; which of the 3 parallel stacks;
  whether to wire CS-Bench/D&CC-Bench/MQC-Bench parity now.
- **Recommendation:** implement the per-unit importance/decay + thresholded
  activation subset on the training stack (only place it is measurable),
  defer benches until the subset exists.

### P-6. Mix Quant — MX family final ruling (T5.2)
- **Question:** D-13 quarantine (kept, marked, never claimable) vs fix (give
  the MX tier allocator a real allocator and retest).
- **State:** quarantine is now ENFORCED everywhere (Audit 2). The fix path is
  a real project (tier allocator v2).
- **Recommendation:** keep the quarantine; revisit only after the kernel
  families (F-track) exist, because MX quality depends on the allocator
  measuring real decode costs.

### P-7. The speed track (new, R-A): which order?
- **Question:** NCM, DSpine, DFlash/DFlash-2 — implement in which order, and
  against which baseline ("beat" = measured tok/s on the same T4 pair?).
- **Recommendation:** DFlash (draft-model speculative decode) first — it has
  the clearest tok/s win and the engine already has speculative scaffolding;
  then DSpine (budgeted depth); NCM last (biggest design surface).

### P-8. Docs/publication: 512-page artifacts & stale issues
- The 35+60 open issues are the snapshot-era T-checkboxes; **question:** close
  them wholesale (they are all superseded by the completion plan) or keep and
  triage?
- **Recommendation:** close-with-pointer (each gets one line pointing at
  `completion-plan-2026-12-31.md`), keep any with live work open.

### P-9. Release cadence for the UI line
- The Glory UI DOWNLOAD line now sits at the bottom; **question:** every
  transformers release carries it, or only stable (v*) releases?
- **Recommendation:** every release (preview included) — it costs one line,
  and previews are what the operator shares.

### P-10. `--allow-quarantined` style escape hatches (Audit 2 side effect)
- The writers now refuse quarantined ids outright. **Question:** is there any
  legitimate inspection path that needs an escape flag, or is refuse-always
  right?
- **Recommendation:** refuse-always; add a flag only if a real tool needs it.

## Context carried into every ruling

- Audit state: 1-5 fixed & pushed; 6's two highs fixed in code (awaiting
  commit with this batch); 7-8 pending (whole repo, one at a time).
- Kaggle: v11 running; %ntid + special-register + .shared causes identified
  and fixed; 17/17 expected this run.
- Draft Spark remaining: QuantMagic edge cases, fusion-imatrix calibration
  integration, Fusion Attention per-backend kernels (formats track).
- The two archive trees: `_refer` (14 upstream projects, port table in the
  completion plan) and `_draft` (T1-T15 grind queue + research index).
