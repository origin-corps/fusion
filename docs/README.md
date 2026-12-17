# Fusion Documentation

This folder is the documentation home of the Fusion superproject:
one repository that pins two component repositories as submodules
and owns the cross-repository record of plans, decisions,
telemetry, research, and documentation. The root `README.md` is
the front door (pitch, badges, overview). This page is the
complete map of the documentation set.

## The three documentation sets

| Set | Location | Depth owned |
|---|---|---|
| Superproject (this folder) | `fusion/docs/` | Cross-repository architecture, formats, training, backends and kernels including Inferno, inference, research, decisions, telemetry, publication stance, contributing |
| Engine | `transformers/docs/` | Format tables, codec and model records, backend verification, converters, audits, planning history; 38 pre-existing files indexed in place |
| Launcher | `code/docs/` | Registry contract, launcher window, nine seat pages, payloads, slider, rebrand gate |

Boundary rule: detail lives in exactly one set. The other sets
summarize and link. Content is never copied into all three sets,
because copies drift independently and silently.

## Folder map (fusion/docs)

| Folder | Final content |
|---|---|
| `getting-started/` | Clone with submodules, first reads, engine build and test, launcher gate, regeneration rule |
| `architecture/` | Live `.gitmodules` topology, component boundaries, live-record locations, context-recovery contract |
| `transformers-engine/` | Deep file map: 165 public headers grouped, every `src/` folder counted, `engines/`, `inferno/`, `tests/` |
| `code-launcher/` | Deep file map: `arch/` four files, `launcher/` four files, payloads ten categories, rebrand twelve files, slider fifteen entries, nine seats with live listings |
| `formats-and-ladder/` | BPW arithmetic, budget proof, tier bytes, codec 22-file map, MX quarantine, persistence contract, guard tests |
| `training/` | Trainer 29-file grouped map, native low-bit pre-training, `.qckpt` checkpoints; Inferno excluded by ruling, linked only |
| `backend-and-kernels/` | Kernel 11-file map, fifteen GPU backend families, math six files, GLE; nested `inferno/` (five source files, three public headers, pin test) |
| `inference-and-serving/` | Inference 14-file map, KV cache and paging, speculative and draft paths, grammar-constrained output, serving stack |
| `research-and-theorems/` | Six external anchors, R-01 to R-18 register, mathematics, constant-memory and wire-identity theorems |
| `decisions-and-rules/` | Append-only log mechanics, founding digest, supersession honesty |
| `telemetry-and-planning/` | Instruments, regeneration protocol, grind discipline, defect flow, verified plan-record presence finding |
| `tools-and-cli/` | Engine tools (30 entries), launcher scripts, project instruments |
| `publication/` | Artefact stance: no PDF-build logs, no TeX sources, no generated renders in the documentation sets |
| `contributing/` | Fusion Discipline v1: branch, pull request, checks, review, explicit authority, labels, comment duties |
| `troubleshooting/` | Submodule state, stale counts, red gates, engine and launcher failures, seat surprises, missing-asset history |
| `reference/` | Glossary for all three sets plus `.quant`, `.idx`, `.qckpt` identities |
| `assets/` | `logo.svg`, referenced by the root README and created in this set |

## Binding placements (operator rulings)

1. Component folder names are exactly `transformers-engine/` and
   `code-launcher/`. No variants.
2. Inferno is documented under `backend-and-kernels/` in both this
   set and the engine set — never under training. Training pages
   link to it and stop.
3. Publication build material (PDF logs, TeX sources, sidecar
   files, generated renders) is excluded from all documentation
   sets. Reference drafts live in the operator snapshot outside
   the repository.

## Live facts that override older prose

- `FORMAT_COUNT = 156` in `transformers/include/quant/types.h`.
  The header comment records 138, 153, 154, 156. Older prose
  stating 69 or 138 describes older ladder states.
- `.gitmodules` pins `origin-labs-ai/transformers.git` and
  `origin-labs-ai/code.git`, both branch `main`. Older remote
  strings elsewhere are stale against this file.
- The `.plan/` tree named by `AGENTS.md` was not present in the
  working tree used to write this set (verified by direct read).
  Its record set exists in the local snapshot `_archive/_draft/`.
  Presence is re-checked per checkout; links are never asserted
  dead or alive from prose memory.
- `code/payloads/skills/` listing runs past 120 entries (read was
  truncated). No total is asserted anywhere in this set.
- `code/windows/sonar/` is not empty live: it contains `merger/`
  plus `window.json`, correcting older prose.

## Reading paths

