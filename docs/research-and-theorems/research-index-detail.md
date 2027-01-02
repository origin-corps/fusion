# Research Index Detail (R-01 to R-18)

Provenance: distilled in English on 2026-12-29 from the operator
snapshot mirror file `RESEARCH-INDEX.md` (242 lines), read together
with the snapshot master-plan mechanisms it points to. Evidence
labels below (disk-verified, paper-only, operator-supplied) are the
snapshot's own labels with their eras; a paper-only item is not a
measured result and is never quoted as one. Live code always wins:
the ladder today holds 156 formats (`FORMAT_COUNT` in
`transformers/include/quant/types.h`, 2026-12-29 audit), so the
69-format wording inside R-04 is that item's snapshot-era title,
preserved and labeled. Summary page: `README.md` in this folder.

## Audit protocol (per item)

1. Read the source document named for the item.
2. Check the evidence status: disk-verified means every cited
   path and symbol was re-read from disk on the recorded date;
   paper-only means literature-level and needing a browser pass;
   operator-supplied means the operator provided the content.
3. Record the pass in the item audit log (append-only); three
   passes are required before an item is called publishable.
4. State the honest ceiling: what the research does not prove.

## Completed research (audit-ready in the snapshot)

| Id | Title | Scope and evidence (snapshot, era-labeled) |
|---|---|---|
| R-01 | Master plan loop, Steps 1-6 | Whole master plan: 117-row source coverage map, 13 gaps, known-answer-test inventory, 156 line anchors, 7-tree audit, 8 decision gates, corruption scan, Phase-0 ledger, identifier re-resolve 67 of 67. Disk-verified 2026-11-12: all seven verifiers exited 0 in that era. Audit passes: plan-loop session, post-rename re-verification, operator pass pending. |
| R-02 | Loop Transformers research | Three loop shapes (model-loop, block-loop, layer-loop), attention across three axes, training effects, market scan, attention-residual depth-axis mechanism, candidate G/S formulations, adaptive routing, EIN literature basis and its honest ceiling. Paper-only for the deep read in the snapshot; browser pass per paper required before calling it complete. |
| R-03 | Traditional Transformers baseline | Baseline side of the loop-versus-traditional comparison: attention and training deltas, market scan, fixed-depth comparison protocol. Paper-only in the snapshot; refresh pass needed for later papers. |
| R-04 | Traditional Quantization / Track A (69-format ladder, snapshot-era title) | Name equals nominal equals wire BPW contract, the 1.5 BPW implemented path as stepping stone, Operation Clean L1-L7 tasks, MX measurement and quarantine (D-13), scale fitting (D-12), bench honesty (D-14). Disk-verified in its era (MX quality measured at minus 21 to minus 37 dB). Live count today is 156 through later decisions; cite the live header value. |
| R-05 | CodeFusion per-part research | A prose research document (64 sections of 32 lines each), explicitly not a build checklist: session-history forensics, registry schema, invariants and the 13-check gate, alias ladder, provenance research, per-part research for every seat, skills inventory, reverse-engineering methodology, phased verification and open questions. Disk-verified against the registry and gate in its era; it still describes the pre-rename seat set, so live truth is the registry plus later decisions. |
| R-06 | Reverse-engineering research (the seats) | Extraction and beautification record for every seat window: MSIX and ASAR extraction for the Codex packages, the VS Code-lineage editor source, the native Quest window, the Claude desktop extraction, the harness trees, the ZCode source monorepo, and the opencode-lineage workspace. Extraction claims were byte-verified in their era; branding gaps remain recorded. Live shapes today: nine seat folders under `code/windows/` with Sonar containing `merger/` trees plus `window.json` (not an empty folder). |
| R-07 | Effort slider reverse-engineering | The DSH effort-slider plugin (v0.9.4): 6-stop slider, 4 real effort values, the harness write path, a fail-open host slot, anchored DOM hooks, 38 of 38 tests. Disk-verified in its era; Sonar integration and the Zenix port parked by D-25. |
| R-08 | Claude Code effort-slider archaeology | Version archaeology across shipped CLI and extension builds: where the slider control appears, the server-side capability gate that actually governs it, 5 levels including max, per-model cost indexing. Paper-only in the snapshot (binary grep evidence, not independently re-run). |
| R-09 | Deleted-docs recovery | Recovery record for the 2026-10-07 purge: what each deletion commit removed, what survived, and what was recovered into the reference-only archive (288 files at snapshot time). One named image stays deleted by ruling (D-26). Disk-verified from git history. |
| R-10 | Workspace rename and superproject recovery (2026-11-12) | Folder renames to `code/` and `transformers/`, remote renames, a quote-safe path sweep, superproject re-initialization with full remote history adopted, submodule path fix. Disk-verified in its era (gate and verifiers green then). |

