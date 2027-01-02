# Blueprint and Master Plan Detail

Provenance: distilled in English on 2026-12-29 from the operator
snapshot mirror files `BLUEPRINT.md` (120 lines), `PLAN.md`
(195 lines, the master-plan completion loop), and the master plan
file `pasted-content-id-43ed-ye-aur-melodic-puddle.md` (3,213
lines in the snapshot). This page distills mechanisms faithfully;
it is not a verbatim dump. Snapshot-era values (69-format ladder,
seat counts of that era, dated verifier results) keep era labels,
and live code always wins: the ladder today holds 156 formats
(`FORMAT_COUNT` in `transformers/include/quant/types.h`), the
launcher has nine seat folders under `code/windows/`, and pins at
the 2026-12-29 audit are transformers `52f52a5c` and code
`3213e9dc7`. Summary page: `README.md` in this folder.

## Goal line (standing direction, from the blueprint)

- Main goal: the entire Fusion superproject, every domain, seat,
  and track complete. Quantization is one track, not the project.
- Side goal: maximum quality at exact 1.0 BPW. The implemented
  1.5 BPW path is a stepping stone; older 1.5 BPW statements
  remain implemented-state facts.
- Both floating-point and integer format families are in scope.
- Loop quantization has never been implemented for any model
  anywhere; Track B would be the first implementation.

## Project map (blueprint, with live corrections)

| Component | Blueprint-era record | Live correction (2026-12-29) |
|---|---|---|
| Superproject | One git repository pinning two submodules | Unchanged; `.gitmodules` is the source of truth |
| Master plan | Snapshot long-form plan, completion loop Steps 1-6 recorded complete in that era | Summarized here; mechanisms below distilled with era labels |
| Decision log | Append-only rulings (49 headings recorded in the blueprint era) | Snapshot mirror reaches D-65; detail page in `../decisions-and-rules/` |
| Ladder contract | 69 formats implemented then; design target 137 in the K-shift design | 156 live formats today (`types.h`); 69 and 137 are era values |
| Telemetry | Dashboard regenerated after every step | Mirrored in `../telemetry-and-planning/grind-dashboard-detail.md` |
| Grind queue | T1-T9 in the blueprint era, later extended to T15 plus waves | See the grind-dashboard detail page |
| Archive | 288 recovered deleted documents, reference-only | Unchanged discipline (D-26); live summaries under `docs/` |
| Engine | C++20 quantization engine with Inferno | Live counts in the root README fact ledger |
| Launcher | Seven registry parts in that era | Nine seat folders live (`code/windows/`); seven registry parts plus two utility trees |

## Domain pipeline (the grind loop)

Every domain follows the same pipeline: research (in-app browser,
operator supplies content if a source will not open), written
design note, implementation with tests in the owning submodule,
five to ten distinct security audits (memory safety, wire format,
generation paths, Inferno paths), fix everything found, verify
with all verifiers plus the launcher gate, then complete with a
full breakdown compared against the origin requirement.

Binding rules of engagement in the snapshot: one task to 100
percent before the next; dashboard after every step; never weaken
a test; every done claim carries command, output, and file
location; fix any bug found even outside current ownership.

## Master-plan completion loop (PLAN.md Steps 1-6)

| Step | Work | Acceptance check (snapshot) |
|---|---|---|
| 1 | Uncovered-source coverage audit: every heading of the Inferno spec and four sibling sources mapped to a master-plan section or recorded missing | Zero unmapped headings and zero unmapped open questions; the 60-versus-69 format conflict resolved with evidence in that era |
| 2 | Known-answer-test (attention-site) inventory completed from a disk scan, not from plan claims | Script list and plan list match exactly; every site carries file and line |
| 3 | Line-anchor cleanup: every file-and-line citation verified live | Zero broken anchors; every drift fixed or explicitly marked stale |
| 4 | Remaining tree audits: server, GLE, telemetry, Inferno, scripts, tests, sibling project | Every path has an entry with grep evidence or a site list |
| 5 | Close open Phase-0 gates: depth-axis variant, gate-in-quant-test-set, loop-count default, residual interface, KV-cache policy | Each decision recorded with deciding evidence and a resolved date |
| 6 | Final verification and report: contiguity, corruption markers, live identifier re-resolution, Phase-0 answers | All checks printed green in that era; dated audit-trail entry; one progress line per step |

