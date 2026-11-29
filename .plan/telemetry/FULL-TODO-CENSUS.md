# Fusion Superproject — Full To-Do Census

> **Generated:** 2026-11-29 (zero-drift round: every §0 number re-verified live on disk —
> census.py run + checkbox counts + JSON parses; prior snapshot 2026-11-18) · **Scope:** the
> whole `fusion/` superproject (plan tree + both engine repos). Every number below is read
> from disk, not from memory.
> **Regen:** `python .plan/.rea-tmp/census.py` (counts) · `python .plan/.rea-tmp/plan_scan.py`
> (plan-side sweep) · `python .plan/.rea-tmp/opclean_state.py` (Operation Clean code state).

## 0. The numbers

| Ledger | Open | Total | Source |
|---|---|---|---|
| Grind tree (`TODO-TREE.md`) | **42** | 78 (36 done) | `.plan/telemetry/TODO-TREE.md` |
| Defect ledger (`DEFECTS.md`) | **58 pending** (55 top-level + 3 indented sub-items) | 64 rows (3 fixed · 3 verified-not-a-bug) | `.plan/review-tracking/DEFECTS.md` |
| Master plan Phase-0 OPEN bullets | **20** (bold-tagged `**[OPEN-…**` queue items — unified rule, 2026-11-29) | — | master plan §11 Phase-0; the two prose `[OPEN-…]` mentions at L1061/L1065 are cross-references, not items |
| Operation Clean task register | **9 open** | 24 | `.plan/docs/operation-clean/PLAN.md` |
| Verification gates (V1–V33) | 33 gates | 33 | master plan §14 |
| Execution phases | 9 | 9 | master plan §11 |
| Review findings queue (`FIX_QUEUE.json`) | **51** | 51 | `.plan/review-tracking/` |
| Verified findings (`findings_verified.json`) | 44 confirmed · 59 incomplete · 21 unverified · 23 refuted | 147 | same |
| **Source `TODO`/`FIXME`/`HACK` markers** | **0** | — | `transformers/` + `code/` (both clean, 2026-11-29 re-run) |

**Plan-side open checkboxes: 100.** (42 tree + 58 defects; every other `.md` in the tree is
either prose or a closed ledger — `code/payloads/skills/**` checklists are third-party
artefacts, not project to-dos, and are excluded.)

> **Correction (2026-11-29, same round):** the first zero-drift refresh wrote the defect
> pending count as 55 — that was a top-level-only checkbox grep. The correct count is **58**
> pending (3 indented E1a/E1b/E1c sub-items included; 64 rows total). `census.py`'s defect
> counter was also fixed this round: it matched prose words (OPEN/unfixed/PENDING/TODO), not
> ledger rows — it now counts `- [ ]` / `- [x]` / `- [~]` checkbox rows and reports
> 58 / 3 / 3. Own-error, own-correction — recorded per D-19.

> **2026-11-29 refresh note:** §0 is the live-verified snapshot. Sections 1+ below remain the
> 2026-11-18 detailed snapshot pending their own regen — do not cite their per-item counts
> against §0 until refreshed. Phase-0 counting is now **unified** on the bold-tagged queue
> rule (20 items) across `census.py` and `gen_dashboard.py`; the old 22-vs-20 discrepancy was
> two prose cross-references (L1061/L1065) counted as items.

---

## 1. Grind tree — 42 open (`.plan/telemetry/TODO-TREE.md`, regen 2026-11-29)

