# Tools and CLI

Index of the command surface of both components, from live
listings read while writing this page. One line per tool family;
usage depth lives with each tool (its help output, source header,
or folder-local page), because a copied manual here would drift
from the binary it describes.

## Engine tools: `transformers/tools/` (30 entries, live)

| Family | Entries |
|---|---|
| Primary CLIs | `transformers_cli.cpp`, `transformers_launcher.cpp`, `transformers_tui.cpp` |
| Quantize, serve, infer | `quantize.cpp`, `format_list.cpp`, `info.cpp`, `infer.cpp`, `serve.cpp`, `quant_server.cpp`, `model_server_main.cpp` |
| Convert, train, evaluate | `convert.cpp`, `evaluate.cpp`, `finetune.cpp`, `train.cpp`, `train_64m.cpp` |
| Benchmarks | `bench.cpp`, `bench_speed.cpp`, `generate_comparison_visuals.cpp`, `probe_mi_extraction.cpp` |
| Reports and importance | `gle_report.cpp`, `fusion_imatrix.cpp` |
| Data | `dataset_manifest.schema.json` |
| Subfolders | `fusion/`, `wdac/` |
| Windows operations scripts | `run_all_tests.ps1`, `run_tests.ps1`, `deploy_wdac.ps1`, `disable_smartscreen.ps1`, `sign.ps1`, `sign_adapter.ps1` |

Operator entry points around the tools:

```powershell
cmake --build transformers/build-norm
ctest --test-dir transformers/build-norm -C Release --output-on-failure
```

Bench honesty (decision D-14): every printed number is measured in
the run that prints it, and comparisons use one byte basis
throughout. Approximate language is not a measurement.

## Launcher scripts: `code/scripts/`

| Path | Role |
|---|---|
| `scripts/rebrand/check-consistency.mjs` | The registry consistency gate (13-check family) |
| `scripts/rebrand/sync-window-json.mjs` | Regenerates derived `window.json` files |
| `scripts/rebrand/migrate-arch.mjs` | Registry/architecture migration helper |
| `scripts/rebrand/rename-parts*.mjs` (three files) | Staged workspace rename tooling |
| `scripts/rebrand/check-ingot-contract.mjs` (+ test) | Ingot seat contract check |
| `scripts/rebrand/check-onyx.mjs` (+ test) | Onyx seat check |
| `scripts/rebrand/fix-sonar-dsh.mjs` | Sonar/DSH fix-up script |
| `scripts/rebrand/fix-zenix.mjs` | Zenix fix-up script |
| `scripts/check-mods.mjs` | Mods check for the payload library |
| `scripts/merge_cct_skills.sh` | Skill merge helper |

Gate invocation (from `code/`):

```powershell
node scripts/rebrand/check-consistency.mjs
```

Healthy state: every check passes. Detail:
`code/docs/scripts-and-rebrand/README.md`.

## Project instruments (plan record)

| Command | Purpose (trees containing the plan record) |
|---|---|
| `python .plan/telemetry/gen_dashboard.py` | Regenerate the dashboard; healthy output ends `Gate: ALL GREEN` |
| Census regeneration (plan-record tooling per rule files) | Refresh the categorized to-do census |

Presence caveat, verified during this pass: the working tree used
here contains no `.plan/` directory; the same instruments exist
in the local snapshot (`_archive/_draft/telemetry/`, including
`gen_dashboard.py` and `docgen/`). Run instruments only from a
tree that contains them, and name that tree when quoting output.
See `../telemetry-and-planning/README.md`.

## Documentation rules for tools

1. Document a tool where the tool lives; link to it from here.
2. Every example command in documentation must be a command that
   was actually run, with its observed result, before publication.
3. A tool that does not exist yet is documented as planned, never
   with invented flags or invented output.
4. Counts of tools are re-listed live in the change that
   publishes them (30 engine tool entries at final-pass time).

## Cross-references

Engine map: `../transformers-engine/README.md`.
Launcher scripts detail: `code/docs/scripts-and-rebrand/README.md`.
Telemetry instruments: `../telemetry-and-planning/README.md`.
Troubleshooting: `../troubleshooting/README.md`.

## Detailed annex: tool-family reading guide

| Family | Entry point to read first | Verification |
|---|---|---|
| Primary engine CLIs | `transformers_cli.cpp` header area | Build plus registered tests |
| Serving tools | `serve.cpp`, `quant_server.cpp`, `model_server_main.cpp` | Server guard tests by name |
| Conversion | `convert.cpp` plus adapter records | Native `.quant` default verified |
| Training tools | `train.cpp`, `train_64m.cpp`, `finetune.cpp` | Trainer guard tests |
| Benchmarks | `bench.cpp`, `bench_speed.cpp` | Measured-output discipline (D-14) |
| Windows operations | `run_tests.ps1`, sign/deploy scripts | Script read before execution |

## Script-safety rules for operations scripts

1. PowerShell operations scripts (signing, WDAC deploy, SmartScreen
   handling) are read fully before execution; they act on the host.
2. Test-runner scripts are the sanctioned full-suite entry points
   where used operationally; `ctest` remains the correctness gate.
3. Launcher `.mjs` tools are run from `code/` so relative paths
   resolve as documented.
4. Snapshot instrument scripts are run only from trees containing
   them, with the tree named in any quoted output.

## Documentation obligations per tool change

| Change | Docs updated in same pull request |
|---|---|
| New tool added | This index plus owning category page |
| Tool renamed or removed | Every citing page searched and repaired |
| Tool output format changed | Bench/comparison records flagged stale |
| Gate rule changed | Launcher troubleshooting plus rebrand page |
| Instrument output quoted | Command, tree, and output recorded |

## Cross-reference closure (expanded)

Engine map: `../transformers-engine/README.md`. Launcher scripts:
`code/docs/scripts-and-rebrand/README.md`. Telemetry:
`../telemetry-and-planning/README.md`. Troubleshooting:
`../troubleshooting/README.md`. Engine tools live listing:
`transformers/tools/` (30 entries).

## Detailed annex 2: tool-documentation minimum

| Element | Required |
|---|---|
| Name and path | Exact live path |
| Purpose | One sentence, no invented flags |
| Entry command | Only commands documented by the tool itself |
| Verification | Test or gate name that guards it |
| Output honesty | Measured-output discipline stated where relevant |

## Cross-reference closure (annex 2)

Engine map: `../transformers-engine/README.md`. Launcher scripts:
`code/docs/scripts-and-rebrand/README.md`. Telemetry:
`../telemetry-and-planning/README.md`. Troubleshooting:
`../troubleshooting/README.md`.