Standing rules of that loop: backup before every master-plan
edit; check scripts kept re-runnable in the scratch tree; report
evidence and ask before the next step; the closing section must
never contradict the body; no implementation code touched (the
loop was research and planning only).

Critique-pass lessons recorded in the snapshot: add the backup
rule and the script-location rule up front; verify load-bearing
claims by grep before writing them (for example that the Inferno
spec was absent from the plan); keep scratch cleanup out of scope.

## Mechanisms registry (master plan distilled)

### Loop taxonomy

| Loop shape | Meaning |
|---|---|
| Model-loop | The whole stack repeats |
| Block-loop | A middle segment repeats with injection |
| Layer-loop | Each layer recurs before the next layer |

Looping and loop quantization are different subjects: looping
changes depth at fixed parameter count; loop quantization is the
unsolved problem of quantizing a looped model, where the
non-residual loop-entry adapter fails first and calibration must
accumulate across recurrence steps (feedback-exposure evidence,
arXiv 2609.30820). Track B obligations follow directly: protect
the loop-entry path with an identity path, and accumulate
calibration statistics across all loop steps.

### G and S (attention core)

| Element | Role |
|---|---|
| `S` | A compact, indexable, never-discarded representation backed by the `.idx` index, so history is addressed rather than evicted; window cost lives in `S`, not in a dense attention matrix |
| `G` | A gate that selects a small subset of keys from `S` with length-invariant normalization, linear in sequence length in the common case |
| `G(GS)` candidates | Rectified or unnormalized gating (Softpick lineage), index-selected gating with `log m` normalization over the selected subset, and related forms; each trades strict-superset behavior against length invariance differently |

Recorded theory results the design must answer: the
lost-in-the-middle U-curve is present at initialization and is a
geometric property of causal softmax attention (adjacency and
depth worsen it superlinearly), so removing positional encodings
does not fix it; an architecture change can avoid it. Design
theorems (constant state memory, no context rot by construction)
are labeled design theorems everywhere, with needle and
memory-residency gates recorded as their verification bar; none
is quoted as a measured result.

### Context rot and lost-in-the-middle

Context rot is recall degradation as total length grows: softmax
mass on a needle token falls toward zero as the window grows, so
middle-of-context retrieval collapses. Its positional form is the
lost-in-the-middle U-curve. The recorded counter-design is the
G/S pair above plus the constant-memory attention line, with
window doubling (4M to 8M to 16M tokens) carried by indexed
history rather than dense attention.

### NCM (Next-Concept Modeling, arXiv 2610.14162)

A multiscale residual VQ-VAE encodes text into a hierarchy of
discrete codes; a transformer generator predicts one level at a
time, all codes within a level in parallel, conditioned on
earlier levels. It changes what is predicted and in what order;
it does not replace the transformer. Reported speedups (31x on
XSum, 21x on LM1B, 10x on OpenWebText) are against a diffusion
baseline, a caveat the record states explicitly. Published
checkpoints are task-specific (XSUM, WMT14 De-En, Sudoku,
TinyStories, LM1B; OpenWebText pending); there is no
general-purpose NCM chat assistant, so engine integration is the
project own work, by the incremental path first (tokenizer plus
generator trained over the Fusion attention core) and fusion
later. Composition order recorded: engine first, then NCM for
generation shape, then DSpine for the remaining autoregressive
and loop steps.

### DSpine (Adjacent Causal Injection, arXiv 2609.36173)

Speculative decoding that accelerates the autoregressive token
loop losslessly. Measured insights: early positions form
recoverable predictions in shallow layers, and accurate
adjacent-predecessor features help successors more when injected
earlier. Mechanism: a unified transfer space built from the
target head, gated adjacent injection after every layer using
only the immediate predecessor feature (layer-shared gates and
message maps, per-layer writes, block-causal attention), a
transition cache over top-K candidates with last-write
refinement, and layer-wise embedding-direction supervision
(full-vocabulary supervision at intermediate layers measured
worse than none in the paper ablation). Training recipe recorded
in the snapshot: 5-layer drafter, block 16, about 33M injection
parameters, frozen target embeddings and head.