### T1 · Loop Transformers (5)
- [ ] **T1.2** Loop-exit policy decision (OPEN-DECISION #6) — evidence note → operator ruling
- [ ] **T1.3** S/G depth-axis variant pick (OPEN-DECISION #13)
- [ ] **T1.4** Loop-µP ×1/N scaling (#16) · T=2 fixed-depth baseline (#17) · exit-distribution assert (#18) · curriculum pick (#19) · inactive-token skip (#20)
- [ ] **T1.5** U-curve on a **WEIGHT-TIED** looped model (OPEN-UNKNOWN #11) — experiment design + run
- [ ] **T1.6** Stability above few-B params (OPEN-UNKNOWN #23) — literature + experiment design

### T2 · Traditional Transformers (2)
- [ ] **T2.1** §5d market-scan refresh (any 2026-11 papers missed) — browser pass
- [ ] **T2.2** Baseline bench spec (§9) — traditional vs looped head-to-head protocol

### T3 · Traditional Quantization (2)
- [ ] **T3.1** Quality-floor rulings: D-12 scale fitting · D-13 MX quarantine · D-14 bench honesty
- [ ] **T3.4** `install_test` duplicate header ruling (`magic_size_=15` — deliberate stale fixture vs fix)

### T4 · Loop Quantization / Track B (4)
- [ ] **T4.1** Research: LoopQ/LoopQuant at **1.5 BPW** feasibility note (their numbers are ~4 BPW — what survives at 1.5?)
- [ ] **T4.2** Design: loop-aware quant track spec (§9b.2 Track B → written design)
- [ ] **T4.3** Shared-vs-separate weights ruling (OPEN-DECISION #5) — sets the parameter count
- [ ] **T4.4** KV-cache policy for T loops (OPEN-DECISION #22) — naive (T sets) vs shared-KV (15→4 sets)

### T5 · Mix Quantization (3)
- [ ] **T5.1** Research pass (browser): mixed-format / bit-mixing quantization literature — the one thin area in the audit
- [ ] **T5.2** MX family ruling (D-13 quarantine vs fix) informed by T5.1
- [ ] **T5.3** Security audit 2/10 — MX quarantine enforcement (no MX id sneaks into the wire path)

### T6 · DSpine × NCM merger (3)
- [ ] **T6.1** NCM full read — arXiv `2610.14162` Appendix F.1.1 + I (OPEN-RESEARCH #10) — browser
- [ ] **T6.2** DSpine §3c spec × NCM §3b spec → **merger design** (one generation-mechanism doc)
- [ ] **T6.4** Security audit 3/10 — generation paths (V20 class: JIT-emitted C++ bounds)

### T7 · EAIN (3)
- [ ] **T7.1** Scope to the implementable subset (OPEN-DESIGN #7) — per-unit importance/decay + thresholded activation + local plasticity
- [ ] **T7.2** Stack choice ruling (OPEN-DECISION #8) — which of the 3 parallel continual stacks EAIN sits on
- [ ] **T7.3** Bench wiring (CS-Bench / D&CC-Bench / MQC-Bench parity targets §4)

### T8 · Inferno deep breakdown (3)
- [ ] **T8.1** Full Inferno kernel + training-engine breakdown (file-by-file, call graph)
- [ ] **T8.2** Security audit 4–10 across Inferno (memory-safety, dead code, bench honesty)
- [ ] **T8.3** Gap review vs origin requirement → close every miss

### T9 · Cross-cutting (2)
- [ ] **T9.3** Ledger tags updated as items close (nothing silently open)
- [ ] **T9.4** **GRAPHIFY** — regenerate the full `fusion/` graph with the graphify skill (both component repos + `.plan` in scope)

### T10 · READMEs (1)
- [ ] **T10.4** Standard "every detail, opened up" — operator runs the research audit ×3 for publishability

### T11 · `_archive` mining (3)
- [ ] **T11.1** Inventory `.plan/_archive` (md/pdf/docx counts, duplicate detection)
- [ ] **T11.2** Mine EVERY doc; rename ours to current naming (Sol 4 Flash etc.) and copy into `.plan/` under a clean tree — **never override an existing file** (D-26 rule)
- [ ] **T11.3** Cross-link mined docs from master plan + BLUEPRINT

### T12 · PDF completeness audit (4)
- [ ] **T12.1** List every PDF that ever existed in `transformers/` git history (`git log --all --diff-filter=AD -- '*.pdf'`)
- [ ] **T12.2** Compare vs disk + `.plan/_archive`; recover missing ones from history
- [ ] **T12.3** Same check on the superproject repo history (fetched origin/main)
- [ ] **T12.4** Per-doc status report: in-git / recovered / missing

### T13 · Publishable research package (7)
- [ ] **T13.1** Research audit ×3 for publishability (operator-led)
- [ ] **T13.2** Research report **PDF + DOCX** — same page-block model, **exactly 512 pages each**
- [ ] **T13.2a** Cover + title page + document-control page + manual TOC (looks-first)
- [ ] **T13.2b** Body: superproject, D-01..D-30, engine, quantization ladder, seats, research
- [ ] **T13.2c** Appendix: annotated source-file cards fill the page count to exactly 512
- [ ] **T13.2d** Verify with `pdfinfo` (PDF) and Word COM → `pdfinfo` (DOCX); both must read 512
- [ ] **T13.2e** **PENDING (2026-11-14)** — publication build round in flight, uncommitted

### T15 · Docs proof round (0 open — complete)
- [x] **T15.2** closed 2026-11-29: PDF 512 exact + DOCX 512 exact (thesis/theorems round)
- [x] **T15.3** closed 2026-11-29: manifest + dashboard §8 + checkbox updates

---

## 2. Defect ledger — 58 open (`.plan/review-tracking/DEFECTS.md`)

> `DEFECTS.md` is **stale in both directions**: many rows below were closed by the L2/L2b/L2c/L2d
> work (2026-11-14) but their checkboxes were never ticked, and some rows pre-date the
> rename. Reconciling this ledger against the code is itself an open item.

### CRITICAL (4)
- [ ] `code/packages/cf/src/mad/utils/advanced-memory.ts:427` — `addToHot()` hard-hang
- [ ] `code/packages/cf/src/mad/core/god-runtime.ts:3015` — unbounded discussion loop
- [ ] `code/packages/cf/src/mad/core/god-runtime.ts:3679` — VerificationEngine `Math.random()`
- [ ] `transformers/src/codec/block_codec.cpp:401` — `sc_f[256]` stack overflow (n > 8192) *(= Operation Clean **S1**)*

### HIGH (18)
- [ ] `transformers/src/tokenizer/bpe_tokenizer_bpe.cpp:511` — unvalidated vs/len
- [ ] `transformers/src/model/transformer.cpp:363` — GQA `kh` OOB
- [ ] `transformers/src/inference/inference_paging.cpp:263` — pool size wrap
- [ ] `transformers/src/model/kv_cache.cpp:876` — mutex race
- [ ] `transformers/src/inference/generator.cpp:242` — empty prompt underflow
- [ ] `code-fusion` BYOK cost/budget/recursion (`byok.ts:417`)
- [ ] `god-runtime.ts:5878` — Gauntlet simulated
- [ ] `god-runtime.ts:5264` — Production gate fabricated
- [ ] `god-runtime.ts:401` — stream failure → empty success
- [ ] `god-runtime.ts:2146` — StateManager rejects legal configs
- [ ] `god-runtime.ts:928` — EventBus listener leak
- [ ] `settings:621` — concurrent edit loss
- [ ] `home-paths:102` — migration stranding
- [ ] `hooks-claude-code:270` — infinite stop
- [ ] `cordis-host-runner:210` — orphan fiber
- [ ] `cordis-client-runner:182` — wedged transition
- [ ] `cordis-host-runner/guard.ts:685` — sandbox escapable
- [ ] `web scaffold.ts:898` — Windows no-op

### Quant-quality Q-series (12) — mostly closed by L2, boxes stale
- [ ] **Q-1** Q_12 plain encoder suboptimal scale fit: 41.45 dB@n=256 vs K_H ~59 dB *(= **Q1** task)*
- [ ] **Q-2** Q_6 same issue (3 iters, no golden section): 31.08 dB@256 *(= Q1)*
- [ ] **Q-3** Q_3 same issue: 11.91 dB@256 *(= Q1)*
- [ ] **Q-4** Q_G_12 budget formula suspicious
- [ ] **Q-5** Q_12_K_L/M/H — L vs M wire/search identity
- [ ] **Q-6** MX mixes far behind plain at the same BPW *(= **T5.2**)*
- [ ] **Q-7** Q_G_12 worse than Q_G_8 — quality inversion
- [ ] **Q-8** Q_G_16_K_* claimed 16.00 vs wire 16.5
- [ ] **Q-9** test_format_audit MX inversion (16>12 should be better)
- [ ] **Q-10** BitNet comparison bench prints FALSE claims *(= **Q2** task)*
- [ ] **Q-11** Ternary exists only as an in-memory engine, not a wire format *(= **L2c**, now landed)*
- [ ] **Q-12** Q_1 (1.0 bpw) 3.53 dB vs BitNet 1-bit — head-to-head on real weights

### Bench-honesty C-series (3)
- [ ] **C-1** `bench_bitnet_comparison` hardcoded % claims vs actual bpw (= Q-10)
- [ ] **C-2** `test_format_audit` PSNR floors too lax (cap 20 dB "sanity")
- [ ] **C-3** `bench_industry_real` — no Q_12/Q_24 in singles list; tiers missing high-BPW bands

### Other (7)
- [ ] **D-2** CMake `QUANT_BUILD_ADAPTERS=OFF` by default — adapters/tools not built in the default CI config
- [ ] **E1a** MX family CATASTROPHIC: −21..−37 dB vs same-BPW refs
- [ ] **E1b** 8-bit K-variants lose on real data: QG_8_K @8.5 (53.60) vs Q8_0 (59.75) = −6.15
- [ ] **E1c** INT8 uniform @8.125 — no exact slot
- [ ] **E2a** name-vs-wire 27 GAPS ALIVE *(= **L2** — now closed, box stale)*
- [ ] **E2b** QG6/QG_6_K tails n=8..15 1-byte overrun *(= **S2**)*
- [ ] **E2c** `test_format_audit` weak: only N=256, sigma-1.0, tol 1e-3 *(= **T1**)*
- [ ] **E3a** 105 names ≈ 20 distinct codecs; 54 K names with ZERO K-quant internals
- [ ] **E3b** registry bugs: `format_registry.h:187` maps all 9 half-GRP → `RegFormat::Q1` *(= **L3**)*
- [ ] **E3c** README:237 "No external quantization schemes implemented or referenced anywhere" is FALSE *(= **Z3**)*

### Operator rules G-series (7) — **all satisfied by L2; boxes stale**
- [ ] **G-1** Binary: `Q_1` = binary, EXACT 1.0 BPW (wire = name)
- [ ] **G-2** Ternary: `Q_1_K_H` = PURE TERNARY (−1/0/+1) at 1.50
- [ ] **G-3** M tier: exact 1.25 BPW; quality strictly BETWEEN L (1.0 binary) and H (1.5 ternary)
- [ ] **G-4** GRP families follow the same L/M/H rule
- [ ] **G-5** ZERO BPW violations project-wide
- [ ] **G-6** Operation name = **Operation Clean**
- [ ] **F-0** Q-10 + Q-11 = DO NOT BUILD (dropped by the operator)
- [ ] **F-1/F-2/F-3** rule/format-count/plan-inclusion directives

---

## 3. Master plan Phase-0 OPEN ledger — 20 bullets (master plan §11, L2336–L2363; unified bold-tag rule)

**15 × OPEN-DECISION**
1. #5 — shared weights vs separate weights for transformed layers
2. #6 — loop-exit policy: learned gate vs post-hoc confidence readout
3. #12 — the `G` formulation (recommend **B** index-selected + **C** depth correction)
4. #13 — the `S`/`G` depth-axis variant (Attention-Residual family)
5. #14 — put `G` in the quantisation test set from day one (OASIS)
6. #15 — default routing to a small loop count vs fixed-depth baseline
7. #16 — adopt Loop-µP residual ×1/N
8. #17 — default loop count 2, measure up to 4
9. #18 — exit gate + direct monitoring of the exit distribution
10. #19 — correctness-directed online depth mask as the loop curriculum
11. #20 — routing per-token **and** attention-work-reducing
12. #21 — residual interface: Loop-µP ×1/N vs Loopback per-block update
13. #22 — KV-cache policy for T loops
14. #24 — where the harness talks to the engine (C++ `WorldModel` vs re-implementation)
15. #16′ — Loop-µP ×1/N with an LR independent of N

**1 × OPEN-DESIGN**
- #7 — EAIN scoped to the implementable subset only

**2 × OPEN-UNKNOWN**
- #11 — reproduce the step-0 U-curve on a **weight-tied** looped model
- #23 — add an OOD-stability gate, not just a loss gate

**1 × OPEN-RESEARCH**
- #10 — read arXiv `2610.14162` in full (Appendix F.1.1 + I)

**1 × OPEN-ACTION**
- Deliverable: a design note in `transformers/` (no docs system today — create one modelled on `code/docs/AGENTS.md`, with the tier taxonomy, word budgets and one-physical-line-per-paragraph rule)

---

## 4. Operation Clean register — 24 tasks, 9 still open

> **Lane note (2026-11-29):** §4, §9 and §10 carry **Operation Clean agent's lane** (the
> `transformers/` engine work: S1/S2, L3/L4/L7, Q1/Q2/Z2, build state). Their state below is
> the 2026-11-18 snapshot; the OC agent's own rounds supersede it — do not cite these rows
> against the live engine state, and this agent does not rewrite them.

**Verified closed:** L1 (enum + validity, `FORMAT_COUNT=69`, `format_is_valid`, `kFormatValid`) ·
L2 (+ L2b/L2c/L2d — refinement, ternary, half-retirement; gate **78/78**) · L5 (consumers) ·
L6 (`MoEModel::save` writes the payload's true format) · T6.3/V20 · T3.5.

| ID | Task | State (verified on disk 2026-11-18) |
|---|---|---|
| **P0.1** | Workflow-wait + findings reconcile | ⚠️ `findings_verified.json` exists (44/23/59/21) but DEFECTS boxes stale |
| **P0.0** | Working-tree triage + build-eng2 | ❌ **`build-eng2` is a stale junction** — CMakeCache points at the pre-rename `transformers-fusion/` path; reconfigure refuses. Fresh `build-gate/` works |
| **P0.2** | Planning docs (PLAN/LADDER/DECISIONS) | ✅ exist |
| **P0.3** | Plan-audit integration | ✅ applied |
| **S1** | `dequant_grp8_compound` `sc_f[256]` overflow | ❌ **open** — DEFECTS.md CRIT row still unticked |
| **S2** | `quant_6k` d-only tail overrun (n=8..15) | ❌ **open** (E2b) |
| **S3** | Kill the +1 byte allowance | ⚠️ partly — strict tests exist; verify |
| **S4** | TF critical + high review findings | ❌ 5 CRIT + 13 HIGH still open |
| **L1** | Format enum + validity table | ✅ |
| **L2** | Codec rewire + M/H encoders + ternary H | ✅ **closed 2026-11-14** (T3.6) |
| **L3** | Registry / planner / inferno / ste_quantizer | ❌ **open** — `ste_quantizer.cpp` does **not** consume `format_bpw`; `format_registry.h:187` half-GRP→Q1 bug unverified |
| **L4** | Persistence compat (`format_compat.h`) | ⚠️ **1 old clamp predicate left** (`wire_fmt < FORMAT_COUNT`) |
| **L5** | Consumers (adapter / import / benches) | ✅ |
| **L6** | Model + production labels | ✅ (MoE) — `production_api.cpp` labels unverified |
| **L7** | MX quarantine + `Q_G_MX_3_5` 3.78125→3.50 | ❌ **open** — no quarantine marker in `format_registry.cpp` |
| **T1** | Test migration + harness (`test_wire_budgets`) | ⚠️ partly — `test_format_audit` still N=256/sigma-1.0/tol-1e-3 |
| **Q1** | Scale-fit quality (`fit_scale_true_mse` wired) | ❌ **open** — Q_12/Q_6/Q_3 still 3-iteration LS, no golden-section |
| **Q2** | Bench honesty (target_bpw, OOB `pick(rs,q_ids,7)`, hardcoded rows) | ❌ **open** |
| **Z1** | Zero dead code | ⚠️ partly — `fit_scale_true_mse` dead-code question open |
| **Z2** | Casing `QUANT` → `Quant` | ❌ **open** — **138** `QUANTReader/Writer/Header/Weight/IdxWriter` refs + **8** `ExternalFormat::QUANT` remain |
| **Z3** | README / docs rewrite | ⚠️ partly — root README exists; **7** conflicting `SHA256_TEST_LOG.md` copies |
| **V1** | Final verify + dominance bench on real weights | ❌ open |
| **R1** | TF security findings | ❌ open (FIX_QUEUE) |
| **R2** | TF correctness findings | ❌ open |
| **R3** | TF build findings | ❌ open |
| **R4** | CF criticals (`code/`) | ❌ open (3 CRIT + 13 HIGH) |
| **R5** | CF highs (`code/`) | ❌ open |
| **R6** | CF mediums (`code/`) | ❌ open |

---

## 5. Verification gates — 33 (master plan §14)

V1 4M native context · V2 no compaction on fill · V3 doubling · V4 2M output limit · V5 PDF test ·
V6 never forgets · V7 live decisions + env learning · V8 sweep definition-of-done ·
V9 zero dead code · V10 attention correctness · V11 context-rot regression · V12 lost-in-the-middle
regression · V13 neurons actually used · V14 benchmarks · V15 EAIN beats **both** · V16 compaction is
gone · V17 zero dead code re-checked · V18 KAT layer computes the Fusion formula · V19 forward/backward
parity · V20 the 2048 generated-code cap is gone *(memory-safety half ✅, capability half open)* ·
V21 `.idx` is lazy and lossless · V22 1.5 BPW exact on the wire · V23 NCM reconstruction fidelity ·
V24 NCM actually speeds up generation · V25 NCM scales past 725M · V26 routing beats a fixed schedule ·
V27 context-rot decay flat with n · V28 no fabricated metrics · V29 no unauthenticated network
listener · V30 32× Inferno speed floor · V31 fail-loud backend contract · V32 industrial parity at
equal BPW · V33 the ladder is reachable and correctly cased.

---

## 6. Execution phases — 9 (master plan §11)

Phase 0 Research (**BLOCKING GATE**) · Phase 1 Stabilise · Phase 2 Architecture (the engine) ·
Phase 3 Harness (CodeFusion → the Cordis seam pattern) · Phase 4 Neurons (EAIN) · Phase 5 Benchmarks ·
Phase 6 Training · Phase 6b NCM · Phase 7 Docs, release, cleanup.

---

## 7. Review findings queue

- `FIX_QUEUE.json` — **51** entries (`severity`, `verdict`, `category`, `file`, `line`, `title`, `detail`, `cluster`)
- `findings_verified.json` — 44 **confirmed** · 23 **refuted** · 59 **incomplete** · 21 **unverified_low**
- `verdicts_reconciled.json` — 173 verdicts
- `retry_queue.json`, `votes_raw.json`, `workflow_results_dump.json`, `workflow_extracted/` — raw review artefacts
- `DEFECTS.md` line 10 — *"Verification status: PENDING (verifiers died on 429; resume running)"*

---

## 8. Parked by operator ruling (D-25)

- **Sonar (DSH)** effort-slider integration — `code/slider/effort` = `dsh-claude-effort-slider` v0.9.4 (MIT), 38/38 tests
- **Zenix (Claude Desktop)** effort-slider port — shape **A** (DOM-inject) or **B** (native rebuild), still to pick
- Git commits for both repos — awaiting the operator's order

---

## 9. Infra / hygiene debt (not in any ledger)

> **Lane note (2026-11-29):** rows 1–3 below (build-eng2 junction, MicroFn symbols, the
> `transformers/` working tree) are **Operation Clean agent's lane** — snapshot state, do not
> cite as live. Row 4 (`graphify-out/` staleness → T9.4) is **this agent's lane** (fusion
> telemetry, regenerable output).

- `transformers/build-eng2/` — a **stale junction** whose CMakeCache points at the pre-rename
  `transformers-fusion/` path; `cmake -S . -B build-eng2` refuses to reconfigure. Delete the
  junction (not its target) and re-create. Working alternative: `transformers/build-gate/`.
- `src/math/math_avx2_tiled.cpp:217,258` — `MicroFn` / `select_micro_ab` / `select_micro_scalar`
  are **used but not defined anywhere in the tree**; HEAD had them, an uncommitted rewrite
  (+50/−147) removed the definitions and kept the call sites ⇒ **the build is red**.
- `transformers/` working tree — 22 modified files (+1562/−738) at HEAD `cf62061`, incl. the
  L2 codec work; **not committed**.
- `graphify-out/` — last generated 2026-10-26, cache touched 2026-11-04 ⇒ **stale vs the current tree** (T9.4).
- `DEFECTS.md` + `TODO-TREE.md` are out of sync with the code in both directions (see §2).

---

## 10. Master priority queue (what to pull next)

> **Lane note (2026-11-29):** items 1–7 are **Operation Clean agent's lane** (engine
> build/codec/test work). Items 8–10 are the research/docs grind — this agent's lane.

1. **Unbreak the build** — restore the 3 `MicroFn` symbols in `math_avx2_tiled.cpp`; drop the
   stale `build-eng2` junction.
2. **Commit the L2 work** — 22 modified files, 78/78 gate green, nothing pushed.
3. **S1 + S2** — the two remaining memory-safety defects (`sc_f[256]` overflow, `quant_6k`
   1-byte tail overrun at n=8..15) — both are CRIT-class and both have known fixes.
4. **L4 leftover + L3 + L7** — the last one old clamp predicate, `ste_quantizer` ladder
   duplication, MX quarantine enforcement.
5. **Q1 (scale fit)** — `fit_scale_true_mse` → Q_3/Q_6/Q_12/Q_2/Q_4; this is the quality gap
   that the 1.0-BPW side goal ultimately rests on.
6. **Z2 (casing)** — 146 ALL-CAPS `QUANT*` symbols still in the engine.
7. **R4/R5** — the 3 CRIT + 13 HIGH `code/` findings (addToHot hang, god-runtime loop,
   `Math.random()` gate).
8. **T1.2–T1.4** — the operator-ruling table for the 15 OPEN-DECISION items (the §5c.6 design
   note already carries the evidence and a recommendation for each).
9. **T6.1 / T6.2** — the NCM read + the DSpine×NCM merger design.
10. **T11 / T12 / T13** — the docs-mining, PDF-audit and 512-page publication packages.
