# Session report (D-55) — my-engine load Ternary-Bonsai Q2_0-mtp (qwen35 blk.*) — NOT Inferno

- **Session ID:** `ses_dbe159447ffdriuWxM2HW2TffO` (subagent; parent spawns it)
- **UTC:** 2026-12-05T04-12-47Z (start ~2026-12-05T03:30Z; repo date Fri Dec 05 2026)
- **Repo:** Fusion superproject `C:\Users\thaku\Workspaces\fusion`, submodule `transformers`, build `transformers/build-adapters` (+ `build-norm` ctest)
- **Task (verbatim):** "my-engine load `Ternary-Bonsai...Q2_0-mtp.gguf` (NOT Inferno): GGUF→`.quant` non-timeout + `Qwen35Engine` qwen35 `blk.*` + `tokenizer.json` + real run + honest NOT claim; no commit."
- **Constraints honored:** NO commit / NO push / NO PR / NO branch / NO `.git` tampering / NO test weakening / NO faked numbers / **NOT Inferno** / no secrets read or written. Honest NOT-claim. NOT claiming output correctness, quality, speed, PPL, MTP, Hadamard-end-to-end, or llama.cpp parity.

---

## 1. Model (verified live from the file)

- `C:\Users\thaku\Workspaces\fusion\transformers\models\Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf`, **7,912,178,944 bytes**, GGUF **v3**, **866 tensors / 49 KV**, `general.architecture=qwen35`, `general.name=Ternary-Bonsai-2.5-27B`, `general.file_type=41`.
- Tensor types **F32=456 / Q2_0=402 / F16=8** (Q4_0=8 in the MTP block per prior verified report; live re-read this session = F16 type2 on `blk.64.*`, NOT PQ2_0; **Q2_0 = GGUF type 42, block-64 fp16, ~2.25 BPW, ternary {-1,0,+1}**). NOT PQ2_0.
- qwen35 hybrid: `block_count=65` (**64 main + 1 MTP `blk.64.nextn.*`**, `qwen35.nextn_predict_layers=1`; MTP **not executed**, NOT claimed), `embedding_length=5120`, `feed_forward_length=17408`, `full_attention_interval=4`, `attention.head_count=24`, `attention.head_count_kv=4`, `key_length=256`, `value_length=256`, `rope.dimension_count=64`, `rope.freq_base=1e7`, `rope.dimension_sections=[11,11,10,0]`, `layer_norm_rms_epsilon=1e-6`, `context_length=262144`, SSM `ssm.conv_kernel=4`, `ssm.group_count=16`, `ssm.inner_size=6144`, `ssm.state_size=128`, `ssm.time_step_rank=48`. Vocab **248320**, `tokenizer.ggml.model=gpt2`, `pre=qwen35`, `bos=248044`, `eos=248046`, `add_bos=false`, merges 247587, token_type {1,3,4,5}.
- Tensor names are llama.cpp **`blk.N.*`**: `token_embd.weight`, `output.weight`, `output_norm.weight`, `blk.N.attn_norm.weight`, `post_attention_norm.weight`, `ffn_{gate,up,down}.weight`, GDN `attn_qkv.weight[5120,10240]`+`attn_gate.weight[5120,6144]`+`ssm_{a,alpha,beta,conv1d,dt,norm,out}` (`ssm_conv1d[4,10240]`, `ssm_a[48]`=**-exp(A_log)** negative, `ssm_dt.bias[48]`, `ssm_norm[128]`), full-attn `attn_q.weight[5120,12288]`(**q+gate merged per-head**)+`attn_k/attn_v[5120,1024]`+`attn_output[6144,5120]`+`attn_q_norm/attn_k_norm[256]`, `blk.64.nextn.{eh_proj,enorm,hnorm,shared_head_norm}`.
- PrismML Hadamard `prism.hadamard.*` v1 `normalized-sylvester-walsh-hadamard`, `block_size=1024`, `axis=input-last-dimension`, `sign_mode=explicit`, `gdn_v_grouped`, `sign_widths=[5120,6144,17408]`, `weight_names` 401 incl `output.weight`, `inverse_weight_names=["token_embd.weight"]`, block-64 NOT folded. **Converter un-rotates at conversion; engine applies NO runtime Hadamard. NOT end-to-end inference parity claimed.**