## Research in progress and pending (snapshot labels)

| Id | Title | Scope, honest ceiling, and state |
|---|---|---|
| R-11 | INT by FP programme (active) | The complete integer-versus-floating-point programme: the difference between families, what is implemented, what can improve, the unique format style applied to both, codebook merger questions (ternary versus binary stacks), and measurement normalization (FLOPS for FP versus TOPS for INT). Code audit disk-verified in its era; literature half paper-only. |
| R-12 | Loop Quantization, Track B (never implemented anywhere) | Loop-aware quantization as a compute contract. Published loop-quantization results sit near 4 BPW; the project target is exact 1.0 BPW (implemented stepping stone 1.5 BPW). The loop-entry adapter fails first under INT4, and no fix is validated above a few billion parameters. Paper-only; 0 of 3 audit passes in the snapshot. |
| R-13 | Mix Quantization | Mixed-format and bit-mixing literature; the MX family measured and quarantined; mixed allocation already present in the mixed formats. Partial in the snapshot: measured, but the dedicated literature pass had not been done. |
| R-14 | NCM, Next-Concept Modeling (arXiv 2610.14162) | The coarse-to-fine generation mechanism: multiscale residual VQ-VAE codes predicted level by level in parallel. Snapshot state: main spec extracted, appendix read pending at that time; a later ruling (D-49) records the appendix read complete. Published checkpoints are task-specific; there is no general-purpose NCM chat assistant, so integration is the project own work by the incremental path. |
| R-15 | EIN, Enhanced Intelligence Neurons | Literature basis (liquid time-constant networks, neuromodulated plasticity, two-compartment units, surrogate-gradient spiking, permanent consolidation, local credit assignment), the honest ceiling that naive recurrence can be gradient-irrelevant, and scoping to the implementable subset plus the open stack-choice ruling. Design open in the snapshot; unit implementation is research-phase work. |
| R-16 | Inferno breakdown | Full file-by-file breakdown of the Inferno kernel and training engine, including generation paths, the critical-defect register, and bench-honesty gates. Not started in the snapshot; it is grind task T8. Live tree today: `transformers/inferno/` holds 5 files (bench, format info, scheduler pair, training simulator). |
| R-17 | Publishable research report | The same research in PDF and DOCX at a 512-page programme target, operator-audited three times. Not started as operator-owned content in the snapshot. Current ruling: publication build material is excluded from documentation sets, and page counts are quoted only from a live verification run. |
| R-18 | The three project READMEs | Publishable-depth root READMEs in prose with average code snippets, each surviving a three-pass audit. Snapshot-era exact line targets (2,048 / 4,096 / 6,144) were later superseded by live re-reads; current counts are always re-read live, never carried from prose. |

## Six live-verified external anchors (recorded 2026-11-14)

The snapshot verified six external papers against their abstract
pages on 2026-11-14; the claims below are that era record and are
the same anchors the root README carries.

| Paper | Verified claim used by the project |
|---|---|
| NCM, Next-Concept Modeling (arXiv 2610.14162) | Multiscale residual VQ-VAE hierarchy; a transformer generates one level at a time in parallel within a level. Reported speedups are against a diffusion baseline (31x on XSum), not against autoregressive models generally. |
| LoopQ (arXiv 2605.16343) | Looped models are PTQ-sensitive through distribution shift, state reuse, and recursive error; loop-aware scaling, alignment, and calibration answer with large W4A4 gains in the paper. |
| LoopQuant (arXiv 2610.16368) | Cross-loop canonicalization, loop-wise precision allocation, and trajectory calibration; W4A4 beats W4A8 baselines on its benchmark model. |
| Feedback exposure (arXiv 2609.30820) | INT4 fails first at the non-residual loop-entry adapter; one-step GPTQ calibration is blind to later recurrence steps and can be worse than round-to-nearest; accumulating Hessians across steps wins on all tested checkpoints in the paper. |
| Microscaling formats (arXiv 2310.10537) | Per-block shared exponent with narrow element types; the family the project quarantined after measuring its weak tier allocator. |
| DeltaNet (arXiv 2406.06484) | Delta-rule linear transformers with a hardware-efficient algorithm; the proof basis for the delta associative-memory lemma used in the design theorems. |

