# Research and Theorems

Every format decision in Fusion cites a source: a paper, a
measurement, or a proof. This page is the final index, built from
the actual `RESEARCH-INDEX.md` headings in the reference snapshot
(R-01 through R-18, read directly) plus the six external anchors
recorded in the superproject `README.md`. The living register is
the plan-record research index; this page summarizes with
provenance and never replaces it.

## Internal register (exact snapshot headings)

Section A, completed and audit-ready:

| ID | Item |
|---|---|
| R-01 | Master plan loop, Steps 1–6 (Transformers-Fusion architecture plan) |
| R-02 | Loop Transformers research (design-note sections) |
| R-03 | Traditional Transformers baseline (companion section) |
| R-04 | Traditional Quantization / Track A — the 69-format ladder *(historical state title; live count is now 156 in `types.h`)* |
| R-05 | CodeFusion per-part research (64 sections, the product research record) |
| R-06 | Reverse-engineering research (the seven seats) |
| R-07 | Effort slider reverse-engineering (DSH plugin) |
| R-08 | Claude Code effort-slider archaeology |
| R-09 | Deleted-docs recovery (the 2026-10-07 purge) |
| R-10 | Workspace rename and superproject git recovery (2026-11-12) |

Section B, in progress or pending (operator-owned or queued):

| ID | Item | Standing honesty note |
|---|---|---|
| R-11 | INT × FP programme — active | Both families in scope |
| R-12 | Loop Quantization (Track B) — never implemented anywhere | Flagship open gap; published numbers sit near 4 BPW |
| R-13 | Mix Quantization | MX family quarantined in the ladder |
| R-14 | NCM — Next-Concept Modeling (arXiv 2610.14162) | Appendix reading tracked in later decisions |
| R-15 | EAIN (Enhanced Artificial Intelligence Neurons) | Design open |
| R-16 | Inferno (kernel + training engine) | Category here: backends and kernels |
| R-17 | Publishable research report (PDF + DOCX, 512 pages) | Programme goal; build material excluded from doc sets |
| R-18 | The three project READMEs (publishable depth) | Exact-target programme |

The index also carries an audit-how-to section, a document
inventory section (snapshot-era count: 27 markdown files), and an
audit protocol section. Audit rule in substance: an item is
audit-ready only with claim, evidence, and a reproducible check.

## External anchors (verified summaries in the root README)

| Anchor | Contribution |
|---|---|
| NCM (arXiv 2610.14162) | Multiscale discrete-code generation; hierarchy framing for the merger track |
| LoopQ (arXiv 2605.16343) | Why looped models are PTQ-sensitive (distribution shift, state reuse, recursive error) and the loop-aware calibration answer |
| LoopQuant (arXiv 2610.16368) | Cross-loop canonicalization, precision allocation, and task calibration for looped transformers |
| Feedback exposure (arXiv 2609.30820) | Two failure modes any loop design must answer: protect the loop-entry adapter; accumulate Hessian statistics across recurrence steps |
| Microscaling (arXiv 2310.10537) | Shared-exponent family, quarantined here after measurement |
| DeltaNet (arXiv 2406.06484) | Delta-rule linear attention; proof basis for the delta associative lemma |
| VL-JEPA (arXiv 2512.10942) | Vision-language JEPA: predicts continuous target-text embeddings instead of autoregressive tokens; selective decoding; deep record in [`vl-jepa-arxiv-2512-10942.md`](vl-jepa-arxiv-2512-10942.md) |

Before quoting any external number in new work, re-resolve the
source live. Headline summaries are the verified record's
summaries, not a substitute for the papers.

## Mathematics (checkable, not prose)

- The 256-weight budget proof, tier arithmetic, ternary packing
  counting, and scale fitting: `../formats-and-ladder/README.md`.
- GPTQ on looped models: one-step calibration blindness and the
  accumulation obligations any Track B design must meet.

## Theorems

1. **Constant-memory theorems.** State memory independent of
   sequence length versus linear KV growth; no context rot by
   construction (no positional softmax dilution; delta associative
   recall bounded independently of length). Design theorems with
   named verification gates (needle sweeps, memory flatness):
   design is not measured result, and the distinction is kept.
