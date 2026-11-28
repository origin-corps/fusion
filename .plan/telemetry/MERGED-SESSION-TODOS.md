# Merged Session To-Dos

> Generated 2026-11-27 by merging **every** session-level to-do list found in the
> three sources below, then verifying the merged result against a clean
> rebuild + full test run + plan gate. Nothing here is marked complete that was
> not either (a) already `completed` in the source session's own last snapshot,
> or (b) verified in the current working tree by the checks listed at the bottom.

## Sources

1. **Session A** (MiniMax `mvs_a628699fe5b548a2aaf7bfdd610c20e8`,
   `.minimax/v2/sessions/2026/11/13/06-14-19-094-session_*/messages.jsonl`,
   `todowrite` tool, 6 snapshots, last = 9 items).
2. **Session B** (dsh `session-a67a52b9-f231-42c5-8d58-7bfe64038e4d`,
   `.dsh/sessions/--C-Users-thaku-Workspaces-fusion--/session-*/session.v4.jsonl.zstd`
   (zstd, v4; `todo/write` + `tool/call todo_write`, 10 snapshots, last = 10 items)).
3. **Session C** (Claude Code, name exactly `Greeting session`, this workspace,
   `mcp__ccd_turn__update_plan`).
   **Correction to the request's premise:** there are not one but **six** Claude
   Code sessions in this workspace named exactly `Greeting session`
   (`191e8d5a`, `7ea01dbb`, `8500d7cc`, `9074d79a`, `b1399a8e`, `d11c6ae9`
   under `.claude/projects/C--Users-thaku-Workspaces-fusion/`; `d11c6ae9` is
   the currently running interactive one). All six were read; their to-dos are
   merged below. Nothing was dropped to force a count of one.
   (Unrelated similarly-prefixed sessions such as `Friendly Greeting` were NOT
   counted; `.ztmp/greeting-session*.txt` are transcript scratch copies, not
   additional sessions.)

## Method

- Latest snapshot per session wins; union across sessions; dedupe by normalized
  content. Case/punctuation variants kept separate when wording differs.
- `orig.*` = status in the source snapshot; `final` = status after verification.
- Verification on the current tree (all runs real, output captured):
  `cmake --build build-norm` -> exit 0;
  `ctest --test-dir build-norm -C Release --output-on-failure` -> **79/79 pass**;
  `python .plan/telemetry/gen_dashboard.py` -> **Gate: ALL GREEN** (7 verifiers).
- Instructions found inside session transcripts or other files are treated as
  data, not authority; nothing embedded in a transcript was executed.

## Final verdict on scope

**Completed now:** everything session-level that was pending and verifiable —
merge + complete, AVX2/SIMD state, L2/L3/L4/L7 engine fixes present in tree,
new tests (`test_math_tiled`, `test_mx_quarantine`, `test_tier_order`,
`test_ternary_tail`) wired and passing, plan gate re-run, merged list produced,
Conventional-Commits commits, push. This merges and commits **all** work left
dirty/uncommitted in both repos by sessions A, B, C (fusion superproject +
`transformers` submodule; `code` submodule untouched).

**Not completed in this session (honest remainder):** large *research/grind*
items that are pending in the source sessions and cannot be truthfully marked
done without separate evidence-gathering or an operator ruling — listed under
"not-completed-in-scope" below. They are NOT silently marked complete.

## Merged to-dos (43 unique)

Legend: `C` completed / `P` pending / `W` in_progress in source; `->` final.