## Domains map

| Domain | Items |
|---|---|
| Loop transformers | R-02, R-12 (Track B) |
| Traditional transformers | R-03 |
| Quantization (Track A) | R-04, R-11, R-13 |
| Generation mechanisms | R-01, R-14 |
| CodeFusion product research | R-05, R-06, R-07, R-08 |
| Repository recovery | R-09, R-10 |
| Engine deep-dive | R-15, R-16 |
| Publication | R-17, R-18 |

## Document inventory note (snapshot era)

The snapshot index inventoried every live markdown file in the
plan record of that era (27 files then) with sizes. That inventory
is preserved as an era record in the grind-dashboard detail page
(catalog tables) and is not quoted as a current file list. Live
documentation today lives in the three component documentation
sets plus this superproject `docs/` set.

## Cross references

- Summary page: `README.md` in this folder.
- VL-JEPA deep-research record: `vl-jepa-arxiv-2512-10942.md` in
  this folder (research recorded 2026-12-18; implementation later
  and gated; zero JEPA code in engine sources at the 2026-12-29
  audit by `git grep -i jepa` over `src/` and `include/`).
- Decisions detail: `../decisions-and-rules/decision-log-detail.md`.
- Blueprint and mechanisms: `../architecture/blueprint-masterplan-detail.md`.
- Grind and defect flow: `../telemetry-and-planning/grind-dashboard-detail.md`.

## Evidence-status register (snapshot labels, per item)

| Id | Snapshot evidence label | Audit passes recorded then | Current reading rule |
|---|---|---|---|
| R-01 | Disk-verified (2026-11-12) | 2 of 3 | Era result; re-run verifiers before quoting |
| R-02 | Paper-only deep read | 1 of 3 | Browser pass still required per paper |
| R-03 | Paper-only | 1 of 3 | Refresh for later papers before use |
| R-04 | Disk-verified (implemented and measured) | 1 of 3 | Count in title is era wording; live header wins |
| R-05 | Disk-verified (registry plus gate) | 1 of 3 | Pre-rename seat set; live registry wins |
| R-06 | Disk-verified extraction | 1 of 3 | Branding gaps remain recorded gaps |
| R-07 | Disk-verified | 1 of 3 | Port shapes parked by ruling |
| R-08 | Paper-only (binary grep) | 1 of 3 | Not independently re-run; treat as archaeology |
| R-09 | Disk-verified (git history) | 1 of 3 | Archive stays reference-only |
| R-10 | Disk-verified (git log plus gate) | 1 of 3 | Era recovery record |
| R-11 | Code audit disk-verified; literature paper-only | 1 of 3 | Two research passes pending in snapshot |
| R-12 | Paper-only | 0 of 3 | World-first open gap; never call implemented |
| R-13 | Partial (measured, literature pending) | 0 of 3 | Quarantine honesty retained |
| R-14 | Paper-only, partly extracted | 0 of 3 | Appendix completion recorded later in D-49 |
| R-15 | Paper-only literature; design open | 0 of 3 | Unit is research-phase work |
| R-16 | Not started (grind task T8) | 0 of 3 | Live Inferno tree has 5 files today |
| R-17 | Not started (operator-owned) | 0 of 3 | Page counts only from live verification runs |
| R-18 | Generator plus validator era | 1 of 3 | Live line counts re-read per audit |

## Relation to later records

Three later records extend this index without rewriting it.
First, the appendix read for NCM was recorded complete in
decision D-49, closing the snapshot pending note on R-14 while
leaving integration itself incremental and gated. Second, the
VL-JEPA deep-research record in this folder (arXiv:2512.10942,
recorded 2026-12-18) sits beside R-14 and R-15 as a gated
programme: research recorded, Phase 0-6 plan written, zero JEPA
code in engine `src/` and `include/` at the 2026-12-29 audit.
Third, the Inferno breakdown (R-16) remains grind task T8: the
live `transformers/inferno/` tree holds 5 files today (bench,
format info, scheduler header and implementation, training
simulator), and the full file-by-file breakdown is still the
open deliverable, not a finished audit.

## Honesty limits of this page

Evidence labels are snapshot-era: a disk-verified label proves
what was true on its recorded date, and a paper-only label means
the claim must be re-verified before use. Design theorems in the
master plan (constant-memory attention, no context rot by
construction) are design statements with recorded verification
gates, never measured results until their gates run. Where this
page and live code disagree, live code wins.
