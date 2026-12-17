# Decisions and Rules

Summary-and-pointer page over the append-only decision log. The
canonical text is the decision log (rule files place it under
`.plan/docs/operation-clean/DECISIONS.md`; in the working tree
used for this set that folder was absent, and the identical
record set is in the local snapshot
`_archive/_draft/docs/operation-clean/DECISIONS.md`, whose
headings were read directly for this page: D-01 through D-65).
Live header comments in `types.h` already reference D-66 and
D-68, so the living log extends past the snapshot. If this page
and the log ever disagree, the log wins.

## How the log works

- Append-only. New rulings are appended with creator, date, and
  source. History is never rewritten; corrections are new entries.
- Numbers are stable and never reused or renumbered.
- Each ruling states what it changes, where it is implemented,
  and how it is verified. A decision without an implementation
  trace is a proposal, not a ruling.
- Supersession is stated in the later entry and visible in the
  earlier heading where recorded (for example the M-tier encoder
  entry is headed as superseded by its successor).
- The `AGENTS.md` rule registry mirrors decisions as `R-*` rules
  without forking their text. Hard lines (safety, no secrets, no
  fake completion, no silent checks, no test weakening, oversight)
  cannot be skipped through the skip-rule mechanism.

## Register digest (exact snapshot headings, grouped)

**Wire and ladder core, D-01 to D-14:** L/M/H pattern; `Q_1`
binary and `Q_1_K_H` pure ternary; rewire direction (layout comes
down to the name); GRP naming normalization; casing discipline;
BPW granularity grid; zero dead code and zero stubs; persistence
compatibility; M-tier encoder (superseded later); ternary tail
policy; K-variant honesty (selection by ID, never name); quality
floor through scale fitting; MX quarantine; bench honesty.

**Process, D-15 to D-23:** priority order; one task to 100
percent; execution gate; Operation Clean naming; strictness as
evidence; known traps recorded as first-class facts; Operation
Clean is not review-findings-only; ladder count resolved at 69
(historical, superseded by later expansions); live-defect story
found during ladder-count verification (clamp sites using a stale
validity predicate) — the standing cautionary tale for count
claims.

**Governance, D-24 to D-33:** workspace rename to `code/` plus
`transformers/`; effort slider belongs to Sonar with the Zenix
port parked; archive is copy-once reference-only; goal hierarchy
(main goal the entire superproject, side goal maximum at exact
1.0 BPW, FP and INT both in scope); product-name normalization;
Zenix naming cleanup; wire-magic identity; exact documentation
targets; L2 tier codec ruling; Fusion Discipline v1 (pull
request required per task, comments required, colored labels,
collaboration honesty).

**K-shift expansion, D-34 to D-54:** ExoSpanFormats 5-bit family;
Gate-Lift lifecycle for the MX overhaul; K-shift suffix alphabet;
0.75 joins the grid; MX full grid under the Mixture of Extensives
name; native FP8 variants; 1.75 as the mixed target; Staircase
Contract; dominance bar with device classes and zone baselines;
hybrid edge-seeking allocator; sparse-outlier channel; `.quant`
SHA-256 tag; reserved prefix; permanent research-open ledger;
Mixture of Extensives naming as ARCH-MoE-V2; NCM Appendix F read
complete; Grill Design Track opens; hybrid-by-default principle;
F-prefix then F#T# naming; universal dominance mandate.

**Later programme, D-55 to D-65:** session full-report rule with
numbered registry; T-KS reconciliation; honestly-complete
completion semantics (stop only for genuine high or critical hard
blockers, named with evidence); LOC-expansion quality rule;
ladder-completeness specification (MX on every base in both
plain and grouped flavors plus mixed, target recorded then as
153; the live header now reads 156 through later decisions);
future G-SHIFT and MX-SHIFT waves; quality iteration floor and
monotonicity; Sunforge genuine native low-bit pre-training;
`.qckpt` checkpoint format; open ruling on the staircase
adjacent-pair bar; Sunforge flagship scope declared.

## Interpretation rules for writers

1. Quote decision numbers with live status: live, superseded, or
   open. The 69-count and the superseded encoder are the canonical
   examples of why status travels with the number.
2. New rulings append to the log. This page is repaired afterward
   by summary, never edited into being the log.
3. Operator placements for this documentation programme (exact
   component folder names; Inferno under backends and kernels; no
   publication build material in documentation sets) are stated
   here as applying rulings and repeated at each point of use.

## Detailed annex: citation protocol for decision numbers

| Citation form | Required accompaniment |
|---|---|
| "D-22 resolved the count at 69" | Status note: superseded by later ladder expansions; live count in header |
| "D-09 encoder" | Status note: superseded by its successor ruling |
| "D-41 staircase bar" | Status note: adjacent-pair threshold later ruled open (D-64) |
| "D-59 target 153" | Status note: live header progression beyond the target |
| Any D-66/D-68 reference | Live log presence checked first; snapshot ends at D-65 |

## Supersession chain examples (snapshot-verifiable)

1. Ladder count: 69 (D-22 era), then expansion decisions through
   the K-shift wave, the completeness target (D-59), and header
   progression comments referencing still-later decisions.
2. M-tier encoder: original ruling explicitly headed as
   superseded by the L2 tier-codec ruling.
3. Naming: F-prefix pattern amended by the F#T# naming ruling.
4. Quality mechanism below 2 BPW: post-training framing amended
   by the native low-bit pre-training ruling (D-62), with the
   checkpoint format following (D-63).

## Skip-rule discipline restated

- `/skip-rule` with numbers skips exactly those numbered rules
  for the task; nothing is skipped by default.
- Hard lines cannot be skipped: safety ordering, maker and
  authority order, identity honesty, no secrets, no fake
  completion, no silent checks, no test weakening, oversight.
- A skip is recorded where the work is reported, with the rule
  numbers named.

## Cross-reference closure (expanded)

Log mechanics: this page. Registry mirror: root `AGENTS.md` rule
sections plus `docs/AGENTS_RULES_INDEX.md`. Application points:
`../contributing/README.md`, `../telemetry-and-planning/README.md`,
`../decisions-and-rules/README.md`.

## Detailed annex 2: citation audit

| Citation check | Pass condition |
|---|---|
| Status travels with number | Live/superseded/open stated |
| Snapshot era labeled | D-65 boundary stated where relevant |
| Live-only decisions | Presence checked in live log first |
| Hard lines intact | No skip applied to non-skippable rules |
| Summary repaired | This page updated after log appends |

## Cross-reference closure (annex 2)

Log mechanics: this page. Registry mirror: root `AGENTS.md`.
Index: `docs/AGENTS_RULES_INDEX.md`. Application:
`../contributing/README.md`. Telemetry:
`../telemetry-and-planning/README.md`.