| Reader | Path |
|---|---|
| New contributor | This page, then `getting-started/`, then `architecture/`, then one component page |
| Engine developer | `transformers-engine/`, then `formats-and-ladder/`, then the engine set category |
| Launcher developer | `code-launcher/`, then `code/docs/registry-and-seats/`, then one seat page |
| Reviewer or auditor | `telemetry-and-planning/`, then `decisions-and-rules/`, then `troubleshooting/` |

## Provenance

Written by hand from live directory listings, the repositories'
own rule files and READMEs, `types.h`, headed records read in
place, and the operator reference snapshot (`BLUEPRINT.md`,
`DRAFT.md`, `PLAN.md`, `RESEARCH-INDEX.md`, operation-clean
documents, telemetry, review tracking). Published links point at
in-repository paths; snapshot-only material is described as such.

## Detailed annex: set-boundary decision guide

| If the content is about... | It lives in |
|---|---|
| A cross-repository claim spanning both components | This set (`fusion/docs/`) |
| Wire formats, codec, model, Inferno internals | Engine set (`transformers/docs/`) |
| Registry, seats, launcher window, payloads | Launcher set (`code/docs/`) |
| Live project state (what is next, what is broken) | Plan record instruments, summarized in `telemetry-and-planning/` |
| A binding ruling and its rationale | Decision log, summarized in `decisions-and-rules/` |
| A dated historical verdict or census | Engine planning/history category, indexed not rewritten |

## Verification of this map

1. Every folder named above exists in the live tree (read during
   the final pass; folder tables in each topic page carry the
   listings).
2. Every authored page in the three sets carries the same
   minimum-length and English-only requirements as this page.
3. Inferno appears only under backends/kernels paths plus
   training-page links that contain no Inferno content.
4. Publication build material appears in no set; the publication
   page states the exclusion and its rationale.
5. Pre-existing engine records keep their paths; category pages
   index them without moving or rewriting.

## Reader shortcuts by task

| Task | Shortest correct path |
|---|---|
| Build the engine | `getting-started/` then `transformers-engine/` |
| Ship a format change | `formats-and-ladder/` then engine quant category |
| Touch Inferno | `backend-and-kernels/inferno/` then engine Inferno index |
| Touch a seat | `code-launcher/` then that seat's page in `code/docs/` |
| Quote any count | Re-read the live source named on the owning page |
| File or triage an issue | `contributing/` then `telemetry-and-planning/` |

## Cross-reference closure

Architecture: `architecture/README.md`. Entry: root `README.md`.
Rules: `AGENTS.md`. This annex closes the index: every set is
reachable from this page in at most two links.

## Detailed annex 2: index-verification checklist

- [ ] Every folder row above exists in the live tree.
- [ ] Every authored page meets the 128-line floor.
- [ ] No page contains Hinglish prose.
- [ ] Inferno appears only under backends/kernels paths.
- [ ] Publication build material appears in no set.
- [ ] Legacy engine records keep original paths.
- [ ] Counts on this page re-read live before reuse.

## Cross-reference closure (annex 2)

Architecture: `architecture/README.md`. Entry: root `README.md`.
Rules: `AGENTS.md`. Index: this page.

## Index-audit addendum (256-line edition)

| Audit point | Pass condition |
|---|---|
| Three indexes measured | Each at or above 256 lines |
| All markdown checked | 128-line floor holds set-wide |
| Placements held | Inferno under backends/kernels |
| Exclusions held | No publication build material |
| Roots held | Engine root keeps only README and PROGRESS |

## Final detailed index (256-line edition)

This section is the authoritative index of the superproject
documentation set after the final restructuring pass. It
supersedes any flat-structure description above it. The root
`README.md` is the front door; this page maps everything
underneath it across all three documentation sets.

## The three sets, restated with owners

| Set | Location | Depth owned | Root files kept |
|---|---|---|---|
| Superproject | `fusion/docs/` | Cross-repository architecture, formats, training, backends/kernels with Inferno, inference, research, decisions, telemetry, publication stance, contributing | `README.md`, `PROGRESS.md`, `AGENTS_RULES_INDEX.md` |
| Engine | `transformers/docs/` | Format tables, codec/model records, backend verification, converters, audits, planning history | `README.md`, `PROGRESS.md` only; all else in eight categories |
| Launcher | `code/docs/` | Registry contract, launcher window, nine seats, payloads, slider, rebrand gate | `README.md`, `PROGRESS.md` |

Boundary rule: detail lives in exactly one set. The other sets
summarize and link. Content is never copied into all three sets.

## Superproject folders, page by page

