# Implementation Plan 2027 — the full completion programme

Operator order (2026-12-31, restated 2027-01-01): "Kuchh bhi bachna nahi
chahiye; jo cheej add karenge wo har cheej finalized, polished, tested
chahiye hogi." Target: the complete engine and superproject, including the
millions-of-LOCs expansion, the remaining security audits, and every open
track. This page is the master implementation plan; the 2026-12-31 completion
plan keeps the formats/archives/audit ledger, this page turns it into ordered
waves with LOC budgets, acceptance gates, and operator inputs.

> Uncommitted by operator order: this plan and the session archive stay in the
> working tree; no report or plan file is committed unless the operator asks.

## 0. The standard (unchanged, binding)

Every slice is DONE only when all four hold, with command + output + file:line:

1. Code complete — no stub, no TODO, no "tracked, not implemented".
2. Tests exist and pass in CI — the full suite, never a weakened subset.
3. Docs state the shipped behaviour, not the plan.
4. Hardware claims have a real-device run (the Kaggle GPU lane).

Plus the standing orders: no CI run is ever cancelled; the grammar integration
test never runs locally; audits one at a time; OriginRouter is out of scope;
no Hinglish in the project; provenance in `THIRD_PARTY_NOTICES.md` only;
authorship Satyam Thakur with the Claude trailer.

## 1. Measured baseline (live, 2027-01-01)

| Fact | Value | Evidence |
|---|---|---|
| Own C++ lines | **439,308** (src 310,910 · include 36,714 · tests 82,686 · tools 8,998) | `wc -l` on the three trees, this checkout |
| Live formats | **156** live, 195 id slots (D-68 added Q_SPIRE_050/025, ids 191/192) | `transformers/include/quant/types.h:196` |
| GPU backend families wired | **17** (`src/backend/gpu_compute_*.cpp` + base) | directory listing |
| Arch model files | **151** (`src/model/arch/`) | directory count |
| Arch registry (slice branch) | 132 implemented / 25 pending / 27 upstream-excluded / Gptj / sentinel | Archs-B report `d5bf7e3`/`9c15799` (slice only — re-read live before starting W3) |
| Converters | 33/132 done, **99 untouched** | completion plan §2 |
| Security audits | **6/8 done** (wire, MX quarantine, JIT codegen, memory, concurrency, HTTP); 7-8 pending | audit commits `dd63f2fe`, `1d330cbe`, `fea464d5`, `9bf93706` |
| CI | 3 red, root causes confirmed, fix parked | KV self-deadlock, MSVC `__restrict__`, AVX-512 probe flags |
| CUDA | 17/17 PTX kernels valid on T4 (CUDA 13); first real GPU execution proven | Kaggle v11, `9f8fc5f7` |
| Telemetry gate | RED, honest (staircheck real-weights sweep pending, D-41/D-64) | dashboard |
| llama.cpp b13852 comparison | ~0.98M lines total; 576K in ggml backends alone | fetched and counted 2026-12-31 |
| Completion estimate | **+1.4M–2.2M additional lines**; total 1.9M–2.7M own code | grounded table in §5 |

## 2. Wave map (ordered, dependency-accurate)

Eight waves. Each wave is a series of slices; slices run one at a time per the
grind rule (one slice to 100% before the next), except where a slice explicitly
fans out to subagents with isolated worktrees and a single integrator.

```
W0  Unblock            CI 3 red → audits 7+8 → operator rulings sitting
W1  Kernel foundation  F1-F4 formats compute path (+ Draft Spark completion)
W2  Backends           C1-C6 real kernels, CPU SIMD depth, NVRTC
W3  Architecture depth B1-B3 IR ops → 25 pending builders → per-arch features
W4  Serving+convert    A2 vLLM port, A4 99 converters, G inference depth
W5  Multimodal         D MTMD encoders + 73 projectors
W6  Training           E FSDP/TP/PP real, LoRA family, eval, HPO
W7  Research           T4 Loop Quant (world-first), Loop Transformers, EIN,
                       speed track (DFlash → DSpine → NCM), Sunforge, .qckpt
W8  Product            UI CI+polish, 512-page publication, issues, releases
```

