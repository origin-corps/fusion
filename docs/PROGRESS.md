# Fusion Progress

Short append-only progress log. Newest entries on top. One entry per landing.

## 2026-12-12 — Repository cleanup and authorship normalization

- Transformers `origin/main` rewritten with git-filter-repo: fake agent names
  (`InNova`, `TransCender Hardening`, `zwork`, `Fusion Agent`, `Hoplite WIP`)
  mapped to Satyam Thakur. 808 commits retained; trees unchanged.
  Root commit message normalized to "chore: initial commit - repo recovery snapshot".
  Backup ref kept locally: `backup/origin-main-prefilter-20261212`.
- Superproject and CodeFusion histories cleaned the same way
  (`zwork`, `codefusion@local` mapped to Satyam Thakur).
- Stale `origin-labs-ai` links fixed in user-facing docs across transformers,
  code, fusion, and origin-router (pandacode content excluded by operator order).
- `.plan/` removed from `origin/main` tracking; local planning tree retained on disk.
- Worktrees consolidated under `~/.claude/worktrees/`; build directories and
  regenerable caches cleaned (~70 GB free reclaimed overall).
- QuantMagic flag-bit collision with `QUANT_FLAG_WIRE_SECTION` fixed
  (header mirror bit `1u<<1` -> `1u<<3`); `test_quantmagic` 34/34 pass.

## 2026-12-11 — Migration landing and bucket completion

- PR #47 migration (llama.cpp/ggml + HF ecosystem) landed on `main` by direct
  fast-forward push (460 commits). PR auto-closed as merged by GitHub.
- Buckets landed on main: research prototypes, ARCH-07 + 4M lazy KV
  (EXPERIMENTAL), I-5 backends (Vulkan on-device proof), Archs-B (7 builders),
  Bonsai Hadamard un-rotate, Archs-A (16 builders + executor fix),
  MTMD (75 file-load types proven), Draft Spark formats (153-format ladder,
  QuantMagic, fusion-imatrix, Fusion Attention).
- `ollama`-style GGUF and native `.quant` inference both execute through one
  runtime path; deterministic Bonsai inference proven, coherent-text parity
  at full depth remains open (shared-convention fault, see engine docs).

## How to add an entry

Append at the top under the current date: landing summary, commit hashes,
tests run with results, and any remaining blocker in one line.
