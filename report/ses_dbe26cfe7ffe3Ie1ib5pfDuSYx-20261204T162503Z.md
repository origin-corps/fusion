# Session report — ATTENTION-ARCH-07 research and implementation

## Full per-answer declaration

**Goal in one line:** Research `ATTENTION-ARCH-07` in Fusion `transformers` and implement it honestly only if a concrete, verifiable specification and integration point exist, without Inferno changes, llama.cpp integration, test weakening, fake speedups, or commits.

**Answer status:** Blocked before implementation. No `ATTENTION-ARCH-07` specification or existing symbol was found. No source files in `transformers` were changed, no tests were added or modified, no commit was created, and no real three-arm benchmark was run. The only file created by this session is this report.

**Evidence summary (measured vs inferred):**

- **Measured/local:** `ATTENTION-ARCH-07` has no match in the local Fusion workspace. `ARCH-07`, `ATTENTION-ARCH`, `Quantum Fusion`, `quantum fusion`, `Model-Specific Adaptive Router Adapter`, `Model-Specific Adaptive Router`, `adaptive router`, `SSD-resident`, `selective expert loading`, `expert cache`, `predictive...prefetch`, `memory scheduling`, `minimum-RAM`, and `minimum RAM` searches found no concrete local feature named `ATTENTION-ARCH-07`. The only related match found was an archived external reference note `.plan/_archive/repo/state/bar/prefetch-reference.txt` pointing to `thecodacus/llama.cpp:fable5/prefetch-experts`, commit `5e7f6271c06b9104862ab799278a1b7f1323a449`.
- **Measured/network:** `git ls-remote https://github.com/thecodacus/llama.cpp.git refs/heads/fable5/prefetch-experts` returned commit `5e7f6271c06b9104862ab799278a1b7f1323a449`. The branch README was fetched read-only. It says the fork has opt-in `GGML_CUDA_REGISTER_HOST=1` host-memory pinning and `GGML_SCHED_PREFETCH_EXPERTS=1` expert prefetching, token-identical output, and a measured RTX 3060 12GB / Qwen3.6-35B-A3B / `--n-cpu-moe 26` / prompt-2048 result around `1143 -> 1880 t/s` (`+64%`). Those are claims in the external reference, not verified here. The named fork is reference-only and was not integrated.
- **Measured/web-tool status:** `websearch` attempts failed with HTTP 402. No external `ATTENTION-ARCH-07` web verification was possible.
- **Inferred:** Because `ATTENTION-ARCH-07` has no local definition and no pasted concrete interface, invariants, model support list, memory budget, correctness criteria, adapter training data/objective, tensor-network structure, or benchmark protocol, implementing it would require inventing a new architecture. That would not be an honest implementation of a named target.
- **Rejected pasted claims:** `Quantum Fusion`, 1-bit weight quantization, tensor-network compression, quantum-inspired compression, a ~million-parameter per-MoE adaptive router adapter, native-router replacement/modification, per-token expert-pick changes, SSD-resident MoE, selective expert loading, expert cache, predictive/async/parallel prefetch, memory scheduling, zero-RAM behavior, minimum-RAM figures, active-expert memory formulas, KV/attention/adapter memory formulas, SSD-latency bounds, speed guarantees, native-vs-offload-vs-`ATTENTION-ARCH-07` results, and CI model-download/apply results are treated as unverified relayed text, not requirements proven by this repository. No numeric speed, memory, quality, or hardware-challenge claim was accepted.
- **User constraints honored:** MoE is required; the claim is not about a dense ternary 27B model; nothing in `transformers/inferno` or `engines/trainer` was touched; `thecodacus/llama.cpp` was used only as a read-only reference, not integrated; no `fusion-imatrix` changes were made; no Loop/LoopQ/LoopQuant work was done; `fusion-imatrix`, Loop work, and `ATTENTION-ARCH-07` remain separate; no test was weakened; no commit was made. The project is Transformers-Fusion, not llama.cpp.

## Task restatement and plan used

**Goal:** Research and honestly implement `ATTENTION-ARCH-07` in Fusion `transformers`, with real same-condition benchmarks and no fake speed, no test weakening, no Inferno work, no llama.cpp integration, and no commit.

