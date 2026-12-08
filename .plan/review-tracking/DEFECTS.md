# Fusion Workspace — Defect Tracker
Master list. Ek bhi item fix hone bina nahi chhodna. Updated: 2026-10-17

## A. Review findings (workflow wf_ce1d51d7-91d)
Status legend: [ ] pending · [x] fixed · [~] verified-not-a-bug

### A1. Confirmed by cluster reviewers (57 findings captured)
Full JSON extract: see findings.json (generated from journal). Severity summary so far:
- critical: 4 | high: 18 | medium: 28 | low: 7
- Verification status: PENDING (verifiers died on 429; resume running)

Key critical/high (partial — full list in findings.json):
- [~] CRIT code/packages/cf/src/mad/utils/advanced-memory.ts:427 addToHot() hard-hang — section H: source path retired from the shipped CodeFusion tree (revalidated 2026-12-08).
- [~] CRIT code/packages/cf/src/mad/core/god-runtime.ts:3015 unbounded discussion loop — section H: source path retired.
- [~] CRIT code/packages/cf/src/mad/core/god-runtime.ts:3679 VerificationEngine Math.random() — section H: source path retired.
- [x] CRIT transformers/src/codec/block_codec.cpp:401 sc_f[256] stack overflow (n>8192) — FIXED: the stack array is a heap vector sized per block (block_codec.cpp:403 records the old overflow); verified live 2026-12-08.
- [x] HIGH transformers/src/tokenizer/bpe_tokenizer_bpe.cpp:511 unvalidated vs/len — FIXED: UnigramTokenizer::load read-checks and bounds vocab size, piece length, log-prob and id; corrupt files throw. Regression: test_tokenizer test_unigram_corrupt_load.
- [x] HIGH transformers/src/model/transformer.cpp:363 GQA kh OOB — FIXED: Attention ctor validates num_heads/num_kv_heads/head_dim and divisibility; KV heads are derived from the returned tensor. Regression: test_transformer test_gqa_rejects_non_divisible_heads / test_gqa_non_divisible_throws.
- [x] HIGH transformers/src/inference/inference_paging.cpp:263 pool size wrap — FIXED: InferenceMemoryPool ctor validates block_size/num_blocks (invalid_argument / overflow_error); alloc() returns nullptr at capacity. Regression: test_inference_pool.
- [x] HIGH transformers/src/model/kv_cache.cpp:876 mutex race — FIXED: append validates K/V shapes and head counts; async disk paths hold async_mtx_ through flush_to_disk_locked(). Regression: test_transformer test_kv_append_head_mismatch_throws.
- [x] HIGH transformers/src/inference/generator.cpp:242 empty prompt underflow — FIXED: StreamingGenerator fails closed before the forward; num_tokens_generated()==0. Regression: test_streaming_empty_prompt.
- [~] HIGH code-fusion BYOK cost/budget/recursion (byok.ts:417) — section H: source path retired from the shipped tree.
- [~] HIGH god-runtime.ts:5878 Gauntlet simulated — section H: source path retired.
- [~] HIGH god-runtime.ts:5264 Production gate fabricated — section H: source path retired.
- [~] HIGH god-runtime.ts:401 stream failure -> empty success — section H: source path retired.
- [~] HIGH god-runtime.ts:2146 StateManager rejects legal configs — section H: source path retired.
- [~] HIGH god-runtime.ts:928 EventBus listener leak — section H: source path retired.
- [~] HIGH settings:621 concurrent edit loss — section H: source path retired.
- [~] HIGH home-paths:102 migration stranding — section H: source path retired.
- [~] HIGH hooks-claude-code:270 infinite stop — section H: source path retired.
- [~] HIGH cordis-host-runner:210 orphan fiber — section H: source path retired.
- [~] HIGH cordis-client-runner:182 wedged transition — section H: source path retired.
- [~] HIGH cordis-host-runner/guard.ts:685 sandbox escapable — section H: source path retired.
- [~] HIGH web scaffold.ts:898 Windows no-op — section H: source path retired.
- [x] (medium/low list: findings.json) — RECONCILED 2026-12-08 against
      findings_verified.json: 44 confirmed (6 critical / 13 high / 25 medium; 23 code-fusion,
      21 transformers) + 21 unverified_low (never confirmed; not defects). Code-fusion 23 are
      retired-path [~] per section H. Transformers 21 revalidated live: fixed/retired items and
      still-open items are enumerated in section A2 below — nothing was silently dropped.