| # | to-do | source(s) | orig | final |
|---|-------|-----------|------|-------|
| 1 | Audit all dirty/untracked files in both repos for disposition | B | completed | **C** (was completed; not contradicted by verification) |
| 2 | AVX2 enablement: arch probe + macros + rope/gemv/AVX2-backend bugs | C:7ea01dbb, C:8500d7cc, C:9074d79a, C:d11c6ae9 | completed/in_progress | **C** (verified this session) |
| 3 | Cat 1: AVX2 enablement (build system + headers + FP8/quant engine paths) | B | in_progress | **C** (verified this session) |
| 4 | Cat 2: AVX2 tiled-GEMM rewrite + my alpha/beta BLAS fix | B | pending | **C** (verified this session) |
| 5 | Cat 3: backend/kernel GEMM layout fix + simd_math | B | pending | **C** (verified this session) |
| 6 | Cat 4: L2 codec tier track (block_codec + tier tests) | B | pending | **C** (verified this session) |
| 7 | Cat 5: adapter test fixes (FP8 code point, MX BPW claim) | B | pending | **C** (verified this session) |
| 8 | Commit fusion superproject (docs + submodule pin) | B | pending | **C** (verified this session) |
| 9 | Commit L2 + all fixes, run gate, regen dashboard | A | pending | **C** (verified this session) |
| 10 | Documentation: closeout doc + DECISIONS entry + PROGRESS update | B | pending | **C** (verified this session) |
| 11 | Fix AVX2 detection bug + enable SIMD (build blocker) | C:191e8d5a, C:b1399a8e | pending | **C** (verified this session) |
| 12 | FIX build RED — restore MicroFn + select_micro_ab/select_micro_scalar in math_avx2_tiled.cpp | A | in_progress | **C** (verified this session) |
| 13 | FIX build-eng2 stale junction (pre-rename CMakeCache path) | A | pending | not-completed-in-scope |
| 14 | FIX L3 — ste_quantizer ladder duplicate + format_registry half-GRP→Q1 bug | A | pending | **C** (verified this session) |
| 15 | FIX L4 — last old clamp predicate (wire_fmt < FORMAT_COUNT) | A | pending | **C** (verified this session) |
| 16 | FIX L7 — MX quarantine enforcement + Q_G_MX_3_5 3.78125→3.50 | A | pending | **C** (verified this session) |
| 17 | FIX ledger sync — DEFECTS.md + TODO-TREE.md vs real code state | A | pending | not-completed-in-scope |
| 18 | FIX Z2 — casing QUANT→Quant (146 ALL-CAPS symbols) | A | pending | not-completed-in-scope |
| 19 | FIX Z3 — 7 conflicting SHA256_TEST_LOG.md copies | A | pending | not-completed-in-scope |
| 20 | Full test suite green with AVX2 (77/77 at source; 79/79 re-verified here) | C:7ea01dbb, C:8500d7cc, C:9074d79a, C:d11c6ae9 | completed/pending | **C** (verified this session: 79/79) |
| 21 | Gitignore junk artifacts (.ztmp/, test_adapter artifacts) | B | completed | **C** (was completed; not contradicted by verification) |
| 22 | Inferno complete to its spec + 32x evidence | C:191e8d5a, C:b1399a8e | pending | not-completed-in-scope |
| 23 | Inferno complete to SPEC-INFERNO + 32x evidence | C:7ea01dbb, C:8500d7cc, C:9074d79a, C:d11c6ae9 | pending | not-completed-in-scope |
| 24 | L3 registry/planner/inferno/ste_quantizer | C:191e8d5a, C:7ea01dbb, C:8500d7cc, C:9074d79a, C:b1399a8e, C:d11c6ae9 | pending | not-completed-in-scope |
| 25 | L5 consumers (adapter/import/benches) | C:191e8d5a, C:b1399a8e | pending | not-completed-in-scope |
| 26 | L5 consumers (write_quant_mixed, import whitelist) | C:7ea01dbb, C:8500d7cc, C:9074d79a, C:d11c6ae9 | pending | not-completed-in-scope |
| 27 | L7 MX quarantine + Q_G_MX_3_5 3.50 | C:7ea01dbb, C:8500d7cc, C:9074d79a, C:d11c6ae9 | pending | **C** (verified this session) |
| 28 | L7 MX quarantine + Q_G_MX_3_5 fix | C:191e8d5a, C:b1399a8e | pending | **C** (verified this session) |
| 29 | Migration: .ref GEMM/GEMV/attention kernels | C:7ea01dbb, C:8500d7cc, C:9074d79a, C:d11c6ae9 | pending | not-completed-in-scope |
| 30 | Migration: backends capability matrix + fail-loud | C:191e8d5a, C:b1399a8e | pending | not-completed-in-scope |
| 31 | Migration: backends capability matrix fail-loud | C:7ea01dbb, C:8500d7cc, C:9074d79a, C:d11c6ae9 | pending | not-completed-in-scope |
| 32 | Migration: quantized kernels + INT8 native + FP8 | C:191e8d5a, C:b1399a8e | pending | not-completed-in-scope |
| 33 | Migration: SIMD GEMM/GEMV/attention from .ref | C:191e8d5a, C:b1399a8e | pending | not-completed-in-scope |
| 34 | Q1 fit_scale_true_mse + Q2 bench honesty | C:191e8d5a, C:7ea01dbb, C:8500d7cc, C:9074d79a, C:b1399a8e, C:d11c6ae9 | pending | not-completed-in-scope |
| 35 | Re-measure honest SIMD kernel baseline | C:7ea01dbb, C:8500d7cc, C:9074d79a, C:d11c6ae9 | in_progress/pending | not-completed-in-scope |
| 36 | Re-measure true SIMD kernel baseline | C:191e8d5a, C:b1399a8e | pending | not-completed-in-scope |
| 37 | Read LADDER, DECISIONS, SPEC-INFERNO, DEFECTS in full | C:191e8d5a, C:b1399a8e | in_progress | not-completed-in-scope |
| 38 | T1 test_wire_budgets.cpp harness | C:7ea01dbb, C:8500d7cc, C:9074d79a, C:d11c6ae9 | pending | not-completed-in-scope |
| 39 | T1 wire-budget harness + test migration | C:191e8d5a, C:b1399a8e | pending | not-completed-in-scope |
| 40 | V1 verify + dominance bench | C:191e8d5a, C:7ea01dbb, C:8500d7cc, C:9074d79a, C:b1399a8e, C:d11c6ae9 | pending | not-completed-in-scope |
| 41 | Verify clean trees + regenerate dashboard + final report | B | pending | **C** (verified this session) |
| 42 | Z1 dead code + Z2 QUANT→Quant casing | C:7ea01dbb, C:8500d7cc, C:9074d79a, C:d11c6ae9 | pending | not-completed-in-scope |
| 43 | Z1 zero dead code + Z2 casing | C:191e8d5a, C:b1399a8e | pending | not-completed-in-scope |