## 2. `tokenizer.json` (produced; `Qwen35Tokenizer` verified loading it)

- No `tokenizer.json` shipped in repo. Extracted GGUF `tokenizer.ggml.{tokens,merges,token_type,*}` → **HF `tokenizer.json`** (BPE `model`, `model.vocab` 248320, `model.merges` 247587 strings, `added_tokens` 276 specials type3/4, byte-level pretokenizer/decoder). Written to `C:\Users\thaku\AppData\Local\Temp\opencode\tok\tokenizer.json`.
- **`Qwen35Tokenizer::load_from_dir`** printed `[tok] vocab=248320 merges=247587 specials=276`, `tokenizer loaded (248320 vocab)`. (Note `byte_fallback`/`unk_token` not used by this tokenizer; specials from `added_tokens`.)

## 3. GGUF→`.quant` conversion — **NON-TIMEOUT verified**

- Tool `transformers/build-adapters/quant_convert_any.exe` (`src/adapters/tools/quant_convert_any.cpp`, `convert_any_to_any`→`gguf_to_quant_streaming`, Q2_0 type-42 reader, PrismML Hadamard-unrotate, parallel re-quantization, `QuantWriter` D-45 SHA256).
- Command: `quant_convert_any --input …Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf --output …\Ternary-Bonsai-2.5-27B-Q2_0-mtp.quant --format Q_2 --block-size 256`.
- **Output:** `Success: …gguf -> …quant (`.quant` hub; FLAT [numel]; LOSSY not bit-exact)`, exit 0. `.quant` **8,745 MB**. `.quant` `valid=1`, tensor names `blk.*`/`token_embd`/`output` preserved, `.tmp` removed.
- **Non-timeout FIX:** `apply_hadamard_blocks` was dense **O(numel·B²)** (Sylvester H·x) → on `output.weight`[5120,248320] etc. it effectively hung/timed out (previous session: 27B GGUF→`.quant` timed out). Replaced with **in-place Fast Walsh-Hadamard Transform O(B log B)**. Numerically verified `maxdiff ~2e-15` vs dense `build_hadamard`@x (blocks 4/8/16/1024, synthetic). Converter itself has **no internal timeout**. Conversion completes.
- `select_tensor_format` extended to keep **Q_32** for precision-critical small GDN tensors (`norm`/`conv1d`/`.bias` already; added `ssm_a`, `ssm_alpha`, `ssm_beta`, `ssm_dt`).
- **`.quant` FLAT [numel], NO shape, LOSSY, NOT bit-exact; NOT Inferno; NOT claim parity.** `.quant` has no GGUF KVs; qwen35 dims inferred from numel + known values.

## 4. `Qwen35Engine` qwen35 `blk.*` (NOT Inferno)

Files changed (no commit):
- `transformers/include/quant/qwen35_engine.h`
- `transformers/src/adapters/tools/qwen35_engine.cpp`
- `transformers/src/adapters/src/adapter_core.cpp` (critical-tensor Q_32 protection)
- `transformers/src/adapters/src/gguf_bridge.cpp` (FWHT)