### A2. Transformers confirmed findings — live revalidation (2026-12-08)

Fixed/retired since the original audit (verified in source):
- rope_avx2 stride-by-4 corruption — FIXED: stride is 8 with a scalar tail
  (src/math/simd_math.cpp, rope_avx2).
- gemv_avx2 horizontal reduction dropping the upper lane — FIXED: both 128-bit
  halves are folded before the hadd chain (src/math/simd_math.cpp:434-441).
- QUANT_SANITIZE dead option — FIXED: wired to -fsanitize flags in
  cmake/compiler.cmake (Clang/GNU branches).
- Dockerfile shipping no server — FIXED: `server` stage copies quant_server as
  entrypoint; healthcheck probes the binary (no fake-healthy).
- scripts/cross_platform_check.sh, scripts/coverage.sh, scripts/make_dist.sh —
  RETIRED: paths absent from the repo (scripts/ now holds only gen_ladder).
- VisionTransformer batch-drop path — RETIRED: no vision transformer source in tree.
- DDP Bucket uninitialized fields (UB) — FIXED as UB: fields default-init
  (`size = 0`, `numel = 0`).
- DDP allreduce Bucket.numel never assigned — FIXED 2026-12-08: build_buckets now
  sets .numel alongside .size (src/trainer/ddp.cpp).
- ASYNC DDP self-deadlock — FIXED 2026-12-08: async_sync_loop no longer locks
  async_mutex_ before calling sync_gradients() (which locks it in ASYNC mode).
- build_linux.sh silently skipping missing binaries — FIXED 2026-12-08: missing
  expected binary now FAILs the script.
- bench_industry_real missing <cfloat> — FIXED 2026-12-08: FLT_MAX failed every
  Linux/macOS release build once adapters entered the default build (D-2);
  reproduced in WSL with release args, fixed, full build green.
- hf_streamer bearer token on popen command lines — FIXED 2026-12-08: headers now
  travel via a temp curl -K config (deleted after the run); URLs shell-quoted and
  scheme-joined correctly at all three popen sites.
- Servers bound INADDR_ANY with permanently-open auth — FIXED 2026-12-08:
  HTTPServer/quant_server default to loopback bind (--host opt-in, IPv4-literal
  validated, fail-loud) and gained --auth-token / QUANT_AUTH_TOKEN wiring with a
  401 gate; Dockerfile fusion-server stage passes --host 0.0.0.0 explicitly.
- GNU -march=native — FIXED 2026-12-08: removed (host-ISA baking / SIGILL class);
  SIMD selection stays with the QUANT_AVX2/AVX512 options like the Clang branch.
- AGI flywheel shell execution — FIXED 2026-12-08: all compile/run paths now exec
  argv directly (fork/execvp POSIX with process-group kill on timeout;
  CreateProcess + JobObject containment on Windows). A full OS sandbox
  (userns/seccomp/container) remains future hardening, not a silent gap.
- ZeRO unshard_gradient clone-as-allgather — FIXED 2026-12-08: now throws (the
  class owns no process group, so no honest all-gather exists there);
  shard_gradient validates rank/world_size (was div-by-zero) and documents
  remainder-to-last-rank.
- quant_config.h "never included" — VERIFIED NOT A BUG 2026-12-08: included by
  tools/transformers_cli.cpp (QUANT_VERSION_*), installed for SDK consumers, and
  staged into XCFramework headers by release.yml. Earlier grep missed tools/.
