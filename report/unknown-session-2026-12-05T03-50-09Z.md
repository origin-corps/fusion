# Session report (D-55 / R-REPORT-001..007) — wire MTP `blk.64.nextn.*` + `quant::SpeculativeDecoder` + verify acceptance + speed honestly; NOT Inferno; no commit

- **Session ID:** unknown (`OPENCODE_SESSION_ID` env empty in this run; not fabricated)
- **Timestamp (UTC):** 2026-12-05T03-50-09Z
- **Repo:** Fusion superproject `C:\Users\thaku\Workspaces\fusion`, submodule `transformers` @ `feat/inferno-kernel-backends`, build `transformers/build-norm`
- **Task (verbatim user):** "wire MTP `blk.64.nextn.*` + `SpeculativeDecoder` + verify acceptance + speed honestly; NOT Inferno; no commit." + "You are a subagent spawned by another session."
- **Constraints honored:** NO commit / NO push / NO PR / NO branch / NO `.git` tampering / NO test weakening / NO faked numbers / NOT Inferno / no secrets read or written / no CLI-scope creep.

---

## 1. What I actually built (everything listed; nothing else claimed)

### New component `quant::MtpDraftModel` (NOT Inferno; inference-time drafting only; no training)

- **`transformers/include/quant/mtp_draft_model.h`** + **`transformers/src/inference/mtp_draft_model.cpp`**; added to `quant_speculative` in `transformers/CMakeLists.txt`.
- Implements **`quant::DraftModel`** → wired directly into the existing **`quant::SpeculativeDecoder`** (`quant_speculative`, `transformers/include/quant/speculative_decoder.h`, `src/inference/speculative_decoder.cpp`). It is NOT `quant::SpeculativeDecoder` in `inference_opt.h` (different `Model*` class) — the task-named `SpeculativeDecoder`, here `quant::SpeculativeDecoder` with `DraftModel`/`TargetModel`, is used.
- **Wires `blk.<N>.nextn.*`** (GGUF; `.weight`; **block N=64** on this 65-block model, `qwen35.nextn_predict_layers=1`):
  - `blk.64.nextn.eh_proj.weight` **[hidden=5120][2*hidden=10240]** REQUIRED
  - `blk.64.nextn.enorm.weight` **[5120]** REQUIRED
  - `blk.64.nextn.hnorm.weight` **[5120]** REQUIRED
  - `blk.64.nextn.shared_head_norm.weight` **[5120]** OPTIONAL → fallback `output_norm.weight`
  - `blk.64.nextn.embed_tokens.weight` OPTIONAL → fallback `token_embd.weight`
  - `blk.64.nextn.shared_head_head.weight` OPTIONAL → fallback `output.weight`, then tied `token_embd.weight`
  - (shared `output_norm.weight`, `output.weight`, `token_embd.weight`; `qwen35.layer_norm_rms_epsilon`→`norm_eps`, default 1e-6)
- **MTP forward `MtpDraftModel::step(h, e_tok)`** mirrors reference `_ref/llama.cpp/src/models/qwen35.cpp::graph_mtp` (`LLM_GRAPH_TYPE_DECODER_MTP`) exactly:
  `RMSNorm(enorm)||RMSNorm(hnorm)` → **concat `[e_norm ; h_norm]`, embedding FIRST** → `eh_proj` → (**injected `LayerFn`** for the block-N full-attention Qwen3.5 sub-layer: `attn_norm`+attn+residual+`attn_post_norm`+SiLU-FFN+residual; reference also wraps qwen35 attn with q/k RMSNorm + sigmoid output gate + RoPE + own KV; **NOT hardwired here**; no-op default) → **`RMSNorm(shared_head_norm || output_norm)`** → `h_out` (reference `t_h_nextn`, chained) → **shared head** (`shared_head_head || output.weight || tied embd`).