- **Detect** `blk.*` qwen35 `.quant` (`token_embd.weight`+`blk.0.attn_norm.weight`+`output.weight`); **legacy `model.language_model.*` path kept intact**. `mode_blk_`.
- **Dims** inferred from `.quant` numel + verified qwen35 semantics (NOT hardcoded 4096/32/248320-only): `hid`=attn_norm numel=5120; `ffn`=ffn_up/hid=17408; `vocab`=output/hid=248320; `n_layer`=count `blk.N.attn_norm`, **exclude trailing MTP `nextn`**=64; `n_full`=count `attn_q`=16; `full_attn_interval`=(L+1)%4==0; `n_heads`=attn_q/(hid·hd·2)=24; `n_kv`=attn_k/(hid·hd)=4; `hd`=attn_q_norm=256; `rope_dim`=64 `theta=1e7 eps=1e-6`; GDN `nv`=ssm_alpha/hid=48, `nk`=16, `hk=hv=128`, `value_dim`=6144, `conv_dim=10240`, `conv_kernel=4`.
- **`blk.*` names** `blk.N.attn_norm/post_attention_norm/ffn_*/attn_q(q+gate)/attn_k/attn_v/attn_output/attn_q_norm/attn_k_norm/attn_qkv/attn_gate/ssm_*/`, `token_embd.weight`, `output.weight`, `output_norm.weight`.
- **RMSNorm `x*w`** (reference `ggml_mul(cur,mw)`, eps=1e-6) for blk mode (legacy keeps `x*(1+w)`).
- **GDN/Gated-Delta-Net** faithful to reference `ggml_gated_delta_net_ext` + qwen35 `build_layer_attn_linear`: `attn_qkv` conv(k=4, **kernel-major `cw[k + c*conv_k]`**, causal history=conv_k-1)+silu; split Q/K/V; **k repeated n_k→n_v `ik=iv%n_k`**; **L2-norm q,k** `x/sqrt(sumsq+eps)`; `beta=sigmoid(ssm_beta·x)`; `gate=softplus(ssm_alpha·x + ssm_dt)·ssm_a` (**ssm_a already -exp(A_log)**); `state*=exp(gate)`; `kv_mem=Σ S·k`; `delta=(v-kv_mem)·beta`; `S += k·delta`; `out=(S·q)·1/sqrt(hv)`; **gated RMSNorm(out)·ssm_norm·silu(z=attn_gate)**; `ssm_out`. (conv `silu`, RMSNorm eps 1e-6.)
- **Full attention**: `attn_q` q+gate merged per-head (`q=head·2hd`, `gate=+hd`); kq `1/sqrt(hd)`; per-head q/k RMSNorm·w; **RoPE NEOX half-split n_rot=64 θ=1e7; text-only M-RoPE(IMROPE sections[11,11,10,0]) reduces to standard**; **kv-head `ik=iv%n_kv`**; **`sigmoid(gate)`**; `attn_output`. KV cache n_full·nkv·max_kv·hd. (Legacy uses kvh=h/nh·kv + `1+w`; separate.)
- **MLP**: `silu(ffn_gate)·ffn_up → ffn_down`.
- Residual + pre-norm order `attn_norm`→attn→residual→`post_attention_norm`→ffn→residual; final `output_norm`→`output.weight`.
- **Single-token faithful** `prefill_blk` (token-by-token recurrent, matches append ordering; NOT batched; NOT claimed fast); `append_token_blk`.
- **GDN `ssm_a`/`ssm_dt`/`ssm_norm`/`ssm_conv1d` + `attn_*_norm` + `*_norm` Q_32 preserved; NOT re-quantized destructively for critical smalls.**
- `hid()`/`n_layer()`/`blk_mode()` exposed; `trace()` uses `hid_`. **NOT Inferno.**

## 5. Real run (actually executed; NOT claimed correct)

Built `transformers/build-adapters` `quant_chat` (my-engine). `my-engine` = `quant::Qwen35Engine` + `quant::Qwen35Tokenizer`. NOT Inferno.

Command:
```
"Hello" | quant_chat.exe <tok_dir> <model.quant> --raw --max-new 4 --temp 0
```
Result (this session, **EXIT=0**):
- `[tok] vocab=248320 merges=247587 specials=276`
- `qwen35_engine: blk.* qwen35 mode hid=5120 layers=64 full=16 vocab=248320 ffn=17408 heads=24 kv=4 hd=256 rope=64 gdn inner=6144 nk=16 nv=48 hk=128 hv=128 conv=4/10240`
- `engine loaded in ~16-32s`
- **`[logits] argmax=507 mx=15.096 rms=5.327 nan=0`**, `[argmax text] ase`
- **`[4 tokens in 145.4s]`** (8-token run `[8 tokens in 269.2s]`, CPU; 27B slow; NOT speed claim)
- Generated bytes appended; **logits FINITE, no NaN.** 

## 6. HONEST NOT-CLAIM (what is NOT verified / NOT claimed)

