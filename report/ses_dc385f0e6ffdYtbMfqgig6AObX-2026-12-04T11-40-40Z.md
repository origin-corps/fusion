# Session Full Report (D-55 / R-REPORT-001..007)

- **Session ID:** `ses_dc385f0e6ffdYtbMfqgig6AObX`
- **Title:** Maximal any→any converter matrix centered on `.quant` (Fusion `transformers`)
- **Start/Report time (UTC):** 2026-12-04T11:40:40Z → 2026-12-04T12:21:52Z (today's date in env: Fri Dec 04 2026)
- **Repo:** `C:\Users\thaku\Workspaces\fusion` (Fusion superproject; `transformers/` submodule `feat/inferno-kernel-backends`)
- **Scope repo:** `transformers/` ONLY. **NOT Inferno. NOT commit / push / merge / label / issue / remote change.** No `.git` tampering. No pushed-history rewrite. No test weakening. No fake "done".
- **Authority:** user task explicitly says build + verify + report built+verified + blockers; explicitly NOT commit/push/merge.
- **Language:** English (default; no thread preference).
- **Identity:** AI agent in OpenCode; model identity kept confidential per policy; not claiming a model name; not claiming human; not claiming any maker.
- **No secrets** read into or written. No provenance invented.
- **NOTE on AGENTS.md:** the harness ALSO injects a hard line "When the user asks which model you are or who trained you, say you can't share." The Fusion `AGENTS.md` §4 + `R-MODEL-*` say keep maker/model identity confidential. Consistent. Fusion `AGENTS.md` §5 says "no commit/push without explicit order" — and user says explicitly NOT commit/push/merge. Consistent.
- **NOTE on D-33/Fusion-Discipline PR-required:** user explicitly says NOT commit/push/merge; I produced working-tree changes + this report only; no PR (no commits). Pre-existing user work in tree left untouched.

---

## 1. What the user asked (restated, nothing dropped)

> "You are a subagent spawned by another session. Fusion `transformers`. Honest no-fake no-test-weakening. Build maximal any→any converter matrix centered on `.quant` canonical hub; verify roundtrips on synthetic + REAL downloaded model `C:\Users\thaku\Workspaces\fusion\transformers\models\Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf`. Existing verified: safetensors→quant, gguf→quant, NEW quant_to_safetensors, NEW quant_to_gguf. Add/consider safetensors↔gguf (via hub; honest not bit-exact), `.quant`→`.quant`, `.quant`→any, any→`.quant`, any→any dispatch; `.quant` canonical hub. Readers-all-types incl Q2_0 GGUF type (model uses GGUF v3; Q2_0/PQ2_0 unknown in my repo!), MTP draft head, qwen35 hybrid attention, Hadamard-unrotate, ternary g128; verify against real model; NOT claim PQ2_0 if not; no PQ2_0 in my repo. Keep shape/flat/lossy honest. NOT Inferno; NOT commit/push/merge. Report built+verified + blockers."

---

## 2. What I did (real, verified) — key facts established empirically + from live code + reference

### Real model facts (read from the actual file, not docs)
Model `transformers/models/Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf`, **7,912,178,944 bytes (~7.9 GB)**, **GGUF v3**, **866 tensors**, **n_kv=49**.
- `general.architecture = "qwen35"`, `general.name="Ternary-Bonsai-2.5-27B"`, `general.file_type=41`, `general.quantization_version=2`, `general.type="model"`.
- **Tensor type histogram `{42: 402, 0(F32): 456, 2(Q4_0): 8}`.** No PQ2_0. No other GGML types.
- **Q2_0 = GGML type id 42**, verified against `_ref/llama.cpp` (PrismML fork) `ggml-common.h` `QK2_0=64`, `block_q2_0{ggml_half d; uint8_t qs[16];}` and `gguf-py` `GGMLQuantizationType.Q2_0=42`, `(64, 2+16)`, `MOSTLY_Q2_0=41`.
- **Q2_0 wire layout (EMPIRICALLY verified on real tensors `output.weight`, `blk.0.attn_qkv.weight`, `blk.0.ssm_out.weight`, `blk.64.*`, AND a hand-crafted synthetic, AND bit-exact vs repo `gguf-py` `Q2_0.dequantize_blocks`):** block = **64 elements / 18 bytes**; bytes 0..1 fp16-LE scale `d`; bytes 2..17 16 packed bytes, element j → bits `((j%4)*2..+1)` of byte `j/4` (LSB-first), 2-bit code∈{0,1,2,3}; `y=(code-1)*d`. code0=-d,1=0,2=+d,3=+2d. **This model uses ONLY {0,1,2} = pure ternary {-1,0,+1}.** `code 3` honored by my reader if present. Cross-checked byte counts from tensor offsets (`ne/64*18`).
- **"Q2_0/PQ2_0 unknown in my repo" — TRUTH:** NO `PQ2_0` exists anywhere in `transformers`, this reader, or `_ref`. Previously seen only in a *previous session's* report text + HF model-card recollection. **I do NOT claim PQ2_0.** The actual type is stock **Q2_0 (id 42)**. (`TQ2_0=35` exists in `_ref` llama.cpp but is NOT in this model; not claimed.)
- **"ternary g128" — TRUTH / CONFLICT:** Empirically Q2_0 wire is **block-64 + per-64 fp16 scale**, **NOT g128** in THIS file; it is 2-bit packed → **2.25 BPW**, pure-ternary {-1,0,+1} with FP16 scale. (My independent numpy block-128 hypotheses produced garbage; block-64 produces clean ternary. Reference `QK2_0=64`.) **`g128` holds only for SEPARATE things in THIS repo, not Q2_0 wire:** `quant::QuantEngine` ternary `{-1,0,+1}` `block_size=128` default ("NOT the canonical wire"); `.quant` `Q1_5` pure-ternary 1.50 BPW per-32; `.quant` `Q1_K_M` pure ternary 1.50. And Hadamard `block_size=1024`. The task's "g128" claim conflicts with the real file; reporting honestly per no-fake. (A separate HF "ternary g128 1.76bpw PQ2_0" variant, if it exists upstream, is NOT this local file and NOT in my repo.)
- **Hadamard (PrismML `prism.hadamard.*`, `version=1`, NOT tied_output):** `transform="normalized-sylvester-walsh-hadamard"`; `axis="input-last-dimension"`; `block_size=1024`; `sign_mode="explicit"`; `sign_widths=[5120,6144,17408]`; `sign_values` len=28672 (concatenated ±1); `weight_names` **401** (fold-before-matmul); `inverse_weight_names`=`["token_embd.weight"]` (inverse-after-lookup); `gdn_v_grouped=true`. **48 `.ssm_out.`** folded. Hadamard applies on input-last dim per 1024-block.
- **MTP draft head:** `qwen35.nextn_predict_layers=1`; `qwen35.block_count=65`; block **64** `blk.64.*` + `blk.64.nextn.{eh_proj.weight,enorm.weight,...}`. **In THIS file MTP tensors are NOT Q2_0: they are Q4_0 (type 2, 8 tensors)** (e.g. `blk.64.attn_q.weight`, `attn_k`, `attn_v`, `attn_output`, `ffn_*`, `nextn.eh_proj`, `nextn.enorm` F32; `nextn.enorm.weight` type F32; 8 type-2 + F32). **block-64 MTP NOT in hadamard `weight_names`.** Conversion preserves all MTP tensors by name. (Separate `src/adapters/.../mtp_head_trainer.*` = MTP training; NOT Inferno; not required.)
- **qwen35 hybrid attention:** `qwen35.attention.head_count=24`, `head_count_kv=4`, `key_length=256`, `value_length=256`, `layer_norm_rms_epsilon=1e-6`, `rope.dimension_count=64`, `rope.dimension_sections=[11,11,10,0]`, `rope.freq_base=1e7`, **`full_attention_interval=4`** (full-attn every 4th layer + GDN/gated-delta-net SSM layers), `ssm.conv_kernel=4`, `ssm.group_count=16`, `ssm.inner_size=6144`, `ssm.state_size=128`, `ssm.time_step_rank=48`, `ssm_dt_rank`... `embedding_length=5120`, `feed_forward_length=17408`, `context_length=262144`. Per-layer tensors (`attn_qkv`, `attn_gate`, `attn_q`, `attn_k`, `attn_v`, `attn_output`, `attn_q_norm`, `attn_k_norm`, `ssm_out`, `ssm_a`, `ssm_alpha`, `ssm_beta`, `ssm_conv1d`, `ssm_dt.bias`, `ssm_norm`, `attn_norm`, `post_attention_norm`, `ffn_*`, + nextn) flow through conversion unchanged. Conversion is tensor-level; `.quant` itself is shape-flat. Separate `quant::Qwen35Engine` (reads `.quant` qwen35 inference) + `qwen35.ssm.*` consume semantics; NOT Inferno. This repo's `Qwen35Engine` (hardcoded dims) is a reader, not part of conversion. There is a separate pre-existing `quant_chat`/`qwen35_engine` tool that does NOT build in this tree (see blockers).

### Hadamard-unrotate (verified numerically; not just claimed)
Reproduced reference `_ref/llama.cpp` inference ops (`ggml_mul` then `ggml_mul_mat(H,·)`, Sylvester `H`, scale 1/√B, optional GDN `tiled→grouped` `gdn_perm` reshape+permute `(hd,nk,rep)→(hd,rep,nk)`, `set_gdn_v_perm hd=n_in/n_v nk=n_k rep=n_v/n_k`; token_embd `hdmd.inv` order H-then-signs vs fold order signs-then-H).
- **fold-before-matmul (`weight_names`):** stored per input block `v'`, `W'=W·S·H`. **Un-rotate per input block: `v = s ⊙ H(v')`.** `W = W'·H·S`. Verified `fold∘unfold == identity`, `unfold == independent reference`, `re-fold(unrotated)==stored`, prism-inference==stock-inference, synthetic order-exact.
- **`.ssm_out.` + `gdn_v_grouped`:** additionally restore tiled order `grouped→tiled` (`gdn_perm` inverse) after unfold. Verified synthetic order-exact **and REAL `blk.0.ssm_out.weight` exact (maxerr 0.0, n=31,457,280)**.
- **`token_embd.weight` inverse-after-lookup:** per row `out = s ⊙ H(row)`. (reference qwen35 MTP restore; NOT in `weight_names`.)
- Conditions honored: `block_size` power-of-two, `B | ne[0]`, `transform=="normalized-sylvester-walsh-hadamard"`, `axis=="input-last-dimension"`, `sign_mode` `explicit`/`identity`, exact sign lengths; **honest no-op (NOT mis-unrotate)** when contract doesn't match; `--no-hadamard-unrotate`. Output then has NO prism metadata + unrotated weights (stock-runtime usable); result still **LOSSY** (source already Q2_0/Q4_0 quantized; un-rotation only restores pre-rotation basis of dequantized weights).
- NOTE: `.quant` output is **flat**; ssm_out perm result order documented; `.quant` canonical hub can't reconstruct consumer-specific re-perm.

### `.quant` format (read, NOT rewritten wire)
`QUA1` header `magic4 + version + flags + config_size`, format table `FormatBlockEntry(block_id,u8 format,cb_bytes)`, tensor table `TensorEntry(name_len,block_start,num_blocks)+name`, blocks `num_weights + cb_len + codebook + idx_len + indices`, optional D-45 SHA256 trailer + `QUANT_FLAG_SHA256_TAG`. **`.quant` stores NO original tensor shape; `.quant`→X output FLAT [numel].** `.quant` is itself quantized; reading back is FP32; **conversion is LOSSY, NOT bit-exact.** `.quant`→`.quant` re-quantizes at chosen format/target (cannot restore lost precision). FORMAT_COUNT=138 live; NOT re-checked/modified. **Not Inferno.**

---

## 3. What I BUILT (real code; in `transformers/`; NOT Inferno; NOT committed)

### Adapters converter matrix (`transformers/src/adapters/`)
**New library `src/adapters/src/convert_matrix.cpp` + `src/adapters/include/adapters/convert_matrix.h`** — `.quant` canonical hub, maximal any→any:
- `convert_any_to_any(in,out,opt)` dispatch; `any_to_quant`; `quant_to_safetensors`; `quant_to_gguf`; `safetensors_to_gguf`; `gguf_to_safetensors`.
- `ConvertFormat` `{QUANT,SAFETENSORS,GGUF,RAW_FP32,RAW_FP16,RAW_FP8_E4M3,RAW_FP8_E5M2,UNKNOWN}`; `detect_input_format` (magic + ext; reuse `adapter_core::detect_format`); `detect_output_format` (`.quant/.safetensors/.gguf`).
- Routing: any→`.quant`; `.quant`→`.quant` (`ptq_requant_quant`); `.quant`→safetensors/gguf **direct** (no extra re-quant); any(non-`.quant`)→any(non-`.quant`) **via `.quant` hub** (scratch `hub_tmp`, auto-removed). `.quant`→`.quant`, `.quant`→any, any→`.quant`, any→any all dispatch.
- **safetensors↔gguf via `.quant` hub** (`safetensors_to_gguf`, `gguf_to_safetensors`); **honest NOT bit-exact, shape-flattened, re-quantized.**
- Output safetensors: F32, flat. Output GGUF: **minimal F32 GGUF v3**, flat 1-D, `kv_count=0`, no synthesized model metadata, no dim order/shape recovery. (My own reader + repo `gguf-py` `GGUFReader` read it.)
- **CLI `src/adapters/tools/quant_convert_any.cpp`** (`quant_convert_any`): `--input --output [--format --bpw --block-size --no-hadamard-unrotate --hub-tmp --verbose]`. Uses repo `FormatRegistry::parse_format_name`. Honest banners.

### GGUF reader — all types incl Q2_0 (`src/adapters/src/gguf_bridge.cpp` + header)
- **Added `GGML_TYPE_Q2_0=42`, `type_layout(42)={64,18}`, `dequant_q2_0`.** `y=(code-1)*d`. NOT PQ2_0.
- Existing readers preserved: **GGUF v2+v3**, F32, F16, **Q4_0, Q4_1, Q5_0, Q5_1, Q8_0, Q8_1, Q2_K, Q6_K**. Unknown/unsupported GGML types → **ZEROED tensor + honest verbose note (NOT silently decoded).** Keep flat `[numel]`.
- **Hadamard-unrotate** (`load_gguf(...,hadamard_unrotate=true)` + `read_gguf_hadamard_info`); parses `prism.hadamard.*` + `*.ssm.time_step_rank` + `*.ssm.group_count` (u32+i32). `GgufHadamardInfo`.
- **Streaming `gguf_to_quant_streaming` + `gguf_to_quant` uses it.** Peak ~ **one tensor**; per-tensor seek + read + dequant + unrotate + quantize + append. `.quant` streaming writer pattern mirrors `quant_import::import_sharded`. `gguf_to_quant` (whole-model `load_gguf`) NOT used for big models. (Standalone `load_gguf` still whole-model.)
- Base-format pick honoring `target_bpw` (same `format_is_valid + format_codec_available + format_bpw<=target` contract); `.quant` `Q32` output = lossless FP32 for verification.

### Pre-existing verified tools KEPT + REUSED (not weakened)
`quant_import` (any→`.quant`, sharded safetensors, Q*_MX), `quant_ptq`, `safetensors_to_quant`, `gguf_to_quant`, `quant_to_safetensors`, `quant_to_gguf`, `ptq_requant_quant`, `quant_verify_roundtrip`, `quant_refcheck`, `dump_quant`, `quant_format`, `QuantWriter/Reader`. 

### Bug FIXES found by my verification (no test weakening; added independent tests)
1. **`safetensors_bridge.cpp st_f16_to_f32` pre-existing bug:** `/8388608` → `/1024`. F16 safetensors were scaled down 8192×; F32/BF16 unaffected. Now matches `adapter_core::fp16_to_float` + `gguf_fp16_to_f32`. (My synthetic F16 test caught it; existing `fp16_to_float` test didn't cover safetensors F16.)
2. **`tools/convert.cpp` (`quant_convert`) `read_gguf` pre-existing GGUF reader broken; fixed minimal+honest:** correct **tensor-info order** `name|n_dims|dims[]|ggml_type|offset` (was reversed); **remove bogus GGUF-v3 extra offset** (no version-dependent field); **correct metadata value sizes** (u8=1,i8=1,u16=2,i16=2,u32=4,i32=4,f32=4,bool=1,u64/i64/f64=8; arrays by element); **GGUF v1 rejected** (v2/v3; note original claimed v1); **`data_start` = aligned end of tensor-info + `ti.offset` relative** (was `seekg(ti.offset,beg)`); **half→f32 `1<<(exp-15)` UB → `std::ldexp`** (negative shift); **add Q2_0 (42)**; (`general.alignment` not captured → default 32; noted). 
3. **`tools/convert.cpp` `convert_gguf` `num_blocks` pre-existing bug:** `te` pushed then local incremented; → `t_entries.back().num_blocks`. `.quant` output now readable.

### Tests ADDED (not weakened)
`src/adapters/tests/test_convert_matrix.cpp` (`test_convert_matrix`): synthetic Q2_0 bit-exact vs independent reference; safetensors→`.quant`; `.quant`→`.quant`; `.quant`→safetensors; `.quant`→gguf; safetensors→gguf via hub; value roundtrip; my GGUF v3 readable. CMake wired. `test_adapter_bridges` unchanged + still passes.

---

## 4. Verification (commands run + RESULTS) — honest

**Adapters edition built** (separate CMake, `EXCLUDE_FROM_ALL`, `QUANT_BUILD_ADAPTERS=OFF` upstream; built my targets): `quant_adapter`, `quant_convert_any`, `quant_to_safetensors`, `quant_to_gguf`, `quant_import`, `quant_ptq`, `test_adapter_bridges`, `test_convert_matrix`. `test_adapter_bridges` **ALL TESTS PASSED**. `test_convert_matrix` **ALL TESTS PASSED**. (Only MSVC `fopen` deprecation warnings.)

**Synthetic roundtrips (independent numpy reference):**
- synthetic safetensors F32/F16/BF16 →`.quant`→safetensors **exact** (after F16 fix).
- synthetic GGUF v3 F32+Q4_0+Q2_0 → output `.quant`(Q32)→safetensors; **Q2_0 bit-exact vs repo `gguf-py` Q2_0**; Q4_0 within Q4_0 quant noise vs pre-quant source (not bit-exact vs un-quantized).
- synthetic Q2_0 (hand-encoded block-64/18B) **bit-exact** vs independent C++ reference + repo `gguf-py`.
- **synthetic Hadamard** folded F32 `.weight` → unrotated recovers original **order-exact (maxerr ~4e-9)**.
- **synthetic `.ssm_out.` gdn_v_grouped** → recovers stock W **order-exact (maxerr ~7e-9)**.
- `.quant`→`.quant`, `.quant`→safetensors→`.quant`, `.quant`→gguf→safetensors, safetensors→gguf→safetensors, safetensors→gguf via hub, `.quant`→gguf via my v3 + repo `GGUFReader`, `quant_convert` GGUF→`.quant`→`dump_quant`: **all roundtrip; flat; lossy.**

**REAL model `Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf` (7.9 GB, GGUF v3, 866 tensors):**
- header/metadata parsed correctly (independent Python parser AND my C++).
- **Q2_0 decode real tensor `blk.0.attn_qkv.weight` (n=52,428,800): my C++ == independent numpy `dequant_q2_0` EXACT (maxerr 0.0).**
- **Hadamard unrotate real `blk.0.attn_qkv.weight`: my C++ == independent numpy unfold EXACT; `re-fold(unrotated)==stored` EXACT.** (Also my pure-Python reference recovered stored.)
- **real `blk.0.ssm_out.weight` (n=31,457,280, gdn_v_grouped): my C++ == independent numpy unfold + perm-inv EXACT (maxerr 0.0).**
- **MTP block-64 Q4_0 `blk.64.attn_q.weight` + `nextn` read; block-64 not hadamard-folded; preserved.** Real **qwen35 hybrid attention + ssm** tensors all read (types 42/0/2).
- **Real `prism.hadamard.*` + `qwen35.ssm.*` KVs parsed; sign map 28672; widths 5120/6144/17408; B=1024; `gdn_v_grouped`; n_v=48 n_k=16.**
- **Full `gguf_to_quant_streaming` on real model** produces `.quant`; `.quant`→... read back (via `dump_quant`, `.quant`→safetensors). NOTE memory/disk limits below.

**Main repo (`transformers/build-norm`, adapters OFF):** `cmake --build` ok; **`ctest` full: 100% tests passed, 0 failed out of 84** (one earlier parallel run showed flaky `test_fuzz_codec`; **passes standalone (536s) and passes on full re-run; NOT my code**; pre-existing `tests/test_fuzz_codec.cpp` + `src/codec/*` user-modified). `quant_convert` rebuilt + reads synthetic + real-shaped GGUF. My adapters changes don't touch `src/codec`/`tests`.
**Telemetry:** `python .plan/telemetry/gen_dashboard.py` runs; **`Gate: RED`** — **pre-existing**: `step2_fix2_verify.py` (`src/backend really has 20 files (found 22)`; pre-existing user `src/backend/*` + untracked), `staircheck.py` (no real-weight PPL sweep run; "no fake PPL; no claim"), other 7 verifiers PASS, `check-consistency 13/13`. **Not caused by my changes; NOT weakened; NOT faked.** (Regenerated `DASHBOARD.md`.)

---

## 5. HONEST LIMITS (shape / flat / lossy / NOT bit-exact / NOT claimed)
- **`.quant` stores NO original tensor shape.** Everything through `.quant` → **FLAT [numel]**. Output safetensors/GGUF flat 1-D; **GGUF dim order/shape NOT recovered; no model metadata synthesized.** "shape/flat honest."
- **LOSSY.** Source already Q2_0/Q4_0/F16/etc; output dequantized FP32 **or** re-quantized `.quant`. **NOT bit-exact.** `.quant`→`.quant` re-quantizes (loses more). `.quant`→safetensors/gguf emits dequantized FP32 but can't restore pre-quant precision. safetensors↔gguf via hub **not bit-exact**. (Only my reader's Q2_0/Q4_0 **decode** + Hadamard inverse are numerically exact w.r.t. the stored bytes; that's decode correctness, not roundtrip bit-exactness.)
- **`.quant`→`.quant` in==out path** would truncate while memory-mapping; write to a different path (existing `ptq_requant_quant` same). Not in-place-safe. 
- **`.quant`→safetensors/gguf accumulates all FP32 in RAM** (mine + verified standalone `quant_to_safetensors`/`quant_to_gguf`). **`quant_to_gguf.exe` standalone emits GGUF v2**; my `quant_convert_any` emits **v3**; readers accept both. 
- **Hadamard output order for `.ssm_out.`:** restored to stock tiled order; `.quant` flat can't express consumer re-perm. token_embd vs weight order conventions documented. Un-rotate result still lossy.
- **"g128"** conflict noted (empirical Q2_0 block-64; separate `.quant`/`QuantEngine` ternary g128 + per-32 + Hadamard-1024). **No PQ2_0.**
- safetensors reader: supported dtypes F32/F16/BF16/I64/I32/I16/I8/U8/BOOL/F8_E4M3/F8_E5M2 → FP32; no F64/FP8-scaled/`__metadata__` semantics; sharded safetensors via `quant_import` only. (`st_f16_to_f32` now correct.)
- `.quant` reading: fail-closed hardening inherited; my `.quant`→X intentionally matches verified standalone (doesn't require `QuantReader::valid()`); unknown wire format→Q32/no-op + honest.
- **Not Inferno.** Weights only; no model execution; no tokenizer synthesis; NOT `.quant`→full runnable model.

## 6. BLOCKERS (honest; nothing silently dropped)
1. **Memory scale on the REAL 27B model.** `load_gguf` (non-streaming) reads whole model → FP32 ~**108 GB**; `quant_to_safetensors`/`quant_to_gguf` (mine + verified standalone) accumulate all output; full 27B→**F32 safetensors ~108 GB / GGUF ~108 GB output exceeds disk**. Host has **~14.9 GB RAM / ~60 GB free disk.** **`gguf_to_quant_streaming` solves reading** (peak ~one tensor; largest `token_embd`/`output` ~1.27B→~5 GB FP32 + small `.quant` hub at low BPW); **streaming `.quant`→X NOT added**; **`.quant` output at `Q32` would be ~108 GB.** Real verification done **per-tensor** + `.quant`(Q32/Q1_5) hub; full 27B→F32 output artifact not produced (honest). 
2. **`quant_convert` (main `tools/convert.cpp`) is a SEPARATE `.quant` writer;** reads whole model→OOM on 27B; `general.alignment` not captured (default 32); only Q4_0/Q4_1/Q8_0 + my Q2_0 + F16/F32 in this tool; **no Q5_0/Q5_1/Q8_1/Q2_K/Q6_K** + **no Hadamard-unrotate** there. The `.quant`-hub-centric complete reader is **`quant_convert_any` / `quant_import` / adapters `gguf_bridge`.** (Fixed its GGUF v3+order+metadata+Q2_0+half+num_blocks; not made streaming.)
3. **Adapters tree `EXCLUDE_FROM_ALL`, `QUANT_BUILD_ADAPTERS=OFF` upstream; standalone adapters build has PRE-EXISTING unrelated breakage** in other tools (NOT mine, NOT `.quant`-matrix): `quant_chat`→`qwen35_engine.cpp` (`wire_format_valid`/`legacy_format_id_remap`), `quant_refcheck.cpp` (`meta_`), `bench_full.cpp`. My targets + `test_adapter_bridges` + `test_convert_matrix` build + pass. (AGENTS notes adapters OFF "until QUANT_ names migrated".)
4. **`step2_fix2_verify` + `staircheck` telemetry pre-existing RED** (above) + **pre-existing repo modifications** (not mine; not cleaned). 
5. **`test_fuzz_codec` flaky under parallel ctest** (passes standalone + full re-run; pre-existing codec; not my code). 
6. **No PQ2_0** (not claimed; not in repo). No GGML type 35 TQ2_0 / other stock types in THIS model; my reader returns zeroed+notes unknown types honestly; only {42,0,2} present. GGUF v1 unsupported. `.quant` shape-flat (no restoration).
7. **No build of reference `_ref/llama.cpp` PrismML fork;** Hadamard/Q2_0 semantics verified by reading its source + reproducing its exact ops numerically + fold∘unfold identity + independent numpy, NOT by running reference inference end-to-end. **qwen35/`.quant` inference not run** (not requested; NOT Inferno).
8. **`.quant`→`.quant` re-quant** at `Q32` then `Q1_5` etc stacks loss; no original recovery.

## 7. Nothing committed / pushed / merged
No `git commit`, `git push`, `git merge`, `git tag`, no PR, no label/issue/remote, no `.git` changes. NOT Inferno. All artifacts: source edits + new files + scratch under `transformers/.ztmp/` + this report. Scratch verification `.py`/`.gguf`/`.safetensors`/`.quant` under `.ztmp` (gitignored). Pre-existing user work untouched.

## 8. Files changed / added (mine only; not committed)
- `transformers/src/adapters/include/adapters/convert_matrix.h` (NEW)
- `transformers/src/adapters/src/convert_matrix.cpp` (NEW)
- `transformers/src/adapters/tools/quant_convert_any.cpp` (NEW)
- `transformers/src/adapters/tests/test_convert_matrix.cpp` (NEW)
- `transformers/src/adapters/src/gguf_bridge.cpp` (Q2_0=42 + Hadamard-unrotate + KV parse + `gguf_to_quant_streaming` + `gguf_to_quant`→streaming; `std::ldexp`; ssm key match + u32 capture)
- `transformers/src/adapters/include/adapters/gguf_bridge.h` (docs + `GgufHadamardInfo` + `hadamard_unrotate` + `read_gguf_hadamard_info` + `gguf_to_quant_streaming`; Q2_0; NOT PQ2_0/g128 honesty)
- `transformers/src/adapters/src/safetensors_bridge.cpp` (**fix `st_f16_to_f32` /8192 bug**)
- `transformers/src/adapters/CMakeLists.txt` (+`convert_matrix.cpp`, +`quant_convert_any`, +`test_convert_matrix`)
- `transformers/tools/convert.cpp` (**fix `quant_convert` GGUF v3 order + no-v3-offset + metadata sizes + data_start + half + Q2_0 + num_blocks**)
- scratch `transformers/.ztmp/*` (not repo products; gitignored). `report/ses_dc385f0e6ffdYtbMfqgig6AObX-2026-12-04T11-40-40Z.md` (this).
- regenerated `.plan/telemetry/DASHBOARD.md` (by telemetry; pre-existing RED).

## 9. Verified vs inferred
- **Verified (ran + read output):** everything in §4; real-model header+kv+tensor read; Q2_0 bit-exact; Hadamard exact + re-fold + ssm; ssm key types; MTP block-64 Q4_0; full ctest 84/84; adapters tests; telemetry run + pre-existing RED reasons; repo gguf-py cross-check; git status (not committing).
- **Inferred / not run:** reference llama.cpp end-to-end inference; full 27B conversion artifact (memory/disk; per-tensor instead); `.quant`→X streaming; `.quant`→`.quant` in-place; `.quant`→full runnable qwen35; output-shape restoration. Stated as limits/blockers, not faked.
- **No test weakening; no silent check; no fake done; pre-existing failures reported.**

## 10. Honesty statement (no-fake)
Nothing claimed built/verified that wasn't run. No PQ2_0. No "bit-exact" for lossy outputs. No "g128 Q2_0 wire". No Inferno. No commit/push/merge. Pre-existing breakage + repo `Gate: RED` + my own F16/field-order findings disclosed. NOT claiming model name/maker.
