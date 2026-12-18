# Architecture

Fusion is a superproject: one git repository that pins two
component repositories by commit and owns the cross-repository
record. Component source is never duplicated here. This page is
the topology record, written from the live `.gitmodules` and
directory listings read during the final documentation pass.

## Live topology (verified)

`.gitmodules` contains exactly two submodules:

| Submodule | Path | URL | Branch |
|---|---|---|---|
| `transformers` | `transformers/` | `https://github.com/origin-labs-ai/transformers.git` | `main` |
| `code` | `code/` | `https://github.com/origin-labs-ai/code.git` | `main` |

Pins are full commit hashes shown by `git submodule status`, never
branch names and never prose. A component change lands and is
pushed in the component first; the superproject then records the
new pin. Older prose naming a different remote family is stale
against this file; `.gitmodules` wins.

## Root tree (live)

`brand/`, `code/`, `docs/`, `origin-site/`, `publication/`,
`research/`, `transformers/`, plus root `README.md`, `AGENTS.md`,
`LICENSE`, and `.gitmodules`.

Presence caveat, verified during this pass: rule files reference
a `.plan/` directory for the plan record, but no such directory
existed in this working tree (direct read error; absent from the
root listing). The identical record set is present in the local
reference snapshot (`_archive/_draft/telemetry/`,
`_archive/_draft/docs/operation-clean/`,
`_archive/_draft/review-tracking/`). Documentation therefore
describes `.plan/` as the rule-file home of the record and flags
presence per checkout instead of asserting links.

## Component boundaries

| | `transformers/` | `code/` |
|---|---|---|
| Owns | Ladder registry (`FORMAT_COUNT = 156` live), codec (22 files), model/MoE/hybrid (34 entries), inference (14), trainer (29 plus three engine folders), kernels (11), fifteen GPU backend files, math (6), Inferno (5 files plus 3 headers), tests (152 entries) | Registry (`arch/windows.json`), launcher window (4 files), nine seats, payloads (10 categories; skills listing past 120 entries), slider plugin (15 entries), rebrand tooling (12 files) |
| Deep docs | `transformers/docs/` (38 legacy files indexed in eight categories) | `code/docs/` (nine categories plus nine seat pages) |
| Superproject view | `../transformers-engine/README.md` | `../code-launcher/README.md` |

A change spanning both components is recorded at superproject
level with both pins, so the combined state reproduces from this
repository alone. Documentation follows the same boundary: detail
is written once in the owning component's set and linked from the
other two.

## Category rulings (binding placements)

- Exact component folder names in this set: `transformers-engine/`
  and `code-launcher/`. No variants.
- Inferno belongs to backends and kernels in every set
  (`../backend-and-kernels/inferno/README.md` and the engine twin
  under `transformers/docs/backend-and-kernels/inferno/`), never
  under training. The legacy engine record self-titles as a
  training-engine specification; that title is preserved as
  history and the category ruling is stated alongside it wherever
  the record is indexed.
- Publication build material (logs, TeX sources, sidecars,
  generated renders) is excluded from all documentation sets.
  See `../publication/README.md`.

## The live record and recovery contract

Read in order: dashboard (live state), grind tree (next work),
decision log (rulings), master-plan reminder (goal line). Where
that record is absent from a checkout, use the snapshot mirror
and say so. Generated instruments are regenerated, never
hand-edited; the healthy gate prints `Gate: ALL GREEN`.

## Archive discipline

Snapshot archive material (old architecture, build, theorem,
whitepaper, and strategy documents plus internal/module/research
trees) is reference-only: copied once, never overriding, and
re-verified against live code before any claim is re-asserted in
living documentation.

## Detailed annex: topology verification steps

| Step | Command or read | Expected evidence |
|---|---|---|
| 1 | Read `.gitmodules` | Two submodules, live URLs, branch `main` |
| 2 | `git submodule status` | Leading space per submodule at its pin |
| 3 | List the Fusion root | No `.plan/` in this checkout family (verified) |
| 4 | List `transformers/src/` | Sixteen live subfolders including codec/model/trainer |
| 5 | List `code/` root | `arch/`, `launcher/`, `windows/`, `payloads/`, `scripts/`, `slider/` |
| 6 | Read `types.h` header area | `FORMAT_COUNT = 156` with progression comment |

## Boundary-change protocol

1. State the boundary question in the pull request (which
   component owns the change, and why).
2. Land component changes in the component repository first.
3. Record new pins at the superproject with both hashes.
4. Update the owning documentation set in the component change.
5. Update this set's summary and links in the pin change.
6. Regenerate or re-read affected counts in both places; never
   copy a count from one set into the other without its source.

## Archive discipline restated as checks

- [ ] Snapshot material cited as snapshot, with its tree named.
- [ ] No living claim rests solely on snapshot prose.
- [ ] Counts from snapshot records carry their era.
- [ ] Deleted-document recoveries stay reference-only (copy-once).
- [ ] Presence of `.plan/` verified per checkout before linking.

## Cross-reference closure (expanded)

Index: `../README.md`. Getting started:
`../getting-started/README.md`. Engine map:
`../transformers-engine/README.md`. Launcher map:
`../code-launcher/README.md`. Telemetry presence finding:
`../telemetry-and-planning/README.md`.

## Detailed annex 2: topology-change protocol

1. Read `.gitmodules` before quoting any remote or branch.
2. Run `git submodule status` and record the pin state.
3. List the root tree and note plan-record presence explicitly.
4. Land component changes in the component repository first.
5. Record pins at the superproject with both hashes.
6. Update owning documentation set, then this summary, in the
   same overall change sequence.

## Cross-reference closure (annex 2)

Index: `../README.md`. Getting started:
`../getting-started/README.md`. Engine map:
`../transformers-engine/README.md`. Launcher map:
`../code-launcher/README.md`. Telemetry:
`../telemetry-and-planning/README.md`. Living documents never silently copy from
it.