**Critical path:** W0 → W1 → W2 (CUDA family first) → W4 (vLLM scheduler needs
W1's kernel shapes) → W7 (Loop Quant rides W1). W3, W5, W6 branch off W1 and
can interleave with W2 once W1 lands. W8 is continuous but ships last.

## 3. Wave detail

### W0 — Unblock (days, not weeks)

| Slice | Scope | Acceptance | Est. LOC |
|---|---|---|---|
| W0.1 CI 3 red | KV self-deadlock fix; MSVC `__restrict__` handling; AVX-512 probe flags | full CI green on `main`, no cancels; the three failing legs quoted before/after | ~500 |
| W0.2 Audit 7 | Whole repository, no module excluded. Operator chooses executor: one focused subagent, or Claude directly (session-only context is never delegated) | verdict table ENFORCED/PARTIAL/BYPASSED per area, file:line, fixes applied + regression tests, full suite green | ~2,000 |
| W0.3 Audit 8 | Same shape as W0.2, starts only after 7 is fully closed | same | ~2,000 |
| W0.4 Rulings sitting | **DONE 2027-01-01** — P-1…P-10 ruled as D-72…D-81 (Grill park D-71) in the decision log | decision-log entries appended | docs |
| W0.5 Kaggle lane steady | CUDA-13-valid PTX done; next: replace embedded-PTX maintenance with runtime NVRTC (or keep a validated ISA ladder with a load-check at init). Lane stays green per push | per-kernel load probe green on T4 x2; race-free watcher | ~1,500 |

**W0 exit:** CI green, audits 7-8 closed with evidence, rulings recorded,
Kaggle lane stable. Only then do the big waves start burning tokens.

### W1 — Kernel foundation (F1-F4 + Draft Spark completion)

The formats gap is compute, not wire: 156 formats encode/decode correctly, but
only 3 kernel families (`gemv_quant`, `gemv_quant4`, `gemv_quant8`) run native;
everything else dequantizes to float. 156 formats collapse into ~20 kernel
shapes by bit layout. Scope:

| Slice | Scope | Acceptance | Est. LOC |
|---|---|---|---|
| F1 shape kernels | ~20 kernel shapes × {scalar, AVX2, AVX-512, CUDA} + bench harness | per-shape correctness vs scalar reference; measured GB/s + GFLOPS table; no regressions in `test_wire_budgets` | 100–160K |
| F2 SIMD dispatch | per-format dispatch table in the math layer (`math_avx2*.cpp` gains `case Q_*` dispatch), correct ISA gating under MSVC `/arch` and GNU `-mavx2` | dispatch test per format: SIMD path byte-identical to scalar; MSVC+Clang+macOS legs green | 40–60K |
| F3 parity | format × kernel parity test: all 156 formats round-trip through the compute path, not just the codec | `test_format_kernel_parity`: 156/156, 0 failures, in CI | 20–30K |
| F4 GPU proof | the Kaggle lane proves W1's CUDA path for each shape | per-shape on-device max-abs-err within tolerance; measured GFLOPS | 10–20K |
| D12 Draft Spark | QuantMagic edge cases, fusion-imatrix calibration integration, Fusion Attention per-backend kernels | edge-case matrix green; imatrix calibration wired to a real measurement; attention kernels pass F3 parity on CPU + one GPU family | 30–50K |

### W2 — Backends (the largest single wave)

Today 17 families are wired, most as loud-fail stubs; llama.cpp ships 576K
lines of real backend code. Order: CUDA → Vulkan → Metal/HIP → SYCL/OpenCL →
accelerator families → CPU SIMD depth.

| Slice | Scope | Acceptance | Est. LOC |
|---|---|---|---|
| C1 CUDA depth | real tiled GEMM (fp16/int8), flash attention, MoE gather/scatter; NVRTC or validated ISA ladder | on-device T4: correctness vs CPU reference + measured GFLOPS; no PTX regressions (per-kernel probe) | 30–60K |
| C2 Vulkan completion | moe_gather/moe_scatter_add/flash_attention shaders (currently CPU-fallback warn); SPIR-V validated | `spirv-val` clean; `test_backends_realonly` verdicts upgraded to numeric on this host | 10–20K |
| C3 Metal + HIP | real kernels per family | numeric verdicts on real hardware (Metal: needs a Mac runner or operator machine; HIP: needs AMD GPU) | 60–120K |
| C4 SYCL + OpenCL | real kernels | same | 60–120K |
| C5 Accelerator families | CANN, OpenVINO, Hexagon, ZDNN, MUSA, WebGPU, VirtGPU, RPC: real kernels where SDK/hardware exists, documented exclusion with license/feasibility evidence where it does not | each family either numeric-verified or excluded with a written reason, no silent stubs | 120–300K |
| C6 CPU SIMD depth | AVX-512, NEON, SVE, RVV, AMX per-dtype kernels | measured speedups vs current scalar/AVX2; parity tests | 80–150K |

### W2 slice order (D-97 budget: 1,048,630 lines; 17 families)

Executable order, each slice with its own branch and evidence gate:

| Slice | Scope | Hardware reality | State |
|---|---|---|---|
| **W2.1 Vulkan completion** | moe_gather / moe_scatter_add / flash_attention shaders (currently CPU-fallback warn); `spirv-val` clean | **This host** — VulkanSDK 1.4.363.0, on-device gemm proven 2.38e-07 | **STARTED** |
| W2.2 CUDA depth | tiled fp16/int8 GEMM, flash attention, MoE gather/scatter; NVRTC or validated ISA ladder | Kaggle T4 lane (proven, 16-18 GFLOPS) | pending |
| W2.3 CPU SIMD depth | AVX-512 / NEON / SVE / RVV / AMX per-dtype kernels + per-format dispatch (feeds W1 F2) | **This host** (AVX2; AVX-512 via CI runners) | pending |
| W2.4 OpenCL/SYCL depth | real kernels beyond current level | CI compile-only; runtime needs vendor GPU | pending |
| W2.5 Metal depth | MSL kernels | CI macOS legs compile; runtime needs Mac | pending |
| W2.6 HIP depth | HIP kernels | operator hardware (AMD GPU) needed | pending |
| W2.7 CANN/OpenVINO/Hexagon/ZDNN/MUSA/WebGPU/VirtGPU | real kernels OR documented exclusion (SDK/license/hardware evidence) per family | vendor SDKs absent — exclusion path unless operator supplies | pending (7 families) |
| W2.8 RPC/distributed backends | protocol depth | multi-host test | pending |

Rule (D-97 counting): a backend family counts complete only as REAL (numeric verdict on
its device) or EXCLUDED-WITH-EVIDENCE (written reason). No fake kernels, no silent stubs.

### W3 — Architecture depth

| Slice | Scope | Acceptance | Est. LOC |
|---|---|---|---|
| B1 IR ops | the missing ops blocking 25 pending builders: deepstack input, per-axis rope offsets, cross-attention, PLE hash-gather, `soft_max_ext`/`mean`/`log`/`argmax`, `arange`, HC composite ops | each op has a scalar reference test; `test_arch_executor` green under both TC=ON/OFF | 30–50K |
| B2 pending builders | the 25 pending archs, one slice each (Kimi, GLM5, MinimaxM3, Inkling2, Dflash, T5, SensenovaU1, Gemma3n, …) | builder + mock-graph test + registry counts updated; pending → 0 or named exclusion | 20–40K |
| B3 per-arch depth | 151 archs gain real feature coverage (MLA variants, GQA toggles, RoPE schemes, MoE routing, quant-aware fusions) beyond the ~188-line graph wiring | per-arch feature matrix; numeric two-step tests per family group | 60–90K |
| B4 arch tests | per-arch tests (151 × ~250) | registered in CI, full suite green | 35–40K |

### W4 — Serving and converters

| Slice | Scope | Acceptance | Est. LOC |
|---|---|---|---|
| A2 vLLM serving port | paged attention, continuous batching, scheduler | server throughput test: concurrent streams, paged-KV correctness, no leaks (ASAN) | 70–200K |
| A4 converters | the 99 untouched llama.cpp converters | per-converter round-trip fixture test vs the reference file; registry table updated | 30–60K |
| G inference depth | speculative depth, grammar JSON-schema path completion, OpenAI-compatible surface depth, MCP, tool sandboxing | per-feature tests + real serving run | 50–80K |

### W5 — Multimodal

| Slice | Scope | Acceptance | Est. LOC |
|---|---|---|---|
| D1 encoders | CLIP/SigLIP/ViT vision, Whisper/Mimi audio, video path | encode + cross-attention numeric tests vs reference fixtures | 100–180K |
| D2 projectors | the 73 MTMD projectors | per-projector load + forward test; harness counts updated | 50–70K |

### W6 — Training

| Slice | Scope | Acceptance | Est. LOC |
|---|---|---|---|
| E1 distributed | FSDP/TP/PP real implementations with NCCL/MPI all_reduce (today: shells, zero NCCL calls) | 2-process multi-node smoke test in CI (CPU gloo) + documented GPU run | 50–100K |
| E2 LoRA family | full LoRA/QLoRA variants, MoE trainer depth | parity of trainable-parameter math vs reference; loss-convergence smoke | 20–40K |
| E3 eval + HPO/NAS | real eval harness, real search loops | measured runs, no simulated gates | 30–60K |

### W7 — Research (world-first items last, rulings first)

| Slice | Scope | Depends on | Acceptance | Est. LOC |
|---|---|---|---|---|
| T4 Loop Quantization | Track B, world-first: looped-model quant at 1.0–1.5 BPW, shared weights + shared KV (P-4) | W1 kernels, P-1/P-2 loop design | measured PSNR/NMSE staircase + PPL on a looped model; never-claim discipline | 50–100K |
| Loop Transformers | G/S depth axis per P-1/P-2; T1.4 memos deferred until runnable | P-1..P-3 rulings | U-curve measured, exit distributions asserted | 30–60K |
| EIN | per-unit importance/decay + thresholded activation subset (P-5) | P-5 ruling | gate separation + forgetting benchmark wired to `continual_engine` | 20–40K |
| Speed track | DFlash → DSpine → NCM order (P-7); target: measured tok/s and encode/decode speed wins on the same T4 pair | rulings | before/after tok/s tables, same hardware, same model | 60–120K |
| Sunforge / .qckpt | D-62 discrete-optimizer research, D-63 checkpoint spec; **D-82/D-83: reference scale = 4T params on 256T tokens** (~6.1e27 FLOPs, ~3.4B H100-GPU-hours — documented boundary). Plan: scale-ready trainer (checkpoint sharding, resumable, deterministic shards) + discrete optimizer + .qckpt + data pipeline; proofs at the largest reachable scale (Kaggle T4 pair, then any operator cluster slice); corpus plan required for the 256T data wall (public text ~10-20T) | D-82/D-83 | spec + implementation + measured small-scale anchors + anchored projection; the full run itself is outside this machine and is never claimed as executed | 30–60K (+data pipeline) |

### W8 — Product

| Slice | Scope | Acceptance | Est. LOC |
|---|---|---|---|
| U1 glory-ui | CI workflow (none exists), remaining polish, Docker release cadence | CI green per push; release per tag builds one image | 5–15K |
| P-8 issues | close-with-pointer or triage the 35+60 open issues on the ruling | every issue closed-with-link or kept with live work named | docs |
| P-9 release line | UI DOWNLOAD line in every release (recommended) | verified in the next release body | docs |
| Publication | 512-page PDF + DOCX programme (T13) | exact page counts from a live build | docs |

## 4. Dependency and interleave rules

- W0 is strictly serial and strictly first.
- W1 before anything that needs native compute (W7 Loop Quant hard-depends on it;
  W4's scheduler is much cheaper after it).
- W2 C1 (CUDA) before C3-C5; each backend slice is independent once C1's
  harness exists.
- W3 B1 (IR ops) blocks B2's remaining builders; B3/B4 parallel after B1.
- Parallel fan-out allowed: one subagent per slice, isolated worktree
  (`_wt/<slug>`, branch `wt/<slug>`), single integrator merges serially with
  evidence review. Never two owners on shared files.
- Audits stay one-at-a-time, whole-repo, and never run in parallel with each
  other.

## 5. LOC budget (honest, grounded)

| Wave | Low | High | **D-97 4M allocation** |
|---|---|---|---|
| W0 | 6K | 8K | **14,848** |
| W1 (F1-F4 + D12) | 200K | 320K | **482,555** |
| W2 (C1-C6) | 360K | 770K | **1,048,630** |
| W3 (B1-B4) | 145K | 220K | **338,717** |
| W4 (A2/G/A4) | 150K | 340K | **454,716** |
| W5 (D1-D2) | 150K | 250K | **371,196** |
| W6 (E1-E3) | 100K | 200K | **278,397** |
| W7 | 190K | 380K | **528,955** |
| W8 | 10K | 30K | **37,120** |
| **Total additional** | **~1.2M** | **~2.5M** | **3,555,134** |

Measured baseline 2027-01-01: **444,866** own lines. Adding D-97's allocation:
**444,866 + 3,555,134 = 4,000,000 exactly** (delta 0, verified). The D-97
counting rule binds: a line counts only when functional, tested, documented;
no wave pads to hit its allocation — the ledger tracks achieved-vs-allocation
per wave and the final audited number is whatever genuine completion produces.

With today's 0.44M this lands the total at **1.65M–2.95M own lines** — the 2M
target falls inside the genuine completion band, without padding (measured
2026-12-31: ~1.4–2.2M additional; this table refines it per wave).

Realistic pace at the measured rate (~15–30K lines/week of tested code, as
stated to the operator on 2026-12-31): 12–36 months serial, 6–12 months with
parallel subagent fan-out per slice and an operator who keeps the lanes green.
The human is the brake, not a round count.

## 6. Evidence protocol (per slice)

1. Start: quote the live state (`git log -1`, format count, registry count)
   and name the worktree/branch.
2. Work: one slice to 100%; any bug found anywhere is fixed in the same slice
   with a regression test.
3. Prove: the exact commands, the exact outputs, file:line for every claim;
   full suite, not a subset; hardware claims on the Kaggle lane.
4. Land: integration review reads the diff and the evidence, then merges;
   PROGRESS.md gets one line; the completion-plan row is ticked.
5. Never: weaken a test, fake-green a gate, cancel a CI run, run the grammar
   test locally, or restore deleted operator files.

## 7. What the operator must supply (gates only the human can open)

| Gate | Needed | Blocks |
|---|---|---|
| ~~Rulings P-1…P-10~~ | **RULED 2027-01-01** — recorded as D-72…D-81 (Grill park = D-71). W7 is open. | — (closed) |
| Audit 7-8 executor choice | subagent or Claude directly | W0.2/W0.3 |
| Kaggle API lane | `kaggle.json` already supplied; keep the lane funded | all hardware proofs |
| Real hardware for Metal/HIP/NPU claims | a Mac runner / AMD box / vendor SDKs, or accept those slices stay "implemented + CI-tested" until hardware appears | C3/C5 verdicts |
| Push/tag orders | explicit per-order (no standing push authority) | every landing |

Rulings now in force (D-71…D-83): Grill parked; loop exit = U-curve then
learned gate; smallest G/S pair first; T1.4 memos deferred; Loop Quant =
shared weights + shared KV; EIN subset on the training stack; MX quarantine
stands; speed order DFlash → DSpine → NCM; issues close-with-pointer;
UI line in every release; refuse-always on quarantined formats; Sunforge reference scale = 4T params trained on 256T tokens (D-82/D-83) — measured anchors first, anchored projection only with them; 6.1e27 FLOPs recorded as a documented boundary, never an executed claim.

## 8. First action

W0.1 (the three CI fixes) starts now on the operator's word. Audit 7 starts
after W0.1 is green, with the executor chosen by the operator. Nothing in W1+
starts before W0 exits — that ordering is the discipline that keeps the
2M-lines target honest.

Cross-references: completion ledger `completion-plan-2026-12-31.md`; rulings
`../decisions-and-rules/pending-decisions-2026-12-31.md`; session history
`claude-session-archive-2026-12-11-to-2026-12-31.md`; grind queue
`../telemetry-and-planning/grind-dashboard-detail.md`.
