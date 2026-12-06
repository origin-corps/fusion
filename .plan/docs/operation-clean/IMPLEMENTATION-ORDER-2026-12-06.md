# Implementation Order — total completion roadmap (2026-12-06)

**Basis:** live tree verified 2026-12-06 (138 formats · 180 id slots · 85 registered tests ·
gate 13/13 in `code`), carried forward from `STATUS-AND-PRIORITIES-2026-12-05.md`
(AutoClaw "Coding" session completion-% report) with today's verified merges applied.
Percentages are honest estimates with the stated basis — not measured metrics.
No fake green: the telemetry Gate stays RED at `staircheck.py` until the measured
full-sweep artifact exists (D-41), and CI conclusions are only claimed when runs finish.

## Done on 2026-12-06 (verified live)

| Item | Evidence |
|---|---|
| PR #43 merged to transformers `main` | merge commit `e4dd1ae`, CI all-green (gcc/msvc/ASAN-3 timeouts fixed by budget raise) |
| PR #44 (CLI flags) merged | merge commit `42c36d8`, CI green |
| Tokenizer persistence tests landed | `e05aaa5` on main (+109, build+run verified locally first) |
| CodeRabbit threads on PR #43 | 6 threads commented individually, then resolved (0 unresolved) |
| Code PR #172 merged (Dependabot + security CI) | merge commit `6f42d84`, checks green |
| All three READMEs refreshed | transformers `3fc4fbf`, code `19a0c2f`, superproject this commit — 138 formats, .75 grid, 85 tests, authoring-process notes removed |
| 48-artifact release matrix landed | transformers `beeac22` (24 backends x fusion-server/transformers), live dispatch run pending |
| Auto README counts check landed | transformers `beeac22`: `scripts/update_readme_counts.py` + stale-check workflow |

## P0 — integration residue (immediate next)

1. **Superproject pins:** recorded pins still point at `dfb125d` (transformers) / `5bf05956c`
   (code); live mains are `beeac22` / `19a0c2f`. Update both pins deliberately
   (dirty transformers tree must be preserved/split first or pin moved via index only).
2. **Post-push CI:** confirm green on transformers `e05aaa5`..`beeac22` and code `19a0c2f`.

## P1 — transformers dirty-tree split groups (87 entries, per STATUS §3 map)

Each group: isolated worktree from current `origin/main`, minimal diff, build + targeted
tests green locally, PR per D-33 (operator-ordered direct pushes recorded where used).
Completion % carried from STATUS-AND-PRIORITIES-2026-12-05.md, adjusted for today's merges:

| Group | % | Remaining |
|---|---|---|
| T-KS3 codec (K1) | merged via PR #43 | registry/lock reconcile leftovers in dirty tree |
| T-KS2 registry reconcile | ~60% | `format_registry.*` wave verify + commit |
| Vulkan GEMM | ~80% | `vulkan_gemm.*` untracked SPIR-V pair landed nowhere remote yet |
| CUDA T4 PTX (`sm_75`) | in dirty `gpu_compute_cuda.cpp` | verify on GPU (P4) then land |
| Converters any→any | ~70% | real 7.9 GB model conversion run |
| Qwen35 engine + MTP | ~45% / ~60% | correctness/parity, batched verify speed |
| T-KS4 MX-HA / T-KS5 staircheck / T-KS6 SHA256 / T-KS7 bench / T-KS8 ladder | ~50-70% | own PRs; staircheck measured artifact is P4 |
| CLI/TUI + fusion-imatrix | ~75% / ~35% | installers per OS; imatrix quality numbers |
| Dec-3-authored files (43 by mtime) | uncommitted | honest route offered: commit today, author Dec 3 preserved, committer truthful |

## P2 — CI surface to full parity (~138 formats)

- The codec fuzz corpus already exercises **all 138 live formats** in CI Full
  (`test_fuzz_codec`, 1,387,176 roundtrips) — that is the ~138-format CI coverage.
- `.github` + `.devops` parity with `_ref/llama.cpp` (86 + 24 = 110 files):
  transformers `origin/main` today has 10 `.github` files and no `.devops/`; the dirty
  tree carries ~33 scaffolding files from earlier sessions. Target: adapt (not blind-copy)
  the remaining templates/workflows/labels for this repo, each workflow green on a PR.
- README/docs drift guard: `update-readme-docs` workflow (transformers) fails stale counts;
  code repo gate is `check-consistency.mjs` (13/13 today); superproject telemetry regen
  (`gen_dashboard.py`) after every landing.

## P3 — release system (48 artifacts)

- Matrix landed (`beeac22`): 2 packages x 24 `BackendType` = 48 jobs, each validates with
  the full suite (no excludes), `create_release` hard-fails unless exactly 48 artifact
  directories arrive. Live dispatch run `47618514940` (version `v2026.12.06-docs19`) is
  the verification — green is claimed only when it finishes.
- Remaining: package naming/installers per OS, per-run preview numbering
  (`nightly-tag.txt` landed), remove the draft's stale "not verified" header once green.

## P4 — GPU track (Colab / Kaggle after login)

Order: (1) staircheck full sweep on GPU (dataset already on disk; measured per-sample
artifact is the remaining blocker) (2) CUDA on-device verify of the `sm_75` PTX fix
(3) V1/D-42 full dominance protocol (4) my-engine vs llama.cpp head-to-head + MTP speed.
Access path: Colab notebook run by the operator, or Kaggle after `kaggle auth login`
(CLI 2.2.4 present, auth absent — verified 2026-12-06). No GPU100% claims until measured.

## P5 — TPU / Quality track

- D-59 ladder wave: +15 formats (target 153 / 195 slots), mixed machinery for 1.00/2.00
  wire points (`MX-SCALE-BUDGET-PLAN.md`), `_0`-point budgets per format.
- D-61 Quality Iteration: every format ≥ ~94% (floor HARD at 1.00 BPW), ceiling ~99.99%+,
  strictly monotonic per +0.25 step; metric 100 − NMSE% (overrideable).
- D-62 Sunforge native low-bit pre-training (~1.75/~2.00 BPW from initialization, no PTQ,
  no fake-quant QAT, no FP master weights) + D-63 `.qckpt` checkpoint wire spec.
- D-65 Sunforge flagship scope DECLARED (provisional planning target, not implemented):
  Haiku 5 public-safe / Luna 5 enterprise-internal, ~3T sparse MoE target, provisional
  128T/192T/256T tokens, stealth until eval gates — full text in `SUNFORGE-EXECUTIVE-SUMMARY.md`.
- D-64 OPEN ruling: D-41 ≥0.5% adjacent-pair bar at high BPW — verifier stays honestly
  RED until the operator rules; never weakened silently.

## Standing rules for every step

- PR per task (D-33); operator-ordered direct pushes are recorded as such in the D-55 report.
- Build + relevant tests green locally before push; CI green before merge claims.
- Telemetry regen (`gen_dashboard.py`) + D-55 session report after each landing.
- No stubs, no filler, no silent drops: every leftover above is named, owned and ordered.
