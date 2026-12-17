# Reference

Quick-reference material for the whole superproject: glossary
terms used across all three documentation sets, file-format
identities, and the live-count anchors used in this set. Meanings
are fixed here; depth lives in the linked topic pages.

## Glossary

| Term | Meaning |
|---|---|
| BPW | Bits per weight: the wire cost of one weight. Contract: name BPW equals wire BPW exactly, on the `.0/.25/.50/.75` grid |
| Ladder | Ordered wire-format set from `Q_1` upward; registry `transformers/include/quant/types.h`; live `FORMAT_COUNT = 156` (older 69/138 prose is dated state) |
| Base, M, H tiers | Family at base BPW / base + 0.25 (refinement byte per 32 weights) / base + 0.50, exact byte arithmetic |
| GRP | Grouped formats (`Q_G_...`); group state lives in K tiers; at exact `.00` the grouped base is the plain base layout (budget proof) |
| MX | Microscaling formats (per-block shared exponent); quarantined: kept and marked, excluded from dominance claims, never silently deleted |
| MX-HA | Hybrid edge-seeking adaptive allocator for the MX overhaul (decision family D-35/D-43) |
| K-shift | Ladder-expansion programme: suffix alphabet `_0`, `K_L`, `K_M`, `K_H`; grid gains `.75`; naming families amended over time (D-34 onward) |
| ExoSpan | Five-bit completion family (D-34) |
| Gate-Lift | MX overhaul lifecycle states for in-place rollout (D-35) |
| Staircase / staircheck | Monotonicity contract: every +0.25 step measurable (`staircheck.cpp`); adjacent-pair quality bar ruled open later (D-41, D-64) |
| Dominance bar | Beat zone baselines across device classes; quarantined formats excluded from claims (D-42, D-53) |
| Codec | Encode/decode machinery for ladder formats, `transformers/src/codec/` (22 files) |
| Wire validity | `kFormatValid` table plus `wire_format_valid()` predicate are the only validity path at clamp sites (persistence lesson, D-08/D-23) |
| Seat | One folder under `code/windows/`, registered in `code/arch/windows.json`; every alias resolves to exactly one seat |
| Registry | `code/arch/windows.json`: single source of truth for seats, aliases, ladder assignment |
| Payload | Bundles under `code/payloads/` in ten categories; `skills/` listing exceeds 120 entries (no total asserted) |
| Inferno | Kernel-and-training engine (`transformers/inferno/`, five files; headers `inferno*.h`); categorized under backends and kernels, not training |
| Sunforge | Genuine native low-bit pre-training from initialization (D-62); flagship scope declared (D-65) |
| `.qckpt` bridge | `qckpt_optimizer_bridge.cpp`: checkpoint-to-optimizer seam preserving native low-bit state |
| Dashboard | Generated live-state instrument; regenerated, never hand-edited (presence-checked per checkout) |
| Grind tree | Ordered task queue run one-to-completion before the next starts |
| Context-recovery contract | Read dashboard, then grind tree, then decision log, then master-plan reminder, in that order |
| Operation Clean | Programme name (D-18) for the strict execution regime; not review-findings-only (D-21) |
| Fusion Discipline v1 | D-33: pull request per task, branch first, comments required, colored labels, explicit authority |
| Honestly-complete | D-57: complete means finished and verified; stop only for genuine high/critical hard blockers named with evidence |

## File-format identities

| File | Role | Guards |
|---|---|---|
| `.quant` | Quantized weight blocks in ladder formats; SHA-256 tag recorded (D-45) | `test_quant_wire`, `test_quant_sha256_tag`, `test_fuzz_codec` |
| `.idx` | Checkpoint index; magic `Transformers-FusionIDX` (22 bytes) plus legacy `TransCenderIDX` (15 bytes) read-only; `SolIDX` is model-manifest-only (D-30) | `test_sha256_corrupt`, bounded-read regressions |
| `.qckpt` | Training checkpoint preserving native low-bit state; own magic plus SHA-256 trailer with generation semantics (D-63) | `test_qckpt` |

## Live-count anchors (final pass, re-read before quoting)