2. **Wire-identity theorems.** Bounded, fail-closed checkpoint
   parsing (per-magic header gates) and three-source identity
   agreement (registry, manifest, decision log). These are
   implementation-verified, with the registry, the model manifest
   record, and the decision log as sources and registered tests
   as guards.

## Provenance note

Internal-register headings were read directly from the snapshot
research index during this pass (24 heading matches). Where the
snapshot and live code disagree (for example the 69-format title
against the live 156 count), both are stated and live code wins.

## Detailed annex: audit protocol applied to research items

| Audit step | Evidence required before "done" language |
|---|---|
| Claim extraction | Exact claim sentence from the item record |
| Source resolution | Live paper/record read, not a summary of a summary |
| Measurement | Command and observed output, dated |
| Code trace | File and line anchors into the live tree |
| Negative scope | What was explicitly NOT implemented, named |
| Era statement | Date and tree state the evidence belongs to |

## Open-item handling rules

1. Open items (loop quantization, mix quantization maturation,
   EAIN design, publishable-report completion) are described as
   open with owners and next evidence defined.
2. Closed items keep their evidence links; closure is not a
   license to delete the trail.
3. Research-open topics stay on the ledger permanently where the
   decision record so rules; absence of new research is stated,
   not papered over with recycled prose.
4. External numbers are re-resolved live before reuse in any new
   document, pull request, or decision entry.

## Theorem-claim discipline

| Claim kind | Permitted wording |
|---|---|
| Design theorem with gates | "Design theorem; verification gates are ..." |
| Measured result | Numbers plus run provenance, dated |
| Implementation-verified identity | Test names plus registry/manifest/log anchors |
| Quarantined family performance | Quarantine stated in the same sentence |

## Recorded programme: VL-JEPA (arXiv:2512.10942)

Full deep-research documentation:
[`vl-jepa-arxiv-2512-10942.md`](vl-jepa-arxiv-2512-10942.md).
Status: research recorded 2026-12-18; implementation later, gated
by the plan's Phase 0-6 sequence (contract reproduction first, no
parity claims from workstation-scale runs). Headline paper results
as printed there: controlled-comparison advantage for embedding
prediction over token prediction at matched data; selective
decoding at about 2.85x fewer decode operations at similar
quality; unified classification, retrieval, and discriminative
VQA from one embedding space at 1.6B parameters.

## Cross-reference closure

Formats mathematics: `../formats-and-ladder/README.md`.
Decisions: `../decisions-and-rules/README.md`. Snake-case system
records: engine category pages under `transformers/docs/`.
Snapshot index: `_archive/_draft/RESEARCH-INDEX.md` (provenance).

## Detailed annex 2: register-maintenance rules

1. New research items enter the register with audit protocol.
2. Closed items keep evidence links permanently.
3. Open items state owner and next evidence explicitly.
4. Snapshot headings are quoted with snapshot provenance.
5. Live-code disagreements are stated beside the item.
6. External numbers are re-resolved before reuse, every time.

## Detailed annex 3: plan-record content, arranged in place

The plan-record contents that this documentation set summarizes
are arranged as follows. Every item below resolves to an existing
page in this set; no reader is sent to an absent tree.

| Plan-record content (role) | Arranged at (in-repository home) |
|---|---|
| Blueprint and draft records | `../architecture/README.md` (topology and boundaries) |
| Master plan and completion loop | `../architecture/README.md` (context-recovery contract) |
| Research index (R-01 onward) | Sections A and B of this page |
| Decision log (D-01 onward) | `../decisions-and-rules/README.md` |
| Ladder contract | `../formats-and-ladder/README.md` plus live `types.h` |
| Operation-clean plan and working-tree records | `../telemetry-and-planning/README.md` |
| Review master plan and defect register | `../telemetry-and-planning/README.md` (defect flow) |
| Grind queue and dashboard records | `../telemetry-and-planning/README.md` (instruments) |
| VL-JEPA research (arXiv:2512.10942) | `vl-jepa-arxiv-2512-10942.md` in this folder |
| Theorem records | Theorems section of this page |

## Cross-reference closure (annex 2)

Mathematics: `../formats-and-ladder/README.md`. Decisions:
`../decisions-and-rules/README.md`. Snapshot index:
`_archive/_draft/RESEARCH-INDEX.md` (provenance).