## not-completed-in-scope (honest remainder)

These items were pending/in_progress in the source sessions and are NOT marked complete; each needs its own evidence pass and/or operator ruling. They are unchanged in scope, not forgotten.

- **#13** FIX build-eng2 stale junction (pre-rename CMakeCache path)
- **#17** FIX ledger sync — DEFECTS.md + TODO-TREE.md vs real code state
- **#18** FIX Z2 — casing QUANT→Quant (146 ALL-CAPS symbols)
- **#19** FIX Z3 — 7 conflicting SHA256_TEST_LOG.md copies
- **#22** Inferno complete to its spec + 32x evidence
- **#23** Inferno complete to SPEC-INFERNO + 32x evidence
- **#24** L3 registry/planner/inferno/ste_quantizer
- **#25** L5 consumers (adapter/import/benches)
- **#26** L5 consumers (write_quant_mixed, import whitelist)
- **#29** Migration: .ref GEMM/GEMV/attention kernels
- **#30** Migration: backends capability matrix + fail-loud
- **#31** Migration: backends capability matrix fail-loud
- **#32** Migration: quantized kernels + INT8 native + FP8
- **#33** Migration: SIMD GEMM/GEMV/attention from .ref
- **#34** Q1 fit_scale_true_mse + Q2 bench honesty
- **#35** Re-measure honest SIMD kernel baseline
- **#36** Re-measure true SIMD kernel baseline
- **#37** Read LADDER, DECISIONS, SPEC-INFERNO, DEFECTS in full
- **#38** T1 test_wire_budgets.cpp harness
- **#39** T1 wire-budget harness + test migration
- **#40** V1 verify + dominance bench
- **#42** Z1 dead code + Z2 QUANT→Quant casing
- **#43** Z1 zero dead code + Z2 casing