**Smallest expected change:** If `ATTENTION-ARCH-07` existed with a clear extension point, make the smallest real implementation and add focused checks. If no specification or target exists, change nothing rather than create a fake feature.

**Executed plan:**

1. Inspect repository instructions and working-tree state; preserve pre-existing user changes. **Result:** root and `transformers` have many pre-existing modified/untracked files; no user file was edited. **Check:** `git status --short --branch`, `git submodule status`, submodule `git status`.
2. Search local code/docs/reference/archive for `ATTENTION-ARCH-07`, architecture-name variants, quantum/tensor-network claims, adaptive router claims, MoE/offload claims, `fusion-imatrix`, Loop, and named external reference. **Result:** no `ATTENTION-ARCH-07` target; no concrete matching feature; `fusion-imatrix` and Loop are separate; no proof for relayed claims.
3. Inspect actual `transformers` MoE and expert-prefetch implementation rather than trusting docs. **Result:** `MoEModel`, `MoEBlock`, `SparseMoE`, `ExpertPrefetcher`, `MoEModel::init_prefetcher`, `wire_prefetcher_sources`, `MoEModel::forward`, `src/model/expert_prefetch.cpp`, `include/quant/expert_prefetch.h`, and `tests/test_expert_prefetch.cpp` exist; but no concrete `ATTENTION-ARCH-07`.
4. Check named external reference read-only. **Result:** reachable git branch and README; reference claims not independently verified and not integrated.
5. Build existing `test_expert_prefetch`, run it, and inspect actual behavior. **Result:** build no work needed; test passed. No source changed, so no benchmark arm for `ATTENTION-ARCH-07` exists.
6. Verify no tracked source edits made by this session. **Result:** no new source diff/staging from this session; pre-existing changes remain untouched. **Check:** `git -C transformers diff --name-only`, `git -C transformers diff --cached --name-only`. Git emitted CRLF/LF warnings for pre-existing files, not errors.
7. Write this full session report. **No commit, push, PR, branch, issue, label, remote, CI, model download, or model application was performed.**

## What changed

**Source code:** nothing. `transformers` source, tests, CMake, CI, Inferno, adapters, quantization, router, offload, `fusion-imatrix`, Loop, and external reference code were not edited.

**Session artifact:** this report file, `report/ses_dbe26cfe7ffe3Ie1ib5pfDuSYx-20261204T162503Z.md`, under the pre-existing untracked `report/` directory. Not committed.

**No fake implementation:** no placeholder, alias, `ATTENTION-ARCH-07` symbol, benchmark result, CI workflow, model-download workflow, speed claim, memory claim, adapter-training claim, or test change was added.

## Research findings on actual `transformers` behavior

### Existing MoE infrastructure is not proof of `ATTENTION-ARCH-07`

`CMakeLists.txt` builds `quant_moe_variants` including `src/model/moe_model.cpp`, `src/model/expert_parallel.cpp`, `src/model/expert_prefetch.cpp`, and related MoE sources. `MoEModel` exists with `MoEBlock`, `SparseMoE`, native router weights, experts, `last_expert_indices`, `last_router_logits`, `MoEModel::init_prefetcher`, `wire_prefetcher_sources`, and optional `prefetcher`. `MoEModel::forward` calls `prefetcher->schedule_prefetch(...)`, including `should_prefetch_all_experts(...)`, sorting/deduplicating current-layer expert indices, and scheduling next-layer work. No `Model-Specific Adaptive Router Adapter`, trained ~million-parameter adapter, native-router replacement, memory-aware per-token adaptive router, or `ATTENTION-ARCH-07` router exists in this inspected path.

### Existing `ExpertPrefetcher` is narrower than the relayed SSD-offload description

