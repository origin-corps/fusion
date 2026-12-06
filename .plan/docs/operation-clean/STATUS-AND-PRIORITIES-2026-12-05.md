# Fusion — Live Status & Priority Master (2026-12-05)

**Author:** AutoClaw session (D-55 report: `report/autoclaw-2026-12-05T04-44-47Z-read-three-opencode-sessions.md`)
**Basis:** live-verified repo/git/telemetry state on 2026-12-05 + full read of the three OpenCode sessions
(Draft `ses_dd461fa75ffeNgUUwRMYLE3PR8`, Iterative `ses_dc89932c7ffes85qGdOdhm1Af3`, Crash
`ses_dcdd76ec8ffe78mZXBoLej94ca`). Session claims are data; every repo/PR/Gate/test fact below was
re-verified live today. No fake green anywhere in this document.

---

## 1. Live state snapshot (verified 2026-12-05)

### Superproject (`origin-labs-ai/fusion`)
- Local `main` @ `eae6269` — **1 commit ahead of origin/main** (`afab670`), unpushed:
  `eae6269 docs(research): T3+OFP8 verification complete`.
- Dirty (uncommitted): `AGENTS.md` (+56, §6 rule registry), `.plan/docs/operation-clean/{DECISIONS,LADDER,PLAN}.md`,
  `.plan/pasted-content-*` (D-55 TODO-TREE rows), `.plan/telemetry/{DASHBOARD.md,gen_dashboard.py}`.
- Untracked: `AGENTS-RULES-INDEX.md`, `.plan/docs/operation-clean/KSHIFT-MODEL-SESSION-CAPTURE.md`,
  `report/` (all session reports), `research/ARCH07.md`, `bench_format_comparison.csv`, plus scratch
  artifacts (`models.lnk`, `repro.quant`, `test_adapter.quant`, `test_adapter_raw.fp32` — left uncommitted).