- **`h` semantic:** hidden passed to `hnorm` is **POST-`output_norm`** (reference main graph `res->t_h_nextn` = `RMSNorm(output_norm)(h_last_layer)`); chained step feeds back my post-`shared_head_norm` `h_out`.
- **`propose(context, k)`** = greedy self-speculation: `h_t = hidden_fn_(context)` (**injected `HiddenFn`**; `quant::DraftModel::propose` only receives token ids), embed `context.back()` (see honest gap below), chain k steps, argmax, feed `h_out` back. **Injected `HeadFn`** overrides shared head. `ready()` checks required tensors + `hidden_fn`. Malformed `LayerFn` output guarded → falls back to `inpSA`.
- **`load_gguf_nextn(path, layer=64, ..., load_shared)`** — minimal **GGUF v2/v3 reader** (magic `GGUF`, version, KV skip incl. arrays, `general.alignment`, tensor-info, offset) reading **ONLY `blk.<layer>.nextn.*` + `output_norm` (+ optionally shared `output.weight`/`token_embd`/`nextn.shared_head_head`/`nextn.embed_tokens`)**; **no full-file RAM**; `load_shared=false` reads dims only. Dequant **F32(0)/F16(1)/Q4_0(2)/Q2_0(42)**; Q4_0 block-32/18B nibble layout; **Q2_0 = PrismML stock type-42, block-64/18B, 2-bit LSB-first, `x=(code-1)*d`, codes {0,1,2,3}→{-1,0,+1,+2}, NOT "PQ2_0", NOT g128**; **honest hard error on missing tensor / size mismatch / unsupported type / truncated data; no partial success**; **Hadamard-unrotate NOT applied** (block-64 MTP tensors here are not in `prism.hadamard.weight_names`; caller's responsibility otherwise). Q2_0 layout verified against `_ref/llama.cpp` source + independent Python (`gguf-py` + `quants.dequantize`) here. 27B `token_embd`/`output.weight` NOT loaded by default (each ~5 GB FP32 dequant).
- **`quant::ModelTargetAdapter : quant::TargetModel`** wraps any `quant::Model` (`forward(ctx)`, last-position logits, fresh KV, F32 ids+positions). Verified **max_diff=0** vs direct `DenseModel::forward`. (`quant::Model` exposes no hidden → `hidden_fn` still separate; `quant::Qwen35Engine::last_h` is POST-output_norm + `logits`, `append_token`, `prefill`, `reset`, `truncate` seam for a full `Qwen35Target`, NOT hardwired.)
- **NOT Inferno:** no `transformers/inferno` edit; no Inferno training engine; `MtpDraftModel` uses no Inferno. (`quant_speculative` still **links `quant_inferno` (pre-existing)** and `speculative_decoder.cpp` still calls `inferno_hook_speculative_accept/propose/draft_length_tune` and reads `inferno_global().current_draft_k` **(pre-existing; NOT my change; NOT Inferno engine use; NOT removed)**.)
- **No CLI `--mtp` change.** `transformers-cli` `--speculative/--mtp` remains "accepted; NOT wired" because `quant::Model`/`DenseModel` exposes no hidden state and my engine cannot load this qwen35-27B model end-to-end (blocker below). Component-level wiring is done + verified; NOT claiming CLI MTP.

### Off-by-one FIX in existing `quant::SpeculativeDecoder::decode_step` (classic speculative verification)

**Found by honest verification:** `decode_step` queried `target.logits(context + draft[0..i])` (including `draft[i]`) and compared `draft[i]` to the model's prediction **after** `draft[i]`. **Measured: a PERFECT draft scored acceptance = 0.0000 and `generate()` output diverged from target-only greedy.** Fixed to classic verification: `target.logits(context + draft[0..i-1])`, compare `draft[i]`, reject→insert `sample(target)`, keep `sample_token`, keep KV `checkpoint`/`rewind_kv`→`truncate`, keep `total_*`, acceptance-window, `auto_tune`, `Theorem13`, `SmallBatchVerifier`, public API. 
- **After fix, re-measured:** perfect draft + perfect target `acceptance_rate=1.0000`, `generate()` == target-only greedy, `total_accepted==total_proposed`. Existing `test_inference_opt` (`FixedDraft`/`FixedTarget`, KV rewind) **still passes**. NOT test weakening.

---

## 2. Acceptance — VERIFIED honestly (nothing faked)

**Correctness (golden, independent):**
- `MtpDraftModel::step` == **independent naive reimplementation** (RMSNorm + concat + matvec + shared-head-norm + shared head), incl. `h_out`, injected `LayerFn`, `shared_head_norm→output_norm` fallback, tied-embd fallback, concat order `[e;h]`. (`test_mtp_draft_model`.)
- `MtpDraftModel::step` `h_out` == **independent Python NumPy + `gguf-py` reimplementation on REAL `blk.64.nextn.*`** from `transformers/models/Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf` (real Q4_0 `eh_proj` + F32 norms): **max abs diff = 4.3e-6**. 
- `ModelTargetAdapter` == `DenseModel::forward` (max_diff=0).

**Real `blk.64.nextn.*` extraction (READ-ONLY, no inference claim):** model `Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf`, 7,912,178,944 bytes, GGUF v3, **866 tensors / 52 KV**, `qwen35`, `qwen35.block_count=65`, `qwen35.nextn_predict_layers=1`, `qwen35.embedding_length=5120`, vocab `248320`, `qwen35.layer_norm_rms_epsilon=1e-6`, `qwen35.full_attention_interval=4`. `blk.64` = full-attention layer. `blk.64.nextn.*` = `eh_proj` Q4_0 `[5120,10240]`, `enorm`/`hnorm`/`shared_head_norm` F32 `[5120]` (+ block-64 `attn_*`/`ffn_*` Q4_0 + `*norm` F32; NOT Q2_0; NOT hadamard; NOT in `prism.hadamard.weight_names`); `output.weight`/`token_embd.weight` Q2_0 `[5120,248320]`, `output_norm` F32 `[5120]`. `load_gguf_nextn(...,64,load_shared=false)` → **hidden=5120 vocab=248320 eh_proj=52428800 enorm=5120 hnorm=5120 shared_head_norm=5120 output_norm=5120 eps=1e-06, all finite, enorm mean=0.5388**. Missing layer → honest failure. NOT `nextn.shared_head.head` in file (shared head = `output.weight`). NOT `nextn.embed_tokens` in file. (Matches prior verified session + reference llama.cpp `qwen35.cpp::load_block_mtp`.)

**Acceptance through `quant::SpeculativeDecoder` (synthetic harness, NOT real model):**
- `test_mtp_draft_model`: `MtpDraftModel` + `OneHotTarget`, draft forced==target → **k=3 proposed, 0 rejected, 3 accepted, acceptance_rate==1.0**; `generate(max_tokens=6)` → 6 tokens, acceptance==1.0. 
- control `PerfectSeqDraft` + perfect target → **acceptance=1.0000** (synthetic).
- **`MtpDraftModel` with synthetic random `nextn.*` tensors (no trained MTP, no block-64, no real target) → acceptance=0.0000** — my draft doesn't match a synthetic target. Honest.
- `SmallBatchVerifier`, `acceptance_rate`, `total_accepted/proposed`, `update_draft_k`, `Theorem13Result` exist; `SmallBatchVerifier::token_match`=argmax match. NOT claimed for real model.

**NOT verified acceptance on the real 27B model** (blocker §4). NOT claiming the model's trained MTP acceptance. **NOT 1.5–1.8×.**

---

## 3. Speed — MEASURED honestly; NOT a speedup claim

**No fabricated GFLOPS/tokens-s. NOT real-model speed. NOT head-to-head vs reference llama.cpp. NOT Inferno.** The model-card ~1.5–1.8× MTP claim is NOT inherited/measured.

**Measured on my engine + synthetic `CostTarget`** (deterministic perfect seq + real `V×H` matvec work per `logits`, `V=256 H=64 N=64 k=3`, 1 run):
- raw `MtpDraftModel` + `SpeculativeDecoder`, synthetic `nextn`: `acceptance=0.0000`, `target_calls=64`, generated=64.
- perfect-draft control: `acceptance=1.0000`, generated=64, **`target_calls=65` (greedy baseline = 64)**.
- **wall-clock:** greedy `0.0008 s` / **78546.9 tok/s** / `target_calls=64`; speculative `0.0342 s` / **1873.7 tok/s** / `target_calls=64` / acceptance=0.0000; **speedup = 0.024× (SLOWER); `target_call_ratio=1.0`.**
- **perfect-draft + `CostTarget` runs are synthetic; single-run; not statistically significant; NOT real-model.**

**Honest finding — `quant::SpeculativeDecoder` does NOT reduce target work in this form:**
- `quant::TargetModel::logits(context)` returns ONE row; `decode_step` calls it **k times sequentially** with growing prefixes (+ added `MtpDraftModel` cost). **No batched single-forward verification; no KV-incremental saving inside the class; `target_calls(speculative) ≥ target_calls(greedy)`.** Acceptance (==1.0 perfect) does NOT imply speedup on my engine. `KVCheckpoint`/`rewind_kv` keeps my `cache` correct; target-side KV reuse must be implemented inside `TargetModel`. 
- `Theorem13Result::compute` (S(k,α)=(1+kα)/(1+kc), k*=√(2/(1-α)), `publication/whitepaper/chapters/ch07_mtp_speculative.tex`) is an **analytical formula, NOT a measured number here.** Real MTP speedup needs (a) real trained `blk.64.*`+`nextn.*`, (b) working qwen35-27B target on my engine, (c) batched `TargetModel`, (d) real `hidden_fn`, (e) repeated timing — NONE run. **Speed NOT verified.** NOT Inferno.

---

## 4. Honest blockers / limits / NOT done

1. **My engine cannot run THIS model end-to-end** (carried over + re-verified reading code; NOT re-run inference): `quant::Qwen35Engine::load` requires my **`.quant`** + hardcoded `model.language_model.*`, `model.language_model.embed_tokens.weight`/`norm.weight`, `lm_head.weight`, `model.language_model.layers.N.*`, **vocab=248320 BUT hidden=4096, 32 layers**, full-attn `(L+1)%4==0`, GLA/gated-delta-net; NOT `blk.*` names; NOT this model's **hidden=5120, 65 blocks**; NOT **Q2_0/Q4_0 GGUF**; **NOT `blk.64` MTP block; NOT `nextn.*` consumption in `Qwen35Engine`** (it would ignore block 64 like reference llama.cpp "unused tensor blk.64.*"). No converted `.quant` artifact; full 27B GGUF→`.quant` conversion timed out in a prior session; **`.quant` FLAT + LOSSY + NOT bit-exact**; no `tokenizer.json` for this GGUF. **`quant_evaluate`** needs `.quant` `DenseModel` + `Qwen35Tokenizer`. **→ cannot measure real acceptance/speed on the 27B model on my engine; NOT claimed.** 
2. **`quant::Model`/`DenseModel` exposes no hidden state**; `MtpDraftModel::hidden_fn` must be injected (e.g. `Qwen35Engine::last_h`, or caller re-runs/extracts hidden). `DenseModel::mtp_*` is a DIFFERENT, simpler MTP (`mtp_heads` `Linear(hidden→vocab)`, `mtp_forward`/`mtp_loss`, no `eh_proj`+block+`shared_head_norm`, NOT `blk.64.nextn.*`, NOT wired to `quant::SpeculativeDecoder`; NOT Inferno; NOT used here). `src/adapters/.../mtp_head_trainer.*` = separate MTP TRAINING (NOT Inferno; NOT used). `transformers/inferno` + `engines/trainer/dense/mtp.*` = Inferno TRAINING MTP (NOT Inferno scope here; NOT touched; NOT run). 
3. **block-64 transformer sub-layer NOT hardwired:** `attn_norm`+qwen35 full-attn (q+gate split `attn_q`→12288, `attn_q_norm`, `attn_k_norm`, RoPE `rope.dimension_count=64`/`freq_base=1e7`/`dimension_sections=[11,11,10,0]`, sigmoid gate, `attn_output`, GQA 24/4, head 256) + residual + `attn_post_norm` + SiLU-FFN(`ffn_gate/up/down`)+residual, with its own KV (`rewind_kv`-compatible) — reference `qwen35::graph_mtp` applies it; my `LayerFn` is the injection seam; **no-op default; NOT verified numerically against reference MTP attention here.** `nextn.*` math (`enorm`/`hnorm`/`eh_proj`/`shared_head_norm`/shared head) IS verified. 
4. **`propose` `context.back()` vs reference `id_last=tok_{t+1}`:** reference MTP k=1 embeds target-chosen `tok_{t+1}` (reference wraps it before MTP drafts; reference MTP `result` starts at `tok_{t+2}`). `quant::DraftModel::propose` receives only `context` (ends at `tok_t`); my `propose` embeds `context.back()`. **`step` core is reference-exact; `propose` adaptation is NOT reference-exact for draft[0].** `next_token` injection not added. Reported honestly.
5. **`quant::SpeculativeDecoder` acceptance semantics:** `sample_token` **samples** target (`cfg_.temperature`, softmax; NOT argmax; `topk_sample` exists but `decode_step` uses `sample_token`); accept = `draft==sample(target)`. **A perfect draft + sampling target is NOT guaranteed acceptance=1 unless target is one-hot / temperature→0; classic greedy rejection-sampling variant NOT substituted.** `cfg_.draft_k` is **overwritten by `inferno_global().current_draft_k`** (pre-existing Inferno hook; NOT Inferno engine; reported). My verification used `temperature=0.0001`. 
6. **No batched verify / no speed guarantee** (§3). No GPU. CPU-only. 
7. **PrismML Hadamard:** `prism.hadamard.*`; block-64 `nextn.*`/block-64 NOT hadamard-folded; my loader does NOT un-rotate; converter `gguf_bridge` does `hadamard_unrotate` separately; NOT end-to-end; NOT this task. 
8. **Real-PPL / quality NOT run**; no acceptance/speed on real model; NOT Inferno; no claim model runs my engine. 

---

## 5. Files changed (only these; NOT Inferno; NOT committed; `.git` untouched)

- `transformers/include/quant/mtp_draft_model.h` (new)
- `transformers/src/inference/mtp_draft_model.cpp` (new)
- `transformers/tests/test_mtp_draft_model.cpp` (new) — registered `add_quant_test_full(test_mtp_draft_model ... quant_speculative ...)` 
- `transformers/CMakeLists.txt` — `src/inference/mtp_draft_model.cpp` added to `quant_speculative`
- `transformers/tests/CMakeLists.txt` — new test
- `transformers/src/inference/speculative_decoder.cpp` — **off-by-one classic-verification fix** in `decode_step` (only this; no other change; NOT test weakening)
- this report `report/unknown-session-2026-12-05T03-50-09Z.md`
- scratch probes under `C:\Users\thaku\AppData\Local\Temp\opencode` (outside repo; NOT committed)

---

## 6. Build + tests (REAL runs; honest red/green)

- `cmake --build transformers/build-norm` — green.
- **`ctest --test-dir transformers/build-norm -C Release --output-on-failure`:** my `test_mtp_draft_model` **PASS**; `test_inference_opt` **PASS**; full suite **`100% tests passed, 0 failed out of 84`** (test_fuzz_codec excluded in that invocation) + **`test_fuzz_codec` PASS separately (829.79 s, TIMEOUT=900)** → **85/85 total**. (test_fuzz_codec is slow ~830 s; NOT my change; NOT weakened. Earlier truncated/cancelled runs were due to concurrent rebuilds + server restarts + my `Stop-Process` cleanup; final clean runs passed. `2>$null`→`C:\dev\null` PowerShell quirk in an optional log read, not a test.)
- **`python .plan/telemetry/gen_dashboard.py`:** **`Gate: RED`.** Honest breakdown: 7/8 plan verifiers PASS + `check-consistency 13/13`; **ONLY `staircheck.py` exits 1 = `NOT_VERIFIED / NO_DATA` honest block ("no fake PPL; no claim; run full sweep on real weights + WikiText-2"; `real measured PPL artifact: ABSENT`; NOT Inferno; nothing fabricated; `test_staircheck` math core 20/20 within suite).** **Gate RED is PRE-EXISTING and NOT caused by my changes** (my edits are `transformers/quant_speculative` + tests; `.plan` untouched; no real-weights PPL produced). **NOT claiming `Gate: ALL GREEN`.**
- **NOT Inferno:** `transformers/inferno` not edited/built/run/claimed; `quant_inferno` link + `inferno_hook_*` pre-existing; my code Inferno-free. 
- **No commit / no push / no PR / no branch / `.git` untouched; no secrets.** Pre-existing dirty tree (many `transformers` + superproject changes) left as-is; only my listed adds/edits. 

---

## 7. Verified vs inferred vs not-run (explicit)

- **Verified by running + reading output:** build; 85/85 tests; `test_mtp_draft_model`; `test_inference_opt`; my `step`==naive; `step`==independent Python on REAL `blk.64.nextn.*` (4.3e-6); `ModelTargetAdapter`==`DenseModel` (0); `load_gguf_nextn` real `blk.64.nextn.*` shapes/types/finite + honest failure; real GGUF facts read independently (gguf-py) AND by my C++ reader; acceptance perfect=1.0/0.0000 measured; off-by-one reproduced + fixed + re-measured; speed measured synthetic (0.024×; target_call_ratio=1.0); staircheck NOT_VERIFIED; telemetry breakdown.
- **Verified reading reference `_ref/llama.cpp` source (not executing reference MTP):** `qwen35::graph_mtp`, `load_block_mtp`, `common_speculative_impl_draft_mtp`, `h_nextn`=post-output_norm, `pending_h`, `id_last`, `n_layer_nextn`, `nextn.*` names, `nextn.shared_head_head` fallback, `output_norm` fallback, `LLM_GRAPH_TYPE_DECODER_MTP`, `LLAMA_CONTEXT_TYPE_MTP`, `Q2_0` type-42 `QK2_0=64`/18B layout. Reference llama.cpp on real model reports block-64 `nextn.*` **unused/ignoring** + **MTP NOT used for scoring** (prior session); reference MTP NOT run by me this session. 
- **Inferred / NOT run:** reference-equivalence of my `propose` draft[0] (§4.4); block-64 attention numeric parity (§4.3); trained-MTP acceptance on real model; real speed/head-to-head; `.quant` round-trip; tokenizer; Hadamard end-to-end; NOT Inferno. 
- **Cited from my own previously-verified repo reports (not re-run):** `Qwen35Engine` can't load THIS model; 27B conversion timeout; `.quant` FLAT/LOSSY; `DenseModel::mtp_*`; CLI not-wired; `mtp_head_trainer` separate; NOT PQ2_0. 

**No fake. No silent check. No test weakening. No commit. NOT Inferno.**