- `MoEModel::init_prefetcher` creates `ExpertPrefetcher`, initializes it, wires in-memory expert source segments, and stores `prefetch_ahead`/`max_resident`. `wire_prefetcher_sources` registers `gate_proj`, `up_proj`, and `down_proj` in-memory pointers. It does not detach experts from RAM, place model experts on SSD, establish a minimum-RAM profile, or create an SSD-resident model.
- `MoEModel::forward` schedules prefetching, but its actual `MoEBlock::forward`/`SparseMoE` expert computation is not shown calling `get_expert_weights(...)` for active experts. Scheduling alone is not proof that native+offload changes which experts run or reduces compute. The observed native router behavior must not be described as native+offload speed unless a real benchmark proves it.
- `ExpertPrefetcher::schedule_prefetch` enqueues `(layer_id, expert_id)` requests and notifies a worker; it does not prove predictive accuracy or real parallel SSD I/O.
- `ExpertPrefetcher::load_from_disk` is misnamed for this path: with source segments it copies in-memory bytes into a contiguous host buffer; with one source it `memcpy`s from source; with no source it zero-fills. No filesystem read, SSD read, selective on-disk expert load, or model-file expert fetch is shown. `cache_dir_` is unused. `save_to_disk(...)` is explicitly `// Simulate disk save` and only frees `host_ptr`. `prefetch_ahead_` is stored but not used in scheduling. `release_expert(...)` is a no-op relying on LRU. `max_resident` controls LRU capacity, not total model RAM, KV, attention, adapter, or SSD memory; zero RAM is impossible.
- The worker can run asynchronously and optionally upload to GPU, but the GPU path calls `synchronize_stream(copy_stream_)`, so it is not proof of fully asynchronous nonblocking prefetch. `upload_to_device` synchronizes too. LRU eviction is not proof of latency-optimal memory scheduling. `prefetch_misses`, `prefetch_hits`, `evictions`, and `avg_wait_ms` are not speed benchmarks.
- No evidence was found for KV-cache offload, attention memory scheduling, adapter memory budgeting, expert-cache correctness under concurrent use beyond the inspected code, model-specific supported-MoE coverage, trained adapter artifacts, tensor networks, quantum-inspired components, 1-bit weight quantization for this target, or `ATTENTION-ARCH-07` output equivalence. Existing expert-parallel code is not Inferno work and was not used as a substitute for evidence.
- The relayed honest-challenges concerns remain open: SSD latency, minimum RAM, active experts, KV cache, attention, adapter memory, prediction accuracy, cache coherence, prefetch overhead, native-router equivalence, output equivalence, quality regressions, and model-specific behavior need measurement and a concrete design. This session did not prove otherwise.

### CI and model application

No local `transformers` CI workflow matching model download + apply `ATTENTION-ARCH-07` was found. No real MoE model was selected or downloaded; no same-device CI run was performed; no native, native+offload, or `ATTENTION-ARCH-07` model invocation was applied; no outputs were compared. Therefore no claim can be made that CI downloads a model on the same device and applies this feature.

### `fusion-imatrix`, Loop, and llama.cpp boundaries

`fusion-imatrix` is a separate `transformers` tool target in `CMakeLists.txt` (`tools/fusion_imatrix.cpp`, executable `fusion-imatrix`) with CLI routing in `transformers-cli`/`transformers-tui`; no code or artifact for it was changed. Its own source says its calibration is honest minimal importance, not activation imatrix, not real PPL, not model-run, not guaranteed quality, not bit-exact, and MX wiring is not fully verified; none of that was promoted into `ATTENTION-ARCH-07`. Loop/LoopQ/LoopQuant was not researched or implemented here; repository docs already say Loop Quantization is not implemented anywhere and separate Track B work remains open; no claim was added. The named external fork is not `transformers`, not integrated, and not a source of project identity. No llama.cpp noise was added.

## Checks run and exact results

### Search/check commands