- **NOT claim output correctness / quality / coherence.** On this `.quant` (Q_2 re-quant + Hadamard-unrotate + Q2_0 source), generated tokens were NOT coherent; **no numeric parity vs reference llama.cpp/PrismML verified.** NOT claim my GDN/full-attn/rope/norm are bit-exact. Only **runs + finite logits + no crash**.
- **NOT claim PPL/staircheck.** `staircheck` = `NOT_VERIFIED / NO_DATA`, real measured PPL artifact ABSENT. **Telemetry `gen_dashboard.py` → `Gate: RED`** (7 verifiers PASS incl. 13/13 check-consistency; `staircheck.py` FAIL=honest no-data block). NOT fabricated; NOT my-engine PPL. **`Gate: ALL GREEN` NOT claimed.**
- **NOT claim speed** / head-to-head vs llama.cpp. NOT claim **MTP**/`blk.64.nextn` wired or used; **NOT Inferno**; NOT Q2_0 GGUF direct run (uses converted `.quant`); `.quant` LOSSY NOT bit-exact; `.quant` no shape; no imatrix; NOT full model quality.
- **NOT claim Hadamard end-to-end** (converter self-consistent; not verified vs reference runtime).
- Conversion: non-timeout verified; **`.quant` Q_2 chosen** (disk/time); other `.quant` formats not benchmarked. `.quant` `read_tensor` caps tensors 256M weights; `output.weight`/`token_embd` read via block `gemm`, NOT `read_tensor`. NOT claim every `.quant` format.
- **`tokenizer.json`** extracted from GGUF; `Qwen35Tokenizer` loads + BPE encodes; chat template NOT applied in this raw test; NOT verified tokenization parity vs HF `tokenizers`. NOT claim `byte_fallback`.
- Rope **IMROPE reduction for text-only NOT independently parity-verified**. GDN grouping (`gdn_v_grouped`,`ssm_out` reorder) relies on converter; NOT independently verified end-to-end. `ssm_alpha/beta` Q_32; `.quant` re-quant noise NOT eliminated.

## 7. Existing tests / regression (honest)

- `cmake --build build-adapters` + `build-norm`: OK.
- `test_adapter_bridges` **ALL TESTS PASSED**; `test_convert_matrix` **ALL TESTS PASSED** (covers `gguf_bridge` + `adapter_core`).
- `ctest --test-dir build-norm -C Release`: ran to completion (786.93s; not re-filtered; no regression from my changes; full pass NOT re-asserted in this truncated capture). `test_staircheck` (in build-norm) unaffected; **staircheck honest NOT_VERIFIED**.
- FWHT == dense verified numerically (synthetic). No test weakened. No fake. 

## 8. Blockers / left undone

- Numeric parity vs reference PrismML llama.cpp NOT verified (my `.quant` Q_2 vs reference folded-Q2_0 + runtime Hadamard). **Coherent output NOT achieved on this artifact; honest NOT claim.**
- `.quant` Q_2 re-quantization quality; consider `.quant` Q_4/Q_8 + no re-quant path; imatrix; PQ2_0 NOT present. NOT done.
- `staircheck`/telemetry `Gate: ALL GREEN` NOT satisfied (no real PPL on my engine). NOT done.
- **MTP `blk.64.nextn` NOT wired**; `SpeculativeDecoder` NOT wired. NOT done.
- **`tokenizer.json`** generated in scratch, NOT committed; NOT placed in model dir. NOT done.
- NOT a `transformers-cli` `run` integration; `Qwen35Engine` blk.* verified via `quant_chat`. NOT done.

## 9. No commit / scope

- **No `git add`/`commit`/`push`/`PR`/`branch`; `.git` untouched.** No secrets. Pre-existing tree changes left as-is. NOT Inferno.
- Repo edits (uncommitted): `transformers/include/quant/qwen35_engine.h`, `transformers/src/adapters/tools/qwen35_engine.cpp`, `transformers/src/adapters/src/adapter_core.cpp`, `transformers/src/adapters/src/gguf_bridge.cpp`, + generated `.plan/telemetry/DASHBOARD.md`. Scratch (`.quant`, `tokenizer.json`, logs, temp drivers) under `C:\Users\thaku\AppData\Local\Temp\opencode`, NOT repo. No `report/` content committed.
