# Troubleshooting

Known failure modes in the order readers usually meet them. Each
entry gives symptom, cause, and fix, plus where the deeper record
lives. Several entries are discrepancies this documentation pass
verified directly in the live tree.

## 1. The plan record folder is missing (verified in this checkout)

**Symptom:** rule files reference `.plan/telemetry/...` paths,
but reading the folder fails and the root listing has no `.plan`.

**Cause:** this working tree does not contain the plan record;
its record set exists in the local snapshot
`_archive/_draft/` (`telemetry/`, `docs/operation-clean/`,
`review-tracking/`).

**Fix:** do not invent links. Work from a checkout containing
the record, or use the snapshot as provenance and say so.
Dashboard regeneration needs a tree containing the script. See
`../telemetry-and-planning/README.md`.

## 2. Submodules empty or off-pin

```powershell
git submodule status
git submodule update --init
```

Leading `-` means not initialized; leading `+` means checked out
off-pin (acceptable only when deliberate and recorded). Live
`.gitmodules`: `origin-labs-ai/transformers.git` and
`origin-labs-ai/code.git`, both branch `main`. Older remote
strings in prose are stale against the file.

## 3. A count in the docs disagrees with the code

Examples verified this pass: format count 69 (historical) and 138
(snapshot-era table, `FORMAT_ID_SLOTS=180` at its writing) versus
live `FORMAT_COUNT = 156`; test totals in older prose versus the
live `tests/` listing (152 entries, registered subset defined by
CMake); payload totals versus a `skills/` listing past 120
entries (truncated read, no total). Fix: quote the live header or
listing in a docs change that cites it; never edit code to match
prose. The ladder-count history and its clamp-site defect story
are recorded in the decisions digest.

## 4. Dashboard gate red or missing

Red: read the failing verifier's output, fix the cause (or fix
the verifier with evidence), rerun. Never hand-edit the
dashboard, never weaken a verifier, never average red away.
Missing: see entry 1 — no script, no gate quote.

## 5. Engine build or tests fail

```powershell
cmake --build transformers/build-norm
ctest --test-dir transformers/build-norm -C Release --output-on-failure
```

First moves: confirm the build tree matches the source tree
(reconfigure after large moves); open the first failing test by
name under `transformers/tests/`; check the recorded traps
(mis-named `test_block_codec`, fuzz claimed-plus-one-byte
allowance, N=256-only audit coverage, GGUF silent zero-fill).
A red suite is reported red, work stops at the gate, and the next
task does not start on a red base. Never weaken a test.

## 6. Backend present but claims unsupported

Presence in `src/backend/` (15 `gpu_compute_<target>` files) is
not support. Capability must fail loud on real-hardware-only
paths; check `test_gpu_capability`, `test_backends_realonly`,
`test_quant_first_backends`, and the verification-matrix record
(titled for 16 unverified tensor-core backends, with dated
expansion sections). Document unavailable as unavailable.

## 7. Launcher consistency gate red

```powershell
node code/scripts/rebrand/check-consistency.mjs
```

Causes: seat renamed without registry update; alias double-target
or off-ladder; hand-edited derived `window.json` (regenerate with
`sync-window-json.mjs`); cards and registry drifted apart. The
registry is truth; fix the mismatch and rerun to all-pass. Seat
guards: `check-ingot-contract.mjs`, `check-onyx.mjs` (both with
tests), `fix-sonar-dsh.mjs`, `fix-zenix.mjs`.

## 8. Seat surprises (live-read corrections)

- Sonar described as empty: live contains `merger/` plus
  `window.json`.
- Codeix described with top-level MSIX trees: live top level is
  `layout/` plus `window.json` only.
- Onyx described as source-only: built app (`Onyx.exe`, Chromium
  packs) and `SOURCE/` coexist.
- Vs-ext described as a tree: single file
  `Anthropic.claude-code-2.1.322@win32-x64.vsix`.
- Merger seat versus root `merger/` utility tree: always
  path-qualify the name.

## 9. Broken documentation asset

The root README referenced `docs/assets/logo.svg` before the
folder existed. The asset now lives at
`../assets/logo.svg` in this set. If an image still fails: check
path case and that file and reference landed in the same change.

## 10. Docs claim a capability with no test

Search `transformers/tests/` by the claimed capability name first
(wire budgets, staircheck, Inferno pin, qckpt, fuzz codec, server
paging, grammar). No registered test mentioning it means an
unverified claim: downgrade the sentence to planned or open with
the gap named.

## Detailed annex: evidence-bundle template for escalations

| Artifact | Why it is required |
|---|---|
| Verbatim failing output | Paraphrases hide the failing check name |
| Live listing of the involved folder | Prose descriptions drift; listings do not |
| Registry or header line quoted exactly | Prevents fixing the wrong layer |
| Tree and date of the observation | Stale evidence is how dead ends repeat |
| The misleading sentence quoted | So it can be repaired in the same change |
| Sibling occurrences searched | Stale sentences travel in packs |

## Symptom-to-page index

| Symptom area | Owning page |
|---|---|
| Submodule or clone state | `../getting-started/README.md` |
| Format-count mismatch | `../formats-and-ladder/README.md` |
| Missing plan record | `../telemetry-and-planning/README.md` |
| Engine build/test red | `../transformers-engine/README.md` |
| Backend support overclaimed | `../backend-and-kernels/README.md` |
| Launcher gate red | `code/docs/troubleshooting/README.md` |
| Seat shape surprises | `code/docs/registry-and-seats/README.md` |
| Documentation rules breached | `../contributing/README.md` |

## Cross-reference closure (expanded)

Index: `../README.md`. Reference anchors:
`../reference/README.md`. Decisions digest:
`../decisions-and-rules/README.md`. Engine troubleshooting depth:
`transformers/docs/` category pages.

## Detailed annex 2: fix-verification loop

1. Reproduce the symptom with the recorded command.
2. Apply the owning fix at the owning source.
3. Re-run the same command; record the new output.
4. Search the set for sibling stale sentences.
5. Repair every sibling in the same change.
6. State leftovers explicitly; never claim silent completeness.

## Cross-reference closure (annex 2)

Index: `../README.md`. Reference: `../reference/README.md`.
Decisions: `../decisions-and-rules/README.md`. Engine depth:
`transformers/docs/` category pages.