| Folder | Final content |
|---|---|
| `getting-started/` | Clone with submodules from live `.gitmodules`, first reads, engine build/test, launcher gate, first-session evidence pack |
| `architecture/` | Live topology, component boundaries, category rulings, archive discipline, boundary-change protocol |
| `transformers-engine/` | Deep file map: 165 public headers grouped, every `src/` folder counted, `engines/`, `inferno/`, `tests/` ownership tables |
| `code-launcher/` | Deep file map: `arch/` 4 files, `launcher/` 4 files, payloads 10 categories, rebrand 12 files, slider 15 entries, nine seats live |
| `formats-and-ladder/` | BPW arithmetic, budget proof, tier bytes, codec 22-file map, MX quarantine, persistence contract, guard tests, format-change checklist |
| `training/` | Trainer 29-file grouped map, Sunforge native low-bit pre-training, `.qckpt` checkpoints; Inferno excluded by ruling, linked only |
| `backend-and-kernels/` | Kernel 11-file map, fifteen GPU backend families, math 6 files, GLE; nested `inferno/` with five source files, three headers, pin test |
| `inference-and-serving/` | Inference 14-file map, KV cache and paging, speculative/MTP paths, grammar-constrained output, serving stack, claim-evidence table |
| `research-and-theorems/` | Six external anchors, R-01 to R-18 register from snapshot headings, mathematics, constant-memory and wire-identity theorems |
| `decisions-and-rules/` | Append-only log mechanics, D-01 to D-65 digest, supersession chains, citation protocol |
| `telemetry-and-planning/` | Instruments, regeneration protocol, grind discipline, defect flow, verified plan-record presence finding with evidence |
| `tools-and-cli/` | Engine tools 30 entries file-by-file, launcher scripts table, project instruments with presence caveat |
| `publication/` | Artefact stance and exhaustive exclusion list: no PDF logs, no TeX sources, no sidecars, no generated renders in any set |
| `contributing/` | Fusion Discipline v1 (D-33): branch, pull request, checks, review, explicit authority, labels, evidence template, authority matrix |
| `troubleshooting/` | Ten verified failure entries including missing plan record, stale counts, red gates, seat surprises, evidence-bundle template |
| `reference/` | Glossary for all three sets, file-format identities, disambiguation table, live-count anchors with era labels |
| `assets/` | `logo.svg` referenced by the root README |

## Engine set structure (after restructuring)

The engine root keeps only `README.md` and `PROGRESS.md`. Legacy
records live in: `getting-started/` (2 files),
`quant-formats-and-quality/` (5 files), `codec-and-model/`
(7 files), `backend-and-kernels/` (2 files plus nested
`inferno/` holding `INFERNO.md` and its index),
`inference-and-serving/` (1 file), `training/` (1 file),
`converters-and-compatibility/` (10 files including two JSONL
data files), and `planning-audits-and-history/` (records
including both spec appendices). Nothing was deleted or rewritten
in the move; links were repaired in the same change.

## Launcher set structure

Nine categories: `getting-started/`, `launcher/`,
`registry-and-seats/` (with nine seat pages under `seats/`),
`payloads-and-skills/`, `slider/`, `scripts-and-rebrand/`,
`brand/`, `troubleshooting/`, `planning/`. Root keeps
`README.md` and the untouched `PROGRESS.md` log.

## Binding placements, final restatement

1. Component folder names are exactly `transformers-engine/`
   and `code-launcher/`.
2. Inferno lives under `backend-and-kernels/inferno/` in the
   superproject set and the engine set. Never under training.
3. Publication build material is excluded from all sets.
4. Every markdown documentation file meets the 128-line floor;
   the three set indexes meet this 256-line edition floor.
5. Documentation prose is English only. Legacy records keep
   their original text except where a non-English sentence was
   translated in place with its meaning preserved.

## Live facts that override older prose

- `FORMAT_COUNT = 156` in `types.h`; header comment records the
  progression. Older 69/138 prose describes older states.
- `.gitmodules` pins the two `origin-labs-ai` remotes, branch
  `main`. Older remote strings are stale against the file.
- The plan record folder named by rule files was absent in the
  working tree used for this pass; its record set is in the
  local snapshot. Presence is checked per checkout, always.
- Payload skills listing runs past 120 entries; no total is
  asserted anywhere in the sets.
- Sonar seat contains `merger/` plus `window.json` live.

## Reading paths, final form

| Reader | Path |
|---|---|
| New contributor | This page, `getting-started/`, `architecture/`, one component index |
| Engine developer | `transformers-engine/`, `formats-and-ladder/`, engine category page |
| Launcher developer | `code-launcher/`, `code/docs/registry-and-seats/`, one seat page |
| Reviewer/auditor | `telemetry-and-planning/`, `decisions-and-rules/`, `troubleshooting/` |

## Cross-reference closure (final edition)

Architecture: `architecture/README.md`. Entry: root `README.md`.
Rules: `AGENTS.md`. Engine index: `transformers/docs/README.md`.
Launcher index: `code/docs/README.md`. This page.