| Anchor | Value |
|---|---|
| `FORMAT_COUNT` | 156 (`types.h`) |
| `include/quant/` entries | 165 |
| `src/codec/` files | 22 |
| `src/kernel/` files | 11 |
| `src/backend/` entries | 22 (15 GPU target families) |
| `src/math/` files | 6 |
| `src/model/` entries | 34 |
| `src/inference/` files | 14 |
| `src/trainer/` files | 29 |
| `tests/` entries | 150 (registered subset per CMake) |
| `transformers/tools/` entries | 30 |
| `code/payloads/` categories | 10; `skills/` past 120 entries (truncated) |
| `code/scripts/rebrand/` files | 12 |
| Decision log (snapshot) | D-01 through D-65 headings; live log extends beyond (D-66/D-68 referenced by live header comments) |

## Topic index

| Topic | Page |
|---|---|
| Formats and BPW arithmetic | `../formats-and-ladder/README.md` |
| Training and checkpoints | `../training/README.md` |
| Backends, kernels, Inferno | `../backend-and-kernels/README.md` |
| Inference and serving | `../inference-and-serving/README.md` |
| Decisions and rules | `../decisions-and-rules/README.md` |
| Telemetry instruments | `../telemetry-and-planning/README.md` |
| Contributing | `../contributing/README.md` |

## Detailed annex: term disambiguation table

| Pair that gets confused | Distinction |
|---|---|
| Base tier vs grouped base at `.00` | Grouped `.00` is the plain layout (budget proof); tiers carry the grouping |
| Engine `.idx` vs model manifest (`SolIDX`) | Engine index magic vs reserved model envelope; reader must reject the latter as engine magic |
| Seat vs utility tree (merger) | Seat is the registered entry; root tree is the utility itself |
| Training vs Inferno | Trainers consume substrate; Inferno is substrate (backends/kernels) |
| Design theorem vs measured result | Constant-memory theorems carry verification gates; gates are not results |
| Dashboard vs grind tree | Dashboard is generated state; grind tree is hand-kept order |
| Registry vs launcher cards | Registry is authored truth; cards are presentation |
| Snapshot record vs live record | Snapshot is provenance; live tree and regenerated instruments win |

## Identity quick-check list

- [ ] Format name BPW equals wire BPW for the format in question.
- [ ] Validity goes through `kFormatValid` / `wire_format_valid()`.
- [ ] `.idx` magic is one of the two engine magics, sized correctly.
- [ ] `SolIDX` appears only as manifest-reserved, never as engine magic.
- [ ] `.qckpt` claims cite the D-63 record layout, not analogy.
- [ ] Inferno cited under backends/kernels in every citing page.

## Count-anchor usage rules

1. Every anchor above was read live during the final pass.
2. Re-read before quoting in any later change; listings move.
3. Truncated listings (payload skills past 120) license floor
   statements only ("past 120"), never totals.
4. Dated snapshot counts (decision log through D-65 in the
   snapshot; live header references beyond it) are labeled with
   their era wherever quoted.

## Cross-reference closure (expanded)

Formats: `../formats-and-ladder/README.md`. Training:
`../training/README.md`. Substrate: `../backend-and-kernels/README.md`.
Inference: `../inference-and-serving/README.md`. Decisions:
`../decisions-and-rules/README.md`. Telemetry:
`../telemetry-and-planning/README.md`. Contributing:
`../contributing/README.md`.

## Detailed annex 2: glossary maintenance rules

1. New terms enter here only when used by two or more pages.
2. Definitions stay one sentence; depth lives in topic pages.
3. Disambiguation pairs are added when confusion is observed.
4. Count anchors are re-read live before any republication.
5. Retired spellings are labeled retired, never deleted silently
   where history readers need to recognize them.

## Cross-reference closure (annex 2)

Formats: `../formats-and-ladder/README.md`. Training:
`../training/README.md`. Substrate:
`../backend-and-kernels/README.md`. Inference:
`../inference-and-serving/README.md`. Decisions:
`../decisions-and-rules/README.md`. Telemetry:
`../telemetry-and-planning/README.md`. Contributing:
`../contributing/README.md`.
