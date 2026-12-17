# Getting Started

Fresh clone to first green, for both components. Every command
below comes from the repositories' own rule files (live
`.gitmodules`, `AGENTS.md` files, root READMEs). Run them in order.

## Step 1: Clone with submodules

```powershell
git clone --recurse-submodules https://github.com/origin-labs-ai/fusion.git
cd fusion
git submodule status
```

Live `.gitmodules` (read while writing this page):

| Submodule | Path | URL | Branch |
|---|---|---|---|
| `transformers` | `transformers/` | `https://github.com/origin-labs-ai/transformers.git` | `main` |
| `code` | `code/` | `https://github.com/origin-labs-ai/code.git` | `main` |

Pins are the commit hashes `git submodule status` prints. Leading
space means at pin; leading `-` means not initialized (run
`git submodule update --init`); leading `+` means checked out
off-pin, which is deliberate only when you made the change and
record it. Older prose naming a different remote family is stale
against `.gitmodules`; the file wins.

## Step 2: First reads (context-recovery contract)

1. This documentation set's index (`../README.md`).
2. `architecture/` in this folder (topology and boundaries).
3. Root `README.md` (superproject pitch and architecture digest).
4. `AGENTS.md` at the root (binding agent and contributor rules).
5. The plan record: rule files reference it as `.plan/`. In the
   working tree used to write this set that folder was absent
   when checked, and the same record set (dashboard, grind tree,
   decision log, ladder, defect register) is present in the
   local reference snapshot `_archive/_draft/`. Confirm presence
   on your checkout before following plan-record links, and say
   which tree you used when quoting from it.

## Step 3: Engine build and test

`transformers/` is C++20 with CMake, Ninja, and clang. The
conventional build tree is `transformers/build-norm/`:

```powershell
cmake --build transformers/build-norm
ctest --test-dir transformers/build-norm -C Release --output-on-failure
```

Expected: build completes, registered tests pass. Useful live
counts (re-read before quoting): `include/quant/` has 165 public
header entries; `tests/` has 150 entries with the registered
subset defined by `tests/CMakeLists.txt`; `src/codec/` has 22
files; `src/model/` has 34 entries; `src/inference/` has 14;
`src/trainer/` has 29.

Known traps on record (decision D-20 family): claimed-plus-one-byte
fuzz allowance; the mis-named `test_block_codec`; N=256-only audit
coverage; GGUF silent zero-fill. Details:
`../troubleshooting/README.md`.

## Step 4: Launcher registry and gate

No compile step is needed to explore the launcher. Read
`code/arch/windows.json` first (four live files in `arch/`:
`windows.json`, `layouts.json`, `brand.ts`, `README.md`), then
`code/launcher/` (`index.html`, `launch.ps1`, `window.json`,
`README.md`; `window.json` is generated, never hand-edited).

```powershell
node code/scripts/rebrand/check-consistency.mjs
```

Healthy state: every check passes (13-check family: parse, folders
exist, alias resolves to exactly one part, alias on ladder, layouts
agree, cards match registry, derived files generated, folder-level
facts). A red check names the exact mismatch to repair.

## Step 5: Telemetry regeneration

In a checkout containing the plan record:

```powershell
python .plan/telemetry/gen_dashboard.py
```

Healthy output ends with `Gate: ALL GREEN`. In a checkout without
the plan record (as in the tree used here), the record lives in
the snapshot; regenerate from a tree that contains the script and
name that tree when quoting output. Numbers quoted without
regeneration are stale by construction.

## Step 6: Rules before the first change

- Branch first; never work directly on the default branch.
- One task per pull request; Conventional Commits.
- No commit, push, pull request, label, or remote change without
  explicit operator order. See `../contributing/README.md`.
- Every number in a change comes from a command actually run,
  recorded beside the number.
- Documentation detail lives in one canonical home; other sets
  link. See the boundary rule in `../README.md`.

## Detailed annex: first-session verification sequence

| Step | Action | Pass evidence |
|---|---|---|
| 1 | `git submodule status` | Two lines, leading space each |
| 2 | Read `.gitmodules` | Two URLs, branch `main` each |
| 3 | List Fusion root | Plan-record presence established either way |
| 4 | Read `types.h` registry area | `FORMAT_COUNT` value quoted from header |
| 5 | Build engine (Step 3 commands) | Build exit success recorded |
| 6 | Run registered tests | Pass/fail counts recorded verbatim |
| 7 | Run launcher gate | All-pass output or named failures |
| 8 | List `code/arch/` and `code/launcher/` | Four entries each, as documented |
| 9 | Regenerate dashboard if tree contains it | Gate line quoted with tree named |
| 10 | Open one component deep page | Ownership of detail understood |

## Failure triage in hour one

| Symptom | Most likely cause | First move |
|---|---|---|
| Empty component folder | Submodules not initialized | `git submodule update --init` |
| Off-pin submodule marker | Checkout drifted from pin | Record deliberately or restore pin |
| Header count differs from prose | Stale prose (expected) | Trust header; flag prose for repair |
| Build tree errors after moves | Stale CMake cache | Fresh configure in a clean build tree |
| Gate red on derived files | Hand-edited generated file | Regenerate, then gate |
| Plan-record links dead | Record absent in this checkout | Snapshot provenance; re-check per checkout |

## Cross-reference closure (expanded)

Index: `../README.md`. Architecture: `../architecture/README.md`.
Contributing: `../contributing/README.md`. Troubleshooting:
`../troubleshooting/README.md`. Telemetry presence rules:
`../telemetry-and-planning/README.md`.

## Detailed annex 2: hour-one evidence pack

| Artifact | Required |
|---|---|
| Submodule status output | Verbatim, both lines |
| Header count line | File path plus quoted declaration |
| Build result | Exit status recorded |
| Test result | Pass/fail counts verbatim |
| Gate result | Launcher gate output recorded |
| Presence statement | Plan-record presence with tree named |

## Cross-reference closure (annex 2)

Index: `../README.md`. Architecture: `../architecture/README.md`.
Contributing: `../contributing/README.md`. Troubleshooting:
`../troubleshooting/README.md`. Telemetry:
`../telemetry-and-planning/README.md`.