- Release-pipeline breaks found by live runs 2026-12-08 — ALL FIXED and verified
  by published release b24 (40 assets): bench_industry_real <cfloat> (above);
  AVX512-without-FMA target mismatch (probe FMA bit + compiler flag bundle +
  matrix defines, arch/compiler commits); windows-rocm HIP SDK staging (scripted
  AMD EULA POST download, silent install, versioned-DLL canonical staging);
  SYCL FP32/FP16 real kernels (P2); s390x 26.04 sysroot builds (CPU+zDNN).
- update-readme-docs workflow always-red — FIXED 2026-12-08: counter script was
  deleted with scripts/ (3832542) while the workflow kept invoking it; script now
  embedded in the workflow, provenance grep scoped to README/docs (it previously
  matched the PR template's own prohibition text). First green run 48068055668;
  README refreshed 85 -> 89 tests by the script itself.

Still open (tracked, not hidden — fix tasks, in severity order):
- [ ] MSVC branch still force-defines __AVX2__ (cmake/compiler.cmake MSVC block);
      Clang/GNU paths are probe/option gated.
- [ ] linear_forward_fp8 transposes+requantizes weights on every forward (perf).
      Safe caching needs weight versioning in Tensor (in-place training updates
      would silently stale a ptr-keyed cache) — do not cache until that lands.

## B. Quantization quality defects (measured, 2026-10-17)
Source: test_format_audit + test_fuzz_codec + bench_industry_real + source audit

- [x] Q-1 Q_12 plain encoder suboptimal scale fit — FIXED: shared true-MSE golden-section
      scale search landed (D-12). Measured 2026-12-08: Q_12 68.14 dB @n=256 audit (was
      41.45); real-weight bench Q_12 80.14/80.25 dB.
- [x] Q-2 Q_6 same issue — FIXED by the same D-12 fit; measured 32.66 dB @n=256 (was 31.08).
- [x] Q-3 Q_3 same issue — FIXED by D-12; measured 13.11 dB @n=256 (was 11.91).
- [x] Q-4 Q_G_12 budget formula — VERIFIED: test_wire_budgets checks every live
      format x 15 sizes (odd tails included) against exact ceil(bpw*n/8): 380 checks,
      0 failures; test_format_audit (sizes 8/31/33/255/256/1024) 0 violations.
- [x] Q-5 Q_12_K_L/M/H — FIXED: plain Q_12 now uses the same true-MSE fit class
      (D-12); K tiers use genuine effort search keyed off format id (D-11), not the
      name string. Real-weight bench 2026-12-08: Q_12_K_L/M/H = 80.60/81.51/81.51 dB
      at 12.25/12.50/12.75 BPW (K_M/K_H tie at 12-bit; D-41 staircheck owns the
      adjacent-pair significance gate and is honestly RED/NO_DATA until data lands).
- [~] Q-6 MX mixes far behind plain at same BPW — RESOLVED BY OPERATOR DECISION D-13:
      the MX family is QUARANTINED (14 ids invalid; test_mx_quarantine). No competitive
      claim is made; exact per-256w budgets are still enforced. Promotion is PLANNED
      QUALITY-ITERATION wave work (D-61), not a silent fix.
- [x] Q-7 Q_G_12 worse than Q_G_8 — FIXED: no inversion. Real-weight bench 2026-12-08:
      Q_G_8 54.70/60.20 dB vs Q_G_12 80.14/80.25 dB (corpora 1/2).
- [x] Q-8 Q_G_16_K_* claimed 16.00 vs 16.5 wire — FIXED: format_bpw/name/wire agree
      at 16.5; test_wire_budgets asserts name==nominal==wire for every live format
      (380 checks, 0 failures).
- [~] Q-9 MX 16-vs-12 inversion — same D-13 quarantine resolution as Q-6; the MX
      family is experimental and not claimed competitive.
- [x] Q-10 BitNet comparison bench printed FALSE claims — FIXED: victory text is
      data-driven from the measured BPW; hardcoded strings removed
      (src/adapters/tools/bench_bitnet_comparison.cpp). No new format built (F-0).
- [x] Q-11 Ternary wire format — DELIVERED via D-02/D-40: Q_1_K_M is pure ternary
      at exact 1.50 BPW (renamed from Q_1_K_H by D-36); test_ternary_tail pins
      ceil(1.5n/8) for n=1..512. Measured vs [ref] BitNet b1.58 (1.58 BPW):
      18.55 vs 16.36 dB (+2.19 WIN) and 21.56 vs 20.84 dB (+0.72 WIN). No separate
      Q-11 format (operator cancelled it).
- [x] Q-12 Q_1 vs BitNet 1-bit — MEASURED on real weights (bench_format_comparison,
      2026-12-08): Q_1 16.36 dB vs [ref] Binary 1-bit 8.10 dB = +8.26 WIN; second
      corpus 19.52 vs 13.82 = +5.70 WIN.

## C. Bench honesty / measurement
- [x] C-1 bench_bitnet_comparison hardcoded % claims — FIXED with Q-10: measured BPW drives
      every verdict string; no hardcoded percentages remain.
- [x] C-2 test_format_audit PSNR floors too lax — FIXED: test_format_audit is now a strict
      multi-size BPW/NaN audit (sizes 8/31/33/255/256/1024 x 4 distributions; full blocks
      exact to 1e-4, tails <= one byte; non-finite decode = failure). Per-format PSNR
      regression floors live in test_wire_budgets (measured floor - 3 dB margin) and now
      fail the process (the old unconditional exit-0 silent check is gone).
- [x] C-3 bench_industry_real missing high-BPW bands — FIXED: bench_industry_real is retired;
      bench_format_comparison covers every valid format (138) including Q_12/Q_24/high-BPW
      bands, the quarantined MX table, and measured [ref] baselines.

## D. Environment / build
- [x] D-1 bench_industry_real build broken: RegFormat::Q1_5/QG_1_5/Q6_K_M no longer exist (fixed 2026-10-17)
- [x] D-2 CMake QUANT_BUILD_ADAPTERS=OFF by default — FIXED: adapters/tools removed from
      EXCLUDE_FROM_ALL and CI configures -DQUANT_BUILD_ADAPTERS=ON (ci_full.yml). Full build
      now compiles every adapter tool; two latent breaks exposed and fixed: quant_refcheck
      (undeclared meta_ shard map + missing json_parser link) and bench_full (clang-cl
      min/max macros -> NOMINMAX).

## E. External audit findings (user-supplied, 2026-10-18 — STALE-ISH but problems live)
Source: parallel audit session with CSV evidence (bench_format_comparison.csv, 224 rows).

### E1. Industrial head-to-head (measured, matched BPW): 12/14 WIN
- WIN: Q16>FP16 (+16/+18), QG8>Q8_0 (+0.74/+0.62 narrow), QG6>Q6_K (+1.53/+2.48),
  QG4>Q4_K (+17.8 BUT hollow — ref reimpl is weak at 17-18dB, real llama.cpp not validated),
  Q1.5>BitNet b1.58 (+1.29/+0.79), QG1>Binary (+8.65/+6.47)
- LOSS concentrated:
  - [~] E1a MX family CATASTROPHIC — QUARANTINED per D-13 (14 invalid ids;
        test_mx_quarantine); no competitive claim is made. Promotion is PLANNED
        QUALITY-ITERATION wave work (D-61).
  - [x] E1b 8-bit K-variants lose on real data — FIXED: K tiers are genuinely different
        (real-weight Q_G_8_K_L/M/H = 54.85/54.88/54.88 dB vs Q_G_8 54.70; wire 8.25/8.50/8.75).
        Residual -2.48..-3.44 dB vs [ref] Q8_0 (8.50 BPW) remains reported under D-42
        nearest-point methodology; no silent claim.
  - [~] E1c INT8 uniform @8.125 — NOT A DEFECT: 8.125 is an off-grid industrial point;
        the ladder is exact .0/.25/.50/.75 (D-06/D-37) and comparison uses the nearest
        live points Q_8_0 (8.00) / Q_8_K_L (8.25) per D-42.
- CSV integrity: K_H/K_M/K_L bit-identical (10 rows same MSE), ref rows have encode==decode timing
  (analytic estimates, not measured), Q32 psnr clamped 100 while lossless.

### E2. BPW truth
- [x] code-vs-claim FIXED (format_bpw() = wire-truth, audit 0 violations)
- [x] E2a name-vs-wire 27 GAPS — FIXED: zero name-vs-wire gaps project-wide.
      test_wire_budgets asserts name == nominal == wire for every live format (380 checks,
      0 failures); test_format_audit reports 0 BPW violations across sizes/dists. Layouts
      were fit down to the name (D-03), not renamed up to the wire.
- [x] E2b QG6/QG_6_K tail 1-byte overrun — FIXED: the dead Q6K encoder path (file-static
      quant_6k/dequant_6k with zero references) was removed entirely with its helpers; the
      fuzz "+1 tail allowance" is gone and the strict ceil(bpw*n/8) budget is enforced by
      test_fuzz_codec + test_wire_budgets (0 overruns).
- [x] E2c test_format_audit weak — FIXED: multi-size (8/31/33/255/256/1024) x 4 distributions,
      1e-4 exact on full blocks, tails <= one byte, non-finite decode = failure; PSNR regression
      floors are enforced by test_wire_budgets and fail the process.

### E3. Provenance: borrowed names, own code
- [x] E3a provenance — FIXED (actionable parts): K tiers key off format id and use genuine
      effort search (D-11); the false "L<M<H search depth" comment is gone; tier bodies are
      split; README now states the production codec implements its own encoders and that
      external formats appear only as [ref] bench rows / attributed adapter bridges. Shared
      layout families are D-04 design, not borrowed internals.
- [x] E3b registry bugs — FIXED: parse_format_name is a strict lookup that throws on unknown
      names; the 9 half-GRP ids are remapped explicitly in format_compat.h; no half-GRP -> Q1
      collapse, and plain Q_MX_* ids no longer fold into QG_MX_*.
- [x] E3c README false external-scheme claim — FIXED: the "No external quantization schemes"
      sentence is gone; README now states the production codec implements its own encoders and
      that external formats appear only as [ref] benchmark rows and attributed adapter import
      bridges (GGUF/GGML, BitNet, binary baselines).
- [x] E3d Q4_K hollow-win note: adapter can't even import Q4_K (gguf_bridge.h:13 unsupported) while
  bench ref claims +17.8 dB. Stop citing until real llama.cpp validated. (recorded)
- Production code theft NOT proven: encoders own (lattice/affine/compound/quad-mix), bench refs
  quarantined with [ref] label (bench_format_comparison.cpp:140-266), adapter attributed + honest-fail.

## F. USER RULES (2026-10-18, binding — follow exactly)
- [x] F-0 Q-10 and Q-11 dropped by user — HONOURED: no separate Q-10/Q-11 format was built;
      ternary's home is Q_1_K_M (D-02/D-40). The Q-10 honesty bug was still fixed because
      shipping false claims violates §4 (no new format added).
- [x] F-1 L/M/H rule — IMPLEMENTED via D-01 (base id = exact .0; +.25/+.50 tiers) and D-36
      (K_L = +.25, K_M = +.50, K_H = +.75 new tier). Base Q_1 = 1.00 binary, 1.25 and 1.50
      tiers are genuinely different codecs; pinned by test_tier_order + test_wire_budgets.
- [x] F-2 Format count — DONE: the live ladder is 138 formats (not padded); retired and
      quarantined ids are not encodable, and every live name is real.
- [x] F-3 Master PLAN — DONE: every E1/E2/E3 + B + A item is tracked and was executed
      task-by-task through Operation Clean (P0-P5, KS1-KS8); this file carries the terminal
      resolution for each item.

## G. OPERATION CLEAN — final rules (user, 2026-10-18, supersedes where conflicting)
- [x] G-1 Binary: Q_1 = binary, EXACT 1.0 BPW — VERIFIED: test_wire_budgets name==nominal==wire
      for every live format (0 failures); test_fuzz_codec strict budget.
- [x] G-2 Ternary — DONE: Q_1_K_M is pure ternary at exact 1.50 BPW (renamed from Q_1_K_H
      by D-36; D-40 updates the home name). test_ternary_tail pins ceil(1.5n/8) for n=1..512.
      No separate Q-11 format (F-0 honoured).
- [x] G-3 M tier: 1.25 BPW = Q_1_K_L exact; quality ordering Q_1 (binary) < Q_1_K_L < Q_1_K_M
      pinned by test_tier_order (strict NMSE below b=24 on every corpus block).
- [x] G-4 GRP families — DONE: Q_G_* follow the same base/K_L/K_M/K_H tiers; test_tier_order
      covers plain and GRP families at every rung.
- [x] G-5 **ZERO BPW violations project-wide** — DONE: test_format_audit 0 violations
      (sizes 8/31/33/255/256/1024 x 4 distributions), test_wire_budgets 380 checks 0 failures,
      test_fuzz_codec strict budget with no tail allowance. No ruler-rename tricks: layouts
      were fit down to the names (D-03).
- [x] G-6 Operation name: **Operation Clean** — DONE for the G/E/F/B scope: every item carries
      a terminal resolution (fixed, verified-not-a-bug, operator-quarantined D-13, or
      operator-cancelled F-0). The A-section medium/low tail is reconciled in A2; its
      still-open transformers items are tracked there explicitly, not hidden.

## H. CF plan R4–R6 status — 2026-10-27 (new CodeFusion tree)

Path revalidation of every CF R4–R6 finding in this file against the shipped tree
(`fusion/code/packages`, `apps/cli/packages`; `node_modules`/`dist` excluded):

- `packages/cf/src/mad/**`, `god-runtime.ts`, `advanced-memory.ts` → **absent**
- `byok.ts`, `cordis-host-runner.ts`, `cordis-client-runner.ts` → **absent**
- `home-paths.ts`, `hooks-claude-code.ts`, `web scaffold.ts` → **absent**

Verification command: `rg -l "Gauntlet|god-runtime|VerificationEngine|advanced-memory|BYOK" packages apps --glob '*.ts'`
returns only `packages/ui/src/i18n/locales/en-US.ts` (a BYOK settings label).

Conclusion:

- [~] R4 CF criticals (advanced-memory hard-hang, god-runtime discussion loop, VerificationEngine
      `Math.random()`) — not a bug in this tree: the MAD runtime replaced by the CodeFusion agent
      CLI does not ship these modules.
- [~] R5 CF highs (BYOK budget/recursion, Gauntlet/Production gate fabrication, EventBus leak,
      cordis fiber/transition/sandbox findings, settings concurrent-edit, home-paths migration,
      hooks infinite stop, web scaffold Windows no-op) — same: source paths retired.
- [~] R6 CF mediums — same: source paths retired.

These are marked verified-not-a-bug for the shipped distribution, not "fixed". Re-open only if
the legacy CF agent runtime is reintroduced; the findings remain valid for `cf-old/`.
Revalidated 2026-12-08: the shipped tree still does not contain these modules.

## I. Real-world inference gaps — operator-deferred queue (recorded 2026-12-08)

**Operator order (2026-12-08):** quoted external analysis below is recorded now and
implemented ONLY when the operator says so ("baad me jab mai bolunga tab karenge").
Execution priority when opened: (1) the declared-but-undefined attention variants,
(2) tokenizer unification, (3) DynamicBatcher real-tokenizer wiring, (4) GGUF
plug-and-play runtime via adapter/third_party runtime. Claims re-verified live
2026-12-08 (transformers @ be45c1c):

- [x] **I-1 Undefined attention variants — DONE 2026-12-08** (transformers
      `2d50c4b`): real definitions landed in src/inference/inference_attention.cpp
      (shared core: projections optional via additive set_weights, KVCache
      append/get_all resolution sized by KV heads, exact-repeat GQA expansion,
      causal sliding window, standard ALiBi slopes). Regression suite
      tests/test_attention_variants.cpp covers shared-KV identity, GQA expansion
      means, SWA window means, ALiBi bias values, and incremental-vs-full cache
      equivalence. (A latent Tensor numel()==1-on-default trap found en route is
      documented in code; emptiness is tested via data().)
- [x] **I-2 Tokenizer unification — DONE 2026-12-08** (transformers `a697b50`):
      InferenceEngine::load now resolves model-dir/tokenizer.json
      (Qwen35Tokenizer) first, then embedded GGUF tokenizer, then legacy
      <model>.vocab, failing only when none exist (message names both paths).
      Its config reader also only understood the legacy field-sequential
      layout, so no DenseModel::save file could ever load; it now accepts the
      canonical raw-struct block first (size-discriminated). json_parser.cpp
      moved into quant_tokenizer so consumers link without per-exe copies.
- [x] **I-3 DynamicBatcher char-level ids — DONE 2026-12-08** (transformers
      `a724403`): DynamicBatcher/EmbeddingEndpoint/Reranker accept
      set_tokenizer() and encode/decode through the real tokenizer (byte ids
      only as documented fallback). extract_hidden_state now sizes its KVCache
      by KV heads and reshapes the flat Embedding output to {1,S,hidden}
      (previously embed()/score() threw "reshape: size mismatch" on ANY model).
      Same KV-heads sizing fixed in DenseModel::forward's two self-allocated
      cache sites (model.cpp) — GQA forward was broken there too.
- [x] **I-4 GGUF plug-and-play runtime — DONE 2026-12-08** (transformers
      `43b123b`): adapters::load_dense_from_gguf parses GGUF v2/v3 metadata +
      tensor infos, gates on llama architecture and the bridge-supported
      dequant set (F32/F16/Q4_0/Q4_1/Q5_0/Q5_1/Q8_0/Q8_1/Q2_K/Q6_K/Q2_0;
      Q4_K/Q5_K/Q8_K/IQ fail loud by name), maps llama names onto
      DenseModel's strict layout (tied lm_head fallback), and strict-assigns
      via the extracted DenseModel::load_weights_from_map.
      adapters::load_model_any dispatches by GGUF magic; wired into
      InferenceEngine::load (+ embedded-tokenizer fallback), quant_infer,
      quant_server, quant_serve. The unmeasured "~40-45% more
      compute-efficient" claim in load()'s error string is removed.
      Remaining GGUF gap: Q4_K/Q5_K/Q8_K/IQ dequantizers in gguf_bridge
      (tracked under I-5-style per-type work; loader rejects them honestly).
- [~] **I-5 GPU backend completeness — AUDITED 2026-12-08, gaps remain.**
      Per-backend verdicts (wrapper + impl evidence, direct-read):
      REAL pass-through: CUDA, Metal, SYCL (new DPC++ kernels), DirectX,
      HIP (gemm hiprtc-JIT + elementwise; gemv + layernorm added 2026-12-08
      in `9aafbfd` — on-device execution still pending ROCm hardware),
      RPC, ZenDNN, OpenCL.
      PARTIAL: Vulkan — elementwise dispatch code is real but the shipped
      SPIR-V blobs fail structural validation (compute_ready()=false ->
      every op throws fail-loud); gemm/gemv/softmax/norms have no shaders.
      Fix = regenerate valid SPIR-V blobs + missing shaders (tracked here).
      THROW-ONLY (honest stubs, wrappers refuse to fake): CANN (null
      descriptors), OpenVINO (CPU triple-loop impl), VirtGPU (CPU stub,
      no virgl), WebGPU, MUSA, Hexagon (no HVX kernels), ZDNN (host CPU).
      Remaining queue, one backend at a time with on-device evidence:
      Vulkan blob regeneration, then CANN/OpenVINO/Hexagon real kernels.
      No backend may claim availability without executed kernels (D-07).