- Submodule pin: recorded pin `7f7018d`, checkout at `dfb125d` → pin diff **intentionally NOT committed**
  (points at an unmerged PR branch commit; landing the pin is blocked on PR #43 merge).

### Transformers (`origin-labs-ai/transformers` → origin-corps)
- Local HEAD = `dfb125d` on branch `feat/inferno-kernel-backends` — **content-identical to remote
  `feat/t-ks1-format-base-bits` and to `refs/pull/43/head`** (the branches got mixed by sessions, but
  HEAD == PR #43 head exactly). Merge-base with origin/main = `7f7018d`.
- **origin/main is 13 commits ahead** of PR #43's base (docker/CI repair wave: `d87200c`…`f5736b5`,
  incl. merged PR #40 era fixes + PR #42 arena merge). → **PR #43 needs a main-merge/rebase before it can merge.**
- **PR #43: OPEN, NOT merged** (origin/main does not contain `3027106`/`dfb125d`; verified via branch-contains + ls-remote, `gh` not authenticated in this shell).
- Other PRs (from remote refs): #39 merged, #40 merged (14/14 green), #41 `fix/gqa-head-count-divisibility`
  (head `ccf1e70`, open state unverified), #42 merged.
- Dirty tree: **29 modified files (+2482/−1053) + 57 untracked** — a mix of at least 8 separate tasks
  (see §3 commit division).
- Telemetry **Gate: RED — one verifier only: `staircheck.py` FAIL** ("no fake PPL; run full sweep on real
  weights + WikiText-2"). `verify_step1` (153 rows), `step2_fix2`, `step3`, `verify_step5` (65 checks) —
  all PASS. Gate is RED for an honest reason, not a broken check.
- Build dirs present: `build-norm`, `build-tks`, `build-adapters`. **Live verification this session (HEAD `dfb125d` + full dirty tree, `build-norm`): BUILD EXIT 0, `ctest` 85/85 PASSED, 0 failed (673 s real, incl. `test_fuzz_codec`).** The dirty tree is GREEN as a whole — every per-task split below must re-verify on its own branch before its PR opens.
- **Compute update (2026-12-05):** operator set up Kaggle + Colab (TPU + GPU) — staircheck real-PPL (T-KS5), V1/D-42 dominance, CUDA on-device verification, head-to-head, MTP speed are now UNBLOCKED. Scale-budget design for the `_0` MX points + D-59 bases locked in `MX-SCALE-BUDGET-PLAN.md`. Remaining work is implementation, not hardware.

---

## 2. Task completion matrix (live-verified where possible; % = honest estimate with stated basis)

Legend: ✅ done/verified · 🟡 partial (state given) · 🔴 blocked (external input) · ⚪ not started.

| # | Task | % | Status & evidence | What remains |
|---|------|---|-------------------|--------------|
| 1 | **CI track / Issue #12** | **100%** | ✅ PR #39 merged (empty-prompt fix); PR #40 merged 14/14 (P1 AVX512, P2 Clang, ASAN/UBSAN no-skip, math_avx2 OOB+beta*C, null-model, BOS, CodeRabbit); docker/CI repair wave merged (`f5736b5` tip) | Nothing (watch CI on future PRs) |
| 2 | **T-KS1 (format ladder 138 + format_base_bits)** | **~85%** | 🟡 `3027106`+`dfb125d` pushed as PR #43; test_mx_quarantine 100%, test_format/test_all fixed; **test_fuzz_codec still RED on the PR branch**; 12/12 review threads resolved (4 deferred) | main-merge + T-KS3 codec (below) + merge order |
| 3 | **T-KS3 codec (K_H +0.75, k_tier, Q_5, caps)** | **~75%** | 🟡 Current dirty tree **verified green this session: build EXIT 0 + ctest 85/85 incl. `test_fuzz_codec` (673 s)**; codec changes live in `block_codec.cpp` + `test_fuzz_codec.cpp` (uncommitted) | split-commit onto PR #43 branch, keep green, merge |
| 4 | **T-KS2 registry (LOCKED reconcile)** | **~60%** | 🟡 `format_is_locked`/`format_codec_available` + writer-rejection committed (dfb125d); full registry wave (RegFormat/find_closest_single for all new ids) in dirty tree | verify + commit |
| 5 | **T-KS4 MX-HA allocator** | **~50%** | 🟡 `mx_ha.{h,cpp}` + `test_mx_ha.cpp` exist untracked; never merged/CI-verified | verify + own PR |
| 6 | **T-KS5 staircheck** | **~70%** | 🟡 `staircheck.{h,cpp}` + `test_staircheck.cpp` + gate wiring exist; **dataset blocker FIXED (2026-12-05): real WikiText-2 on disk** (`transformers/models/wikitext2/wiki.{test,valid,train}.raw`, verifier sees it); remaining = measured full-sweep artifact (compute job — execution plan in §4-note; Colab/Kaggle unblocked) | full-sweep measured artifact (137+ adjacent pairs × real model; per-sample PPL) |
| 7 | **T-KS6 `.quant` SHA256 (D-45)** | **~55%** | 🟡 `test_quant_sha256_tag.cpp` exists untracked | verify + own PR |
| 8 | **T-KS7 bench infra** | **~50%** | 🟡 `bench/bench_kshift.cpp` exists untracked | verify + own PR |
| 9 | **T-KS8 LADDER regen** | **~70%** | 🟡 `scripts/gen_ladder.cpp` + superproject `LADDER.md` modified; 137-vs-138 unresolved | ruling + regen + PR |
| 10 | **Operation Clean (S/L/T/Q/Z/R)** | **~95%** | ✅ S1-S4, L1-L7, T1, Q1-Q2, Z1-Z3, R1-R6 closed (recorded + committed `eae6269` and earlier); Gate RED only at staircheck | V1 full dominance + staircheck sweep |
| 11 | **Converters any→any (`.quant` hub)** | **~70%** | 🟡 4 converters verified working (safetensors→quant, gguf→quant pre-existing; `quant_to_safetensors`+`quant_to_gguf` built+run); `convert_matrix`+`quant_convert_any`+readers (Q2_0/Hadamard/MTP/qwen35) in dirty tree; real 7.9 GB model conversion never completed | verify, commit, real-model conversion |
| 12 | **CLI / TUI (`transformers-cli`/`-tui`)** | **~75%** | 🟡 sources untracked (`tools/transformers_{cli,tui,launcher}.cpp`, install script); built + iterated in `.ztmp/cli-adapters-test`; banner fixed per user feedback; never committed/CI-verified | commit + PR + installers per OS |
| 13 | **`.github`/`.devops` llama.cpp parity** | **~30%** | 🟡 33/110 files (19→25 `.github` + 8 `.devops`); untracked scaffolding: 6 issue templates, labeler/labels, 6 new workflows, `.github/actions`, Makefile/SECURITY/CODEOWNERS/CMakePresets/CLAUDE.md/editorconfig/clang/pre-commit/flake8/.devops | ~77 more template items + triage label applied remotely |
| 14 | **Release pipeline (48 artifacts + `fusion-server`+`transformers` packages + `nightly-tag.txt`)** | **~40%** | 🟡 `release.yml` (3-OS + SHA256SUMS + source) exists + `nightly-tag.txt` untracked; no 48-artifact matrix, no packages, no per-run preview numbering | full matrix + packages + numbering |
| 15 | **Model/engine (Q2_0-mtp runnable)** | **~45%** | 🟡 model downloaded+header-verified (7.91 GB GGUF v3, 866 tensors); GGUF→`.quant` Q32 streaming conversion + dynamic `Qwen35Engine` (`blk.*`/GDN/SSM) in dirty tree; **real run EXIT=0 but correctness/parity NOT claimed**; llama.cpp reference PPL 20.62 (Qwen3.5-0.8B-Q8_0) vs my-engine synthetic 711362 (NOT comparable) | correct conversion (1.75 BPW target `Q_1_K_H`/`Q_MX_1_K_H`), tokenizer, parity, real-PPL |
| 16 | **MTP wiring** | **~60%** | 🟡 `mtp_draft_model.{h,cpp}` + `test_mtp_draft_model.cpp` + `SpeculativeDecoder` wiring in dirty tree; NumPy verify 4.3e-6; **no speed win yet (ratio 1.0; sequential verify)** | batched verify + trained MTP + measured speedup |
| 17 | **V1 / D-42 dominance** | **~50%** | 🟡 one real measured run (866/866 tensors, 138+10 formats, equal-BPW losses FP16/Q32); NOT 5-class, NOT PPL-bootstrap, NOT named industrial baselines | full D-42 protocol |
| 18 | **Vulkan GEMM (`GPU_VULKAN::gemm`)** | **~80%** | 🟡 real SPIR-V implemented+measured (9.94 GFLOPS, err 2.38e-07, realonly green) — but `vulkan_gemm.comp`+`vulkan_gemm_spirv.h` are **untracked**, work uncommitted | commit + PR + CI verify |
| 19 | **GPU_VIRTGPU / GPU_WEBGPU GEMM, CUDA baseline, 32x** | **0%** | ⚪ honestly UNMEASURABLE on this host (no virgl/venus, no Dawn/wgpu, no NVIDIA) | hardware/runtime or GPU CI runner |
| 20 | **fusion-imatrix** | **~35%** | 🟡 `tools/fusion_imatrix.cpp` exists untracked; concept defined; no quality numbers (94-99.99% targets unproven) | implement + calibrate + measure |
| 21 | **ATTENTION-ARCH-07** | **~5%** | 🟡 user-designed; `research/ARCH07.md` captured; no concrete spec/C++; needs MoE model (current model is dense) | spec → prototype → 3-arm benchmark |
| 22 | **QuantumFusion (C++)** | **~10%** | 🟡 D-48 brand/design in `.plan`; no C++ implementation | design → implement |
| 23 | **Docs/dash/telemetry regen** | **~90%** | 🟡 dashboard regens clean except staircheck; DECISIONS/INDEX/LADDER/PLAN updates uncommitted (this turn commits them) | keep regen after every change |
| 24 | **Quality Iteration (D-61)** | **0%** | ⚪ planned wave — spec + acceptance criteria locked (`QUALITY-ITERATION-PLAN.md`): every format ≥ ~94% floor, ≤ ~99.99%+, strictly monotonic per +0.25 BPW | caps for 153 formats + fusion-imatrix saliency + staircheck monotonicity (Colab-unblocked) |
| 25 | **Sunforge native low-bit pre-training (D-62)** | **0%** | ⚪ methodology declared (D-62, operator artifact): native ~1.75/~2.00 BPW from initialization — no PTQ, no fake-quant QAT, no FP master weights; `.qckpt` checkpoints (D-63); TRC/TPU research proposal | discrete low-bit optimizer research (open, measured not assumed) + native-training loop + `.qckpt` wire spec; flagship scope D-65 (`SUNFORGE-EXECUTIVE-SUMMARY.md`) |

### Open rulings needed from user (block T-KS8/Gate/PR-merge completeness)
0. **D-41 bar tension (discovered 2026-12-05 during staircheck diagnosis):** the ≥0.5% relative-PPL
   bar applies to EVERY adjacent pair — at the top of the ladder (e.g. 23.75→24.00 BPW) a 0.5%
   PPL improvement is likely unsatisfiable even with perfect data → the staircase could never go
   green at high BPW. Needs an operator ruling: keep 0.5% everywhere, scope the bar per-family,
   or define a smaller bar for high-BPW pairs. NOT weakened silently; verifier stays honest-RED
   until ruled + data.
1. **137 vs 138** `FORMAT_COUNT` (D-34/D-38 vs live code+`ladder.json`).
2. **D-40 vs `Q_1_K_H` id=73** (uniform 1.75 LOCKED vs D-40's `Q_MX_1_K_H`-only 1.75).
3. **D-35 quarantine set** (14-MX only vs LOCKED set) + registry-skip contract.
4. **raw-73 legacy remap versioning** (no wire version tag).
5. **MX full-grid id layout** doc-vs-code mismatch.

---

## 3. Commit division plan (as granular as the mixed tree honestly allows)

### Direct to superproject `main` (user-ordered today — docs/reports/rules/telemetry only)
| Commit | Contents |
|--------|----------|
| C1 `docs(plan): live status & priority master 2026-12-05` | this file |
| C2 `docs(rules): numbered rule registry + D-55 report rule` | `AGENTS.md`, `AGENTS-RULES-INDEX.md`, `DECISIONS.md` append, pasted-content rows |
| C3 `docs(plan): K-shift model-session capture, ARCH07, LADDER/PLAN, bench data` | `KSHIFT-MODEL-SESSION-CAPTURE.md`, `research/ARCH07.md`, `LADDER.md`, `PLAN.md`, `bench_format_comparison.csv` |
| C4 `docs(telemetry): dashboard regen + generator update (Gate RED: staircheck honest-blocked)` | `DASHBOARD.md`, `gen_dashboard.py` |
| C5 `docs(report): D-55 session reports (OpenCode Draft/Iterative/Crash + AutoClaw load)` | `report/` |
| C6 (already committed, unpushed) | `eae6269 docs(research): T3+OFP8 verification complete` |
| **NOT committed (deliberate)** | `transformers` pin diff (points at unmerged PR commit), `models.lnk`, `repro.quant`, `test_adapter*.quant/fp32` (scratch artifacts), `code/models.lnk` |

### Transformers — per-task branches + PRs (D-33; the dirty tree is split per file/hunk)
| Branch / PR | Commits (each independently buildable+tested before PR) |
|-------------|----------------------------------------------------------|
| **PR #43 continuation** (`feat/t-ks1-format-base-bits`, rebase onto origin/main first) | K1: T-KS3 codec + fuzz caps (`block_codec.cpp`, `test_fuzz_codec.cpp`) · K2: T-KS2 registry reconcile (`format_registry.*`, `adapter_core.cpp` writer paths) · K3: leftover pins/docs |
| `feat/vulkan-gemm` | V1: `vulkan_gemm.comp` + `vulkan_gemm_spirv.h` + `gpu_compute_vulkan.cpp` + `backend.cpp` gemm case + `test_backends_realonly.cpp` |
| `ci/cuda-t4-ptx` | W1: `gpu_compute_cuda.cpp` sm_30→sm_75 |
| `feat/converters-any-to-any` | X1: `quant_to_safetensors`/`quant_to_gguf` tools + CMake · X2: `convert_matrix`+`quant_convert_any`+readers (`gguf_min.h`, `gguf_bridge.*`, `safetensors_bridge.cpp`, `tools/convert.cpp`) |
| `feat/qwen35-engine` | Y1: dynamic `Qwen35Engine`+tokenizer (`qwen35_engine.*`, `qwen35_tokenizer.*`) · Y2: MTP draft model + speculative decoder |
| `feat/t-ks4-mx-ha` | Z1: `mx_ha.*` + test |
| `feat/t-ks5-8-staircheck-sha256-bench-ladder` (or 4 separate PRs) | Z2: staircheck · Z3: sha256 tag · Z4: bench_kshift · Z5: gen_ladder + LADDER |
| `feat/transformers-cli-tui` | L1: cli/tui/launcher sources + install script + fusion_imatrix |
| `chore/ci-templates-parity` | T1: `.github`/`.devops` scaffolding + root template files + `nightly-tag.txt` + release.yml 48-matrix follow-up |
| **Branch protection note** | shared files (`backend.cpp`, `CMakeLists.txt`, `adapter_core.cpp`) need hunk-level staging per branch; each branch must build + pass `ctest` before its PR opens |

---

## 4. Priority order — kya pehle, kya baad mein

- **P0 (sab kuchh unblock karta hai):**
  1. PR #43 ko origin/main ke 13 commits ke saath merge/rebase karke green karna (T-KS3 codec verify ke saath) → merge (order chahiye).
  2. Transformers dirty tree ko upar wale branches mein split-commit karna (kaam loss-proof ho jaayega, PR-per-task possible).
  3. Superproject main docs commits + push (aaj ho raha hai).
- **P1 (core ladder):** T-KS4 MX-HA → T-KS6 SHA256 → T-KS7 bench → T-KS8 LADDER (ruling ke baad) → T-KS5 staircheck **full-sweep execution** (dataset ✓ on disk; remaining = measured artifact — run plan: llama.cpp baseline per-sample PPL + our `.quant` ladder conversions + per-sample NLL runs, incremental content-hash accumulation per D-41 until 100%; Colab/Kaggle compute now available; NOTE: verifier stays honestly RED until the FULL sweep — no partial-pass claim, no D-41 weakening).
- **P2 (engine/model):** converters real-model conversion (1.75 BPW) → Qwen35Engine correctness → MTP batched verify + speed → my-engine real-PPL + head-to-head → **Quality Iteration caps + 94% floor (D-61, `QUALITY-ITERATION-PLAN.md`)** → **Sunforge native low-bit pre-training + `.qckpt` (D-62/D-63, TPU/TRC)**.
- **P3 (infra/brand):** `.github`/`.devops` parity → release 48-artifact pipeline + packages → CLI installers → fusion-imatrix quality targets → V1 full D-42.
- **P4 (research):** ATTENTION-ARCH-07 spec → QuantumFusion C++ → Vulkan VIRTGPU/WEBGPU/32x (hardware-dependent, honestly UNMEASURABLE abhi).
- **Har P0/P1 step ke baad:** telemetry regen (Gate honest state) + D-55 report.

## 5. Honest limits
- `%` figures are evidence-based estimates, not verified metrics; "verify" items mean build+ctest on that exact tree, which has NOT yet been run per-branch.
- `gh` unauthenticated in this shell → PR states derived from git refs (branch-contains + ls-remote); #41's open/merged state and PR #43's live check status not fetched today.
- Staircheck/Gate will stay RED until real weights + WikiText-2 PPL sweep — that is the honest blocker, not a failure to hide.