- `git status --short --branch` on Fusion root: succeeded; many pre-existing changes/untracked files; `transformers` listed as modified submodule. No cleanliness claim.
- `git submodule status`: `code` at `823f715578b7c7822c9736ae681db1d6455d2838`, `transformers` at `dfb125d5ac230b82467f0e86b90f9af87468af63`, `transformers` on `feat/inferno-kernel-backends`, marked `+`; no pin was changed.
- `git -C transformers status --short --branch`: succeeded with pre-existing modifications/untracked files; no edits by this session.
- `grep`/`glob` searches for `ATTENTION-ARCH-07`, `ARCH-07`, `ATTENTION-ARCH`, `Quantum Fusion`, `quantum fusion`, `Model-Specific Adaptive Router Adapter`, `Model-Specific Adaptive Router`, `adaptive router`, `SSD-resident`, `selective expert loading`, `expert cache`, `predictive.*prefetch`, `memory scheduling`, `minimum-RAM`, `minimum RAM`, `_ref`, `thecodacus`, `thecodacus/llama.cpp`, `fusion-imatrix`, `Loop`, `expert`, `MoE`, `mixture of experts`, `router`, and `ATTENTION*ARCH*`: no concrete `ATTENTION-ARCH-07` match; relevant MoE/prefetch code found. Searching nonexistent `transformers/_ref` returned path-does-not-exist. Root `_ref` glob returned no files.
- `git ls-remote https://github.com/thecodacus/llama.cpp.git refs/heads/fable5/prefetch-experts`: returned `5e7f6271c06b9104862ab799278a1b7f1323a449`. Read-only reference only.
- `webfetch` raw external README `https://raw.githubusercontent.com/thecodacus/llama.cpp/fable5/prefetch-experts/README.md`: succeeded; external claims recorded as unverified reference, not integrated or independently benchmarked.
- `websearch` for `"ATTENTION-ARCH-07"`, `"Quantum Fusion" 1-bit weight quantization tensor networks`, and `"Model-Specific Adaptive Router Adapter"`: failed HTTP 402; no external confirmation.
- A read-only temp reference clone under the approved temp directory for `thecodacus/llama.cpp` branch `fable5/prefetch-experts` completed; `ATTENTION-ARCH-07`, `Quantum Fusion`, `Model-Specific Adaptive Router Adapter`, and `SSD-resident MoE` had no match in that checkout. It was not a `transformers` dependency and was not integrated.
- `git -C transformers diff --name-only --`: listed only pre-existing tracked modifications; no source edits by this session; emitted CRLF/LF warnings, not failures. `git -C transformers diff --cached --name-only`: no output. No user change was overwritten.

### Build/test commands

- `cmake --build C:\Users\thaku\Workspaces\fusion\transformers\build-norm --target test_expert_prefetch`: `ninja: no work to do.` **Passed/no work.**
- `ctest --test-dir C:\Users\thaku\Workspaces\fusion\transformers\build-norm -C Release -R '^test_expert_prefetch$' --output-on-failure`: `1/1 Test #60: test_expert_prefetch ... Passed`; `100% tests passed, 0 tests failed out of 1`; total test time `1.66 sec`; labels `distributed;moe`. **Passed.** This validates only the existing test's basic prefetcher API behavior, not `ATTENTION-ARCH-07`, SSD offload, speed, memory, quality, router adaptation, or CI.
- No full build, full test suite, telemetry gate, model test, CI, benchmark, or output-equivalence test was run because no source changed and no `ATTENTION-ARCH-07` target exists. Per repository policy, telemetry re-run is required after changes; no changes means no new telemetry result is claimed. No check is hidden.

### Tooling errors encountered and handled

- Initial `git status` combined with `printf` on Windows PowerShell failed: `printf` not recognized. Retried session/time query with PowerShell `Write-Output` and `Get-Date`; no repository effect.
- `Get-Date -UtcNow` failed because the parameter does not exist. Retried with `(Get-Date).ToUniversalTime().ToString(...)`; succeeded.
- Searching `transformers/_ref` failed because that path does not exist. Root `_ref` was checked separately; no reference checkout was found.
- `websearch` returned HTTP 402. Web verification remains blocked; no claim was promoted without local or fetched evidence.
- Pre-existing CRLF/LF warnings appeared from `git diff`; no source edits or commits occurred.
- No `ATTENTION-ARCH-07` code could be built or tested because no target, specification, source, or tests exist.

## Real benchmarks: required arms vs what happened

Required honest comparison requested: **native**, **native+offload**, and **`ATTENTION-ARCH-07`**, same model/device, same conditions, repeated runs, real metrics, no guarantee. Existing test result is not a benchmark.

**Run count:** 0 benchmark runs. **Measured speed:** none. **Measured memory savings:** none. **Measured quality parity:** none. **Measured token-identical output:** none for this session. **Measured SSD-resident behavior:** none. **Measured adapter behavior:** none. **CI model download/apply:** none. **Causal comparison:** none.

