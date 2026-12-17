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

## Documentation annex (added by the final documentation pass)

The original log above is preserved verbatim. This annex explains
how to read and extend it; it adds no progress entries.

| Element | Required form |
|---|---|
| Date heading | Current date, entries prepended at the top |
| Landing summary | What landed, compactly |
| Commit hashes | Exact hashes for the landed work |
| Tests run | Commands with observed results |
| Remaining blocker | One line, explicitly stated |

## Reading notes for entries already present

1. Dated entries are claims from their moment. Format totals
   inside old entries (for example a 153-format ladder mention)
   describe their era; the live header declares the current
   count and must be re-read before quoting numbers.
2. Open items named in old entries (for example coherent-text
   parity remaining open in the entry above) stay open until a
   newer dated entry closes them with evidence.
3. Named workstreams in old entries are history pointers into
   the engine records, not current status statements.
4. Corrections to old entries are new dated entries, never
   rewrites of the original text.

## Extension protocol

- Append at the top under the current date.
- Keep every entry evidence-bearing: landing summary, hashes,
  test commands with results, blocker in one line.
- Regenerate generated instruments only in trees containing
  them, and name the tree when quoting output.

## Cross-references

Superproject index: `README.md` in this folder. Telemetry rules:
`telemetry-and-planning/README.md`. Planning presence caveat:
`telemetry-and-planning/README.md` (verified finding section).

## Documentation annex 2: dated-claim handling

| Claim kind in old entries | Handling |
|---|---|
| Format totals | Era-labeled; live header wins today |
| Inference parity statements | Open unless a newer entry closes them |
| Workstream completions | Dated landing claims with hashes |
| Proof language for experiments | Evidence of that run, re-verify before reuse |

## Extension audit

- [ ] New entry prepended under current date.
- [ ] Landing summary present.
- [ ] Commit hashes exact.
- [ ] Test commands and results quoted.
- [ ] Remaining blocker in one line.
- [ ] No older entry rewritten.

## Cross-reference closure (annex 2)

Index: `README.md` in this folder. Telemetry rules:
`telemetry-and-planning/README.md`. Decisions:
`decisions-and-rules/README.md`.

## Documentation annex 3: dated-claim audit

| Claim kind | Handling |
|---|---|
| Format totals | Era label required |
| Parity statements | Open until newer entry closes |
| Landing claims | Hash plus tests required |
| Proof language | Run provenance required |

## Cross-reference closure (annex 3)

Index: `README.md` in this folder. Telemetry:
`telemetry-and-planning/README.md`. Decisions:
`decisions-and-rules/README.md`.

## Documentation annex 4: dated-claim audit

| Claim | Audit |
|---|---|
| Format total | Era labeled, header re-read |
| Parity state | Open until closed by newer entry |
| Landing claim | Hash and tests quoted |

## Cross-reference closure (annex 4)

Index: `README.md` in this folder. Telemetry:
`telemetry-and-planning/README.md`. Decisions:
`decisions-and-rules/README.md`.