### EIN (Enhanced Intelligence Neurons)

The neuron programme: one digital unit holding a fast working
state and a persistent state, updating continuously and
consolidating permanently important experience. Literature basis
recorded per capability:

| Capability | Literature basis (recorded) |
|---|---|
| Liquid time constant in the unit | Liquid time-constant networks and coupled variants |
| Neuromodulated plasticity | Backpropamine line: neuromodulated plasticity trained by gradient descent |
| Two compartments (soma plus dendrite) | TC-LIF lineage and brain-state compartment work |
| Spiking with backprop | Surrogate-gradient SNN line including SLTT and surrogate-free online training |
| Permanent consolidation | Already in-tree primitive: ECC with per-parameter Fisher importance in `continual_engine.h`, guarded by `test_continual_anticollapse` |
| Local credit assignment | Three-factor local-plasticity rules with eligibility traces |

Honest ceiling: temporal computation in naive recurrent training
can be largely gradient-irrelevant, so spikes alone are not the
bet; the recorded bet is liquid time constants for expressivity
and neuromodulated plasticity for what learns when, reported
only where measured. Three parallel continual-learning stacks
exist in-tree and consolidation was explicitly rejected by
operator ruling; which stack EIN sits on stays an open design
decision.

### Adaptive routing (hybrid, not a static split)

The recorded architecture is hybrid adaptive routing: every
layer can run in traditional mode and also work in loop mode,
with a learned gate (or post-hoc confidence readout, which the
literature shows can match learned gates) deciding depth per
token, so the hardest work gets loop reasoning and cheap work
stays cheap. Hard constraint recorded: research completes before
any routing or G/S implementation. Anchors and lines for this
mechanism sit in the master plan sections on adaptive routing
and consolidated loop research.

### K-shift and Mixture of Extensives (2026-11-29 design session)

Operator-designed ladder expansion recorded in decisions D-34 to
D-54: a 5-bit completion family, MX overhaul in place through a
LOCKED-GATED-LIVE lifecycle to a full mixed grid, suffix alphabet
{_0, K_L, K_M, K_H} on a `.0/.25/.50/.75` grid, native FP8
variants, the 1.75 mixed target, a staircase contract, a
dominance bar over five device classes, a four-stage hybrid
allocator, a sparse-outlier channel design note, a `.quant`
SHA-256 tag, and the Mixture of Extensives naming (ARCH-MoE-V2)
with a parallel Grill design track. Implementation wave
T-KS1 to T-KS8 was recorded pending in that snapshot, with the
ladder-record amendment last, only after code lands. Live code
today (156 formats, id slots 195) is the result of that wave and
later decisions D-59 to D-68; era totals (137, then 153) are
history, not current counts.

## Context-recovery contract (one-shot handoff)

Read in order: live state (dashboard or this detail page), grind
queue, decision log detail, then the goal line at the head of
this page. Regenerate or re-read live counts first if anything
looks stale; a reader who skips the order tends to re-litigate
closed decisions or re-open finished tasks.

## Parked items (snapshot rulings)

| Item | Ruling |
|---|---|
| Sonar effort-slider integration and Zenix port | Parked until the operator un-parks them (D-25) |
| Push order for component work in that era | Awaited operator order in the blueprint era; check live git state before quoting |

## Cross references

- Summary page: `README.md` in this folder.
- Decisions detail: `../decisions-and-rules/decision-log-detail.md`.
- Research detail: `../research-and-theorems/research-index-detail.md`.
- Grind and dashboard detail: `../telemetry-and-planning/grind-dashboard-detail.md`.
- Theorem statements as mathematics: `../research-and-theorems/README.md`.

## Honesty limits of this page

Mechanisms above are distilled design records. Where the snapshot
marks a claim paper-only, open-design, or pending, this page keeps
that label; where live code has since landed (ladder growth,
`.qckpt` persistence, trainer families), the live tree wins and
the snapshot wording is era history. No design theorem, research
result, or planned wave on this page is presented as a measured
outcome.