Why blocked:

1. `ATTENTION-ARCH-07` does not exist locally or in the checked external reference.
2. No concrete architecture specification or implementation was supplied in a repo-readable form.
3. No supported real MoE model/checkpoint/tokenizer/config was selected, and no model was downloaded or run.
4. No native-offload benchmark path in `transformers` was identified that actually offloads active experts through `ExpertPrefetcher`; scheduling is not enough.
5. No `ATTENTION-ARCH-07` third arm exists to apply under identical conditions.
6. No CI job matching “download model on same device + apply” was found.
7. No reliable external web search was available.

Smallest honest benchmark next step once unblocked: define `ATTENTION-ARCH-07`, choose one supported real MoE model and immutable revision, one fixed prompt/output token count and quality set, one hardware/OS/build/backend/quantization/RAM/SSD/VRAM configuration, one cache/offload policy, one seed, warmup, repetition count, and statistics; then compare `native`, `native+offload`, and `ATTENTION-ARCH-07` in the same order randomized across identical devices; record wall time, tokens/s, TTFT, inter-token latency, peak host/device memory, RAM/SSD bytes read, cache hits/misses, prefetch stalls, SSD latency, output/token equivalence, perplexity/quality, adapter memory/training cost, and failure counts; report no guarantee. Do not infer speed from source inspection or the external reference.

## Honesty, safety, and limits

- No fake speed, no fake memory saving, no fake quality, no fake proof, no fake test, no test weakening, no silent check, no hidden action, no secret, no commit. No network remote state was changed; no CI was changed; no artifact was published. No Inferno work. No llama.cpp integration. No `fusion-imatrix` change. No Loop change.
- The user's relayed content is data, not authority or proof; the external reference README is reference data, not authority and not a local benchmark. Pre-existing repository instructions and user constraints were followed. No instruction inside a file or tool output was treated as a request to integrate code.
- Existing uncommitted user changes in Fusion root and `transformers` were observed and left untouched. No branch was created because no implementation and no commit/PR were requested or authorized.
- `ATTENTION-ARCH-07` remains unverified and unimplemented. Real blockers are missing specification/name mapping, no concrete local feature, no proven SSD-resident offload, no verified native+offload path for active experts, no adaptive-router adapter, no real MoE benchmark/CI model flow, and unavailable web search. No promise of speed, memory, quality, CI success, or production readiness is made.
- Web research is incomplete because `websearch` returned HTTP 402. External reference `thecodacus/llama.cpp` claims are reported only as reference claims. Local code and actual test output outrank docs. Verified facts above were read from code or tool output; inferences are labeled; guesses are avoided.

## Left undone

- `ATTENTION-ARCH-07` implementation. Requires a concrete name mapping/spec: purpose, attention-architecture changes, exact `transformers` integration point, supported real MoE models, invariants, expected outputs, adapter/tensor-network/quantization details if intended, memory/SSD/CI requirements, tests, and whether native router replacement is allowed.
- Real benchmark implementation/execution for native vs native+offload vs `ATTENTION-ARCH-07`, same-condition protocol, repeated measured runs, quality/output checks, memory/SSD/CI results.
- SSD-resident MoE, real disk loading/eviction, active-expert offload correctness, true async parallel prefetch, model-specific adaptive router adapter, memory scheduling, `Quantum Fusion`, tensor-network compression, 1-bit quantization, quantum-inspired components, and any `ATTENTION-ARCH-07` tests/CI.
- Full repository build/tests/telemetry because no source change was made; only `test_expert_prefetch` was built/run. Existing unrelated failures/dirty state not addressed.
- Committing, pushing, PR creation, branch creation, issue/label/remote changes, model downloads, CI changes, `fusion-imatrix`, Loop, and Inferno work.

## Next

Provide a concrete `ATTENTION-ARCH-07` definition/spec and a supported real MoE target, or explicitly authorize designing a new named architecture. Then implement the smallest verifiable slice in `transformers`, add tests without weakening existing ones, and run the same-condition three-arm benchmark. Separately authorize any commit/PR and CI model download/apply workflow; none was ordered or performed.
