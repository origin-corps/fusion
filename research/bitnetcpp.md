# bitnet.cpp (microsoft/BitNet) — research notes for Fusion Q_1-family design

- **Date**: 2026-11-29. Author: research agent.
- **Question**: What bitnet.cpp is, which architectures/formats it supports, how ternary
  weights are actually packed on wire, what CPU/GPU performance it claims, and whether
  Fusion Q_1-family formats can target bitnet.cpp-style CPU inference.
- **Evidence tiers used**: (T1) first-hand code — shallow clone of `microsoft/BitNet` at
  HEAD `0b341e5` (last commit 2026-07-27, llama.cpp submodule pinned `390c307752ab`),
  stored at `.ztmp/bitnet-upstream/`; (T1) Fusion source; (T2) arXiv papers (author-written
  technical reports); (T2) repo README / HF model card (fetched 2026-11-29). Everything
  below is tagged; unverified items are listed in §8.

---

## 1. What bitnet.cpp is (T2)

bitnet.cpp is Microsoft's **official inference framework for 1-bit LLMs (BitNet b1.58)**:
"a suite of optimized kernels that support fast and lossless inference of 1.58-bit models
on CPU and GPU (NPU support coming next)" ([README](https://github.com/microsoft/BitNet)).
It is a **llama.cpp fork** (`3rdparty/llama.cpp` submodule) that adds custom mixed-precision
GEMM (mpGEMM) kernels: "bitnet.cpp's kernels are built on top of the Lookup Table
methodologies pioneered in T-MAC" (README, Acknowledgements). Two papers back it:

- arXiv:2410.16144, *"1-bit AI Infra: Part 1.1, Fast and Lossless BitNet b1.58 Inference
  on CPUs"* (submitted 2024-10-21) — the CPU announcement paper
  ([abs](https://arxiv.org/abs/2410.16144)).
- arXiv:2502.11880, *"Bitnet.cpp: Efficient Edge Inference for Ternary LLMs"* (submitted
  2025-02-17) — the fuller system paper defining the TL / I2_S mpGEMM library
  ([HTML](https://arxiv.org/html/2502.11880v1); local full-text copy at
  `.zwork/runs/5831cac5/fetch_content-call_e51a491e55e.md`).

**Why "1.58-bit"**: BitNet b1.58 weights are ternary {−1, 0, +1}; the information content
is `log(3)/log(2) ≈ 1.58 bits/weight` (arXiv:2502.11880 §2.1). The training scheme is
**W1.58A8**: ternary weights (absmean quantization: `q = round(w / mean|w|)`, clamped to
{−1,0,1}) and **int8 activations via absmax, per-token**; models are trained from scratch
with this scheme, which is what makes exact ("lossless") inference possible if the runtime
preserves the same quantization contracts (arXiv:2502.11880 §2.1–2.3; HF model card).
Pipeline: `safetensors → convert (f32 GGUF) → llama-quantize → I2_S/TL GGUF`, driven by
`setup_env.py -q {i2_s,tl1|tl2}` and `run_inference.py -m ggml-model-i2_s.gguf`.

## 2. Supported architectures, models and format registry (T1+T2)

### 2.1 Hardware
- CPU: x86-64 (AVX2; I2_S native GEMM/GEMV + TL2 LUT kernels) and ARM (NEON, DOTPROD;
  I2_S + TL1). `setup_env.py:67-75`: `SUPPORTED_QUANT_TYPES = {arm64: ["i2_s","tl1"],
  x86_64: ["i2_s","tl2"]}`, CMake flags `BITNET_ARM_TL1` / `BITNET_X86_TL2`.
- GPU: CUDA GEMV kernel for W2A8 decode (see §4.3) in `gpu/` — a standalone
  PyTorch+CUDA path, separate from the llama.cpp CPU stack.
- Requirements: python≥3.10, cmake≥3.22, clang≥18 (README).

### 2.2 Models (README "Supported Models" table)
- **Official**: BitNet-b1.58-2B-4T (2.4B params; I2_S on both x86+ARM, TL1 ARM, TL2 x86);
  BitNet-embedding-0.6B and -270M (I2_S x86 only).
- **Community**: bitnet_b1_58-large (0.7B), bitnet_b1_58-3B (3.3B),
  Llama3-8B-1.58-100B-tokens (8.0B), Falcon3 family (1B–10B), Falcon-E family (1B–3B).
- **BitNet b1.58 2B4T model facts** (arXiv:2504.12285; HF card
  [microsoft/BitNet-b1.58-2B-4T](https://huggingface.co/microsoft/BitNet-b1.58-2B-4T)):
  first open-source native 1-bit LLM at 2B scale, trained on 4T tokens; BitLinear layers,
  RoPE, ReLU² FFN, subln, no bias terms; LLaMA-3 tokenizer (128,256 vocab); 4096 context;
  MIT license. Weight variants: packed 1.58-bit (deployment), bf16 master (training),
  GGUF (bitnet.cpp).

### 2.3 GGML/GGUF type registry (T1, `3rdparty/llama.cpp`)
`ggml/include/ggml.h:424-428` and `gguf-py/gguf/constants.py:4587-4591`:

| Type | ID | Kind | Wire BPW | Lossless vs BitNet b1.58 training |
|---|---|---|---|---|
| TQ1_0 | 34 | upstream llama.cpp ternary | 1.69 | ✗ (block-256 acts ≠ per-tensor training acts) |
| TQ2_0 | 35 | upstream llama.cpp ternary | 2.06 | ✗ (same reason) |
| **I2_S** | 36 | BitNet MAD ("Int2 with a Scale") | 2.00 | ✓ |
| I8_S | 37 | BitNet activation companion | 8.00 | ✓ (per-row act scale+sum) |
| **TL1** | 38 | BitNet LUT (g=2) | 2.00 | TL1_0 ✗ / TL1_1 ✓ |
| **TL2** | 42 | BitNet LUT (g=3) | 1.67 | TL2_0 ✗ / TL2_1 ✓ |

Lossless variants (`_1`) keep LUT sums in int16 via a pack-and-unpack technique;
`_0` variants quantize accumulated sums to int8 (quality hit "negligible":
WikiText2 ppl 11.30 vs FP16 11.29, arXiv:2502.11880 Table 2). The paper's Table 1
matches this table exactly. TQX losslessness fails because llama.cpp uses per-block
static-length-256 activation quantization, inconsistent with BitNet's per-tensor
int8 activation training scheme (arXiv:2502.11880 §2.3, §3.2.2).

## 3. How ternary weights are packed on wire (T1 — all from cloned source)

This is the section Fusion cares about most. Three wire formats ship: **I2_S** (x86+ARM
default), **TL1** (ARM LUT), **TL2** (x86 LUT), plus a GPU packing. All weight scales are
**per-tensor f32** and all three formats keep raw ternary semantics — no group scales,
no K-quant machinery.

### 3.1 I2_S — "Int2 with a Scale" (MAD, 2.00 BPW)
Layout (per tensor): `n/4 bytes of 2-bit codes + f32 scale tail`.

- **Code map**: 2-bit code → value: **0 → −1, 1 → 0, 2 → +1, 3 → 0 (unused)**.
  Runtime quantizer `src/ggml-bitnet-mad.cpp:63-71`:
  `q8[i] = 1` if `|w| ≈ 0`, else `q8[i] = (w*scale > 0 ? 2 : 0)`; scale = per-tensor
  absmax (`double i2_scale = max;` lines 61-63). Same map documented in
  `utils/convert-bitnet-embedding-to-gguf.py:420-426` ("Value mapping: 0 -> -1, 1 -> 0,
  2 -> +1, 3 -> 0").
- **Interleaved nibble order**: every 128 weights form a block of 32 bytes; byte `gp`
  of the block holds weights `{gp, 32+gp, 64+gp, 96+gp}`, extracted as
  `c0=(b>>6)&3, c1=(b>>4)&3, c2=(b>>2)&3, c3=(b>>0)&3`
  (`utils/convert-bitnet-embedding-to-gguf.py:421-425`, mirrored from
  `dequantize_row_i2_s` in `ggml-quants.c`). QK_I2_S = 128 on AVX2/AVX512, 64 on NEON
  (`ggml/src/ggml-cpu/ggml-cpu-i2s.c:13-21`).
- **Scale tail**: the single f32 per-tensor scale is stored **immediately after the
  packed bytes**: `float* scale_ptr = (float*)((char*)i2_weight + n / 4)`
  (`src/ggml-bitnet-mad.cpp:90-91` and `:142-144`; reader side
  `ggml/src/ggml-cpu/ggml-cpu.c:1218`). GGUF byte accounting is special-cased:
  `actual_bytes = n_elems // 4 + 32` ("scale + alignment"),
  `gguf-py/gguf/gguf_reader.py:359-363`.
- **Scale provenance matters for losslessness**: the converter passes the **training
  checkpoint's weight_scale as `override_scale`** rather than re-deriving absmax
  (`utils/convert-hf-to-gguf-bitnet.py:1167-1169`); absmax is the fallback for
  PTQ-quantized checkpoints.
- **Activation contract (I8_S)**: activations are quantized per row (per token) to int8
  with `s = 127/max|B|` (`ggml-bitnet-compute.c:float_act_quant`, lines 26-40), and the
  kernel keeps `act_scales` (f32/row) and `act_sums` (int32/row) workspaces
  (`ggml-cpu.c:1394-1399`). Because code 0 represents −1 (unsigned codes = w+1), the raw
  dot product over-covers by Σactivations, corrected exactly:
  `out = (dot(i2codes, i8acts) − act_sums) / act_scale × weight_scale`
  (`ggml-bitnet-compute.c:155-172`). This is the trick that makes a pure unsigned-code
  MAD path **exact** for signed ternary math.
- **Alignment**: I2_S supports K multiples of 128 (paper §3.2.2; TQ2_0 needs 256).

### 3.2 TL1 — element-wise LUT, g=2 (2.00 BPW)
Packing (`utils/convert-hf-to-gguf-bitnet.py:469-524`, `transform_to_tl1:730-734`):

1. Pair two adjacent weights: index `= 3·w_hi + w_lo` ∈ {−4…4}, then `+4` → 4-bit
   nibble {0…8} (9 of 16 nibble values used). The paper's Table 5 unpack order matches:
   (−1,−1)=0000, (−1,0)=0001, (0,0)=0100, (1,1)=1000.
2. **Bit-plane split** (T-MAC-style): bytes are formed as
   `(hi-bit-plane nibble << 4) | lo-bit-plane nibble` (`process_tl1`,
   `weight_0 = weight[:,:,0] << 4; weight = weight_0 + weight_1`).
3. **LUT-centric tile layout**: 8 chained reshape/transpose steps re-lay the stream into
   (BM, BY, bm, by) tiles; tile parameters come per-model-shape from
   `include/kernel_config.ini` (`preprocess_weights_tl1` reads it; `by = 256 // bm`).
   E.g. `BitNet-b1.58-2B-4T` codegen uses `--BM 160,320,320 --BK 64,128,64 --bm 32,64,32`
   (`setup_env.py:185-186`). Kernels are **codegen'd per model** by
   `utils/codegen_tl1.py` into `include/bitnet-lut-kernels.h` (or copied pre-tuned from
   `preset_kernels/<model>/`).
4. Per-tensor scale = `max|x|` (`transform_to_tl1`).

### 3.3 TL2 — element-wise LUT with mirror consolidation, g=3 (≈1.67 BPW)
Packing (`utils/convert-hf-to-gguf-bitnet.py:557-664`, `transform_to_tl2:736-740`):

1. Group three weights: `idx = 9·w0 + 3·w1 + w2` ∈ {−13…13}.
2. **Signed-unsigned split**: sign bit = 1 iff idx<0 (`sign_weight = np.sign(idx)+2`,
   values >1 mapped to 0 — `preprocess_three_weights_tl2:614-616`); magnitude `|idx|`
   ∈ {0…13} → 4-bit nibble (14 of 16 used; mirror consolidation means 3³/2 = 13.5 →
   ≤14 unsigned combos fit the 128-bit `vpshufb` LUT).
   Paper Table 6: (−1,−1,−1) = "1 1101", (0,0,0) = "0 0000", (1,1,1) = "0 1101" —
   mirror pairs share an index, flipped by the sign bit. The 1-bit sign apply at
   runtime is `x = sign ⊕ (sign + x)` (paper Eq. 5), AVX2+NEON compatible.
3. Index nibbles: bit-plane packed like TL1, tiled (BM, BY, bm, by), `by = 192 // bm`.
4. **Sign plane appended after index data**: sign bits packed 16-per-uint16
   (bit i of the group lands at position `15−i`), then viewed as bytes and appended
   (`preprocess_three_weights_tl2:634-650`).
5. **Block-fitting split**: if K is not tile-aligned, the tensor is statically split
   into a TL2 part (`⌊K/BK3⌋·BK3` columns) and a TL1 remainder (`TwoK = K − ThreeK`),
   no padding (`preprocess_weights_tl2:598-621`; paper §3.1.2 "Block-fitting Weight
   Splitting"). The pad formula `(K−256)·M//3·5//8 + 256·M//2·4//8` (line 662-663)
   encodes exactly 5 bits per 3 weights (TL2 part) + 4 bits per 2 weights (TL1 part).
6. Per-tensor scale = `max|x|`.

Net: **5 bits per 3 weights ≈ 1.667 BPW** + per-tensor f32 scale. TL2_1 is lossless;
TL2_0 quantizes LUT sums to int8 (ppl 11.30 vs 11.29 — Table 2).

### 3.4 GPU packing (W2A8 CUDA, `gpu/`)
`gpu/README.md` (T1): weights permuted into **16×32 blocks**; "Every 16 two-bit values
are packed into a single 32-bit integer" with interleave order
`[0,4,8,12,1,5,9,13,2,6,10,14,3,7,11,15]`, chosen so 4 values can be extracted at a
time into int8; dot products use the **`dp4a`** instruction (4×int8 MAC per instruction).
Scale carriage mirrors I2_S (2-bit codes, W2A8).

### 3.5 Where the formats do NOT save space
- Embeddings/lm_head are **not** ternary: I2_S embeddings fail outright (perplexity
  table row "I2_S: N/A — model failure due to extreme quantization",
  [src README](https://github.com/microsoft/BitNet/tree/main/src)); the recommended
  embedding format is **Q6_K** (ppl 17.1487 vs F32 17.1090, BitNet-b1.58-2B-4T, TG128),
  applied via `setup_env.py --quant-embd` or `llama-quantize --token-embedding-type Q6_K`.
- Norm weights stay F16/F32 (converter keeps `_norm.weight` unquantized,
  `convert-hf-to-gguf-bitnet.py:885-889`).

## 4. Performance claims (all vendor-reported; treat as T2 marketing + T2 paper tables)

### 4.1 CPU headline claims (README + arXiv:2410.16144 abstract, fetched 2026-11-29)
- ARM: **1.37x–5.07x speedup**, energy reduced **55.4%–70.0%** vs full-precision.
- x86: **2.37x–6.17x speedup**, energy reduced **71.9%–82.2%**.
- "bitnet.cpp can run a 100B BitNet b1.58 model on a single CPU, achieving speeds
  comparable to human reading (5-7 tokens per second)".

### 4.2 Paper numbers (arXiv:2502.11880 §4, Table 7; tokens/s, unlimited threads)
- I2_S: **up to 6.25x vs Float16** (lossless).
- TL2_0 vs T-MAC 2-bit: up to **2.32x** (Intel i7-13700H), 1.19x (Apple M2 Ultra).
- TL2_0 vs TQ1_0: up to **1.33x** (i7-13700H), **1.65x** (M2 Ultra).
- 100B model, tok/s: i7-13700H — FP16 N/A, Q4_0 0.94, T-MAC 1.32, TQ1_0 2.09, TQ2_0 2.32,
  **TL2_0 1.69**, I2_S 1.65; M2 Ultra — **TL2_0 7.45** (vs TQ2_0 6.18, T-MAC 6.45, I2_S 6.50);
  700M M2 Ultra: I2_S 238.16 tok/s.
- Quality (Table 2, bitnet_b1_58-large): WikiText2 ppl FP16 **11.29** = I2_S/TL1_1/TL2_1
  **11.29** (exact), TL1_0/TL2_0 11.30, Q4_0 11.57; WinoGrande/HellaSwag identical to FP16
  for the lossless kernels.
- ELUT physics (Appendix C): on i5-13400F, raw `vpshufb` TBL latency 3.70 ns ≈ MAD
  (`_mm256_maddubs_epi16`) 3.77 ns, but the required TBL+ADD+CVT sequence costs 6.20 ns
  (+68%) — LUT kernels win by cutting weight traffic (1.67 vs 2.06 BPW) and compute
  (÷g), and saturate memory bandwidth quickly (M2 Ultra >800 GB/s vs i7-13700H <100 GB/s).
- CPU-optimization update ([src README](https://github.com/microsoft/BitNet/tree/main/src)):
  native I2_S GEMM/GEMV integrated into ggml; AMD EPYC 7V13 1-thread 2048×2048 GEMM
  173.18 ms → **93.28 ms** with activation-parallel kernels; tunables in
  `include/gemm-config.h` (`ROW_BLOCK_SIZE 4, COL_BLOCK_SIZE 128, PARALLEL_SIZE 4`).

### 4.3 GPU claims (`gpu/README.md`, T1)
- Kernel (A100 40GB, W2A8 vs BF16 latency): **1.27x–3.63x** per shape
  (e.g. 20480×3200: 30.99 µs vs 112.39 µs = 3.63x; 2560×2560: 13.32 µs vs 18.32 µs = 1.38x).
- End-to-end vs Gemma-2-2B (BF16, vLLM) on A100: **2.89x–3.27x** across
  input 64–512 / output 16–64 workloads. Scope: GEMV decode kernel for the 2B model.

### 4.4 Model-level efficiency (HF card, BitNet b1.58 2B4T vs peers)
Non-embedding memory **0.4 GB** (LLaMA-3.2-1B 2 GB, Qwen2.5-1.5B 2.6 GB); CPU decoding
latency **29 ms** (48–124 ms for peers); estimated energy **0.028 J** (0.258–0.649 J);
average benchmark score 54.19 (vs 44.90–55.23). 2B4T tech report (arXiv:2504.12285)
abstract states parity with full-precision peers at reduced memory/energy/latency.

## 5. Fusion integration angle: Q_1-family vs bitnet.cpp

Fusion anchor points (T1): `transformers/include/quant/types.h:19-23` — grid contract
"every wire BPW on the .0/.25/.50 grid", **Q_1 = binary at exact 1.00 (G-1)**,
**Q_1_K_H = PURE TERNARY at exact 1.50 — ternary's only home (G-2)**; `types.h:47-48` —
`Q_1_K_M = 1.25`, `Q_1_K_H = 1.5`.

### 5.1 What bitnet.cpp establishes as the industrial bar (dominance-bar input)
| Property | bitnet.cpp shipped floor | Fusion Q_1 family |
|---|---|---|
| Ternary wire BPW | **1.667** (TL2), else 2.00 (I2_S/TL1) | **1.50** (Q_1_K_H), 1.25 (Q_1_K_M), 1.00 (Q_1) |
| Scale model | per-tensor f32 only | (per Fusion ladder design; K-shift tiers add headroom for group scales) |
| Activation contract | per-token int8 absmax + per-row sum/scale correction | must be published per format for kernel parity |
| Losslessness | proven vs W1.58A8 training (ppl parity, Table 2) | Staircase Contract: every +0.25 BPW step must show measurable quality |
| Alignment | K % 128 = 0 (I2_S x86), K % 64 (NEON), per-shape TL tiles, GPU 16×32 | container byte budgets should encode the same invariants |

**Key implication (inference, flagged as such)**: bitnet.cpp ships **no fixed-rate
container below 1.667 BPW**, and its own paper computes 1.58 bits as the ternary entropy
(`log2 3 ≈ 1.585`). A fixed-rate ternary container cannot go below that without
exploiting non-uniform symbol statistics (e.g., P(0) ≫ ⅓ in trained ternary weights) via
variable-length/sparsity-aware coding. Fusion's Q_1_K_H at exactly **1.50 BPW is below
the fixed-rate ternary bound**, so it must (a) carry a sparsity/entropy mechanism, or
(b) accept the dominance bar being set by TL2's 1.667 — the two options define what
"pure ternary at 1.50" has to mean in the LADDER contract. bitnet.cpp's choice of 1.667
(5 bits/3 weights, SIMD-fit) is strong evidence that 1.67 is the practical fixed-rate
sweet spot, and that the next density step requires coding, not just re-packing.

### 5.2 Could Fusion Q_1-family formats target bitnet.cpp-style CPU inference?
**Yes for kernel style, no for drop-in containers.** Concretely:

1. **Kernel math is directly reusable.** Two portable patterns:
   - **W2A8 MAD with sum-correction (I2_S)**: store ternary as unsigned 2-bit codes
     (code = w+1), pair with per-token int8 activations, compute `dot` on
     `dp4a`/AVX2 `maddubs`/VNNI, then correct `(dot − Σa)/act_scale × w_scale`
     (`ggml-bitnet-compute.c:172`). Exact for signed ternary. A Fusion ternary container
     (Q_1_K_H) can reuse this wholesale; I2_S's code 3 is wasted headroom a Fusion
     format could repurpose (e.g., escape code), at zero kernel cost.
   - **Element-wise LUT (TL1/TL2)**: the governing constraint is `C^g/2 ≤ 16` per
     128-bit `vpshufb`/`vqtbl1q` lookup (paper §3.1.1, Table 3). For ternary C=3 →
     g=3 → 1.667 BPW. For **binary C=2 (Fusion Q_1)**, mirror consolidation gives a
     sign-plane + index packing at effectively 1.00 BPW with the same kernel shape;
     intermediate Fusion tiers (Q_1_K_M 1.25) can ride TL-style sign+index packing with
     g chosen from the same inequality. Fusion's 69/137-format ladder can therefore
     inherit bitnet.cpp's two kernel families as reference implementations rather than
     inventing new kernel archetypes.
2. **Container interop requires a fork-level change.** I2_S/TL1/TL2 are special-cased
   across the GGUF stack — reader byte accounting (`gguf_reader.py:359-363`), writer
   alignment padding (`gguf_writer.py:274-275`), GGML type enum, quantize binary, and
   per-model codegen'd headers (`include/bitnet-lut-kernels.h`). Fusion formats would
   need the same treatment (new GGML type IDs + row-size convention) to run *inside*
   bitnet.cpp; alternatively Fusion ships its own GGUF-compatible writer plus the two
   kernel families, which is the lighter path and matches Fusion's codec-first design.
3. **Runtime re-quantization trap**: bitnet.cpp's in-runtime quantizer uses per-tensor
   **absmax** (`ggml-bitnet-mad.cpp:63`), while losslessness for official models comes
   from carrying the **training-time weight_scale** as `override_scale`
   (`convert-hf-to-gguf-bitnet.py:1167-1169`). Fusion's Gate-Lift lifecycle should treat
   the scale as a first-class wire field (like I2_S's f32 tail), not re-derive it at
   load time.
4. **Alignment invariants to copy**: K % 128 (x86 I2_S) / K % 64 (NEON); per-shape tile
   tables instead of one-size blocks (kernel_config.ini + codegen); GPU 16×32 blocks +
   16-codes-per-word interleave; embeddings kept at Q6_K. A Fusion Q_1-family container
   should hard-require K-alignment and record tile tables, or its CPU kernels will need
   slow fallback paths bitnet.cpp simply refuses to support (they raise
   `NotImplementedError` for unmatched shapes, `convert-hf-to-gguf-bitnet.py:534-536`).
5. **Benchmark contract**: bitnet.cpp publishes tok/s at 700M–100B on two reference
   CPUs (Table 7) plus ppl/accuracy parity (Table 2) — the exact shape of evidence
   Fusion's dominance bar needs: **wire BPW, tok/s on named hardware, ppl delta vs
   FP16, and a losslessness statement tied to a training scheme**.

### 5.3 What Fusion should NOT copy
- Per-tensor-only scales: fine for native ternary (weights are ±1·scale), but Fusion
  K-shift tiers (K_M/K_H) exist precisely to add per-group refinement headroom;
  bitnet.cpp has no analog because its models are trained ternary end-to-end.
- The `_0` (lossy int8-sum) kernel variants: Fusion's zero-stub policy should ship only
  exact variants; bitnet.cpp keeps `_0` variants solely for speed/legacy.

## 6. Source ledger

| # | Source | Tier | What it supports |
|---|---|---|---|
| 1 | Repo README, https://github.com/microsoft/BitNet (fetched 2026-11-29) | T2 | definition, headline speedups, model matrix, install/quant flags, T-MAC credit |
| 2 | arXiv:2410.16144 (2024-10-21), https://arxiv.org/abs/2410.16144 | T2 | CPU paper: 2.37–6.17x x86, 1.37–5.07x ARM |
| 3 | arXiv:2502.11880v1 (2025-02-17), https://arxiv.org/html/2502.11880v1 (local copy `.zwork/runs/5831cac5/fetch_content-call_e51a491e55e.md`) | T2 | TL/I2_S design, Tables 1/2/7, ELUT analysis, 6.25x / 2.32x / 1.33x claims |
| 4 | arXiv:2504.12285v2 (2025-04-16), https://arxiv.org/abs/2504.12285 | T2 | 2B4T model: native 1-bit, 2B params, 4T tokens |
| 5 | HF model card https://huggingface.co/microsoft/BitNet-b1.58-2B-4T (fetched 2026-11-29) | T2 | W1.58A8 scheme, absmean/absmax, arch details, 0.4 GB / 29 ms / 0.028 J table |
| 6 | https://github.com/microsoft/BitNet/tree/main/src (fetched 2026-11-29) | T2 | I2_S GEMM/GEMV integration, EPYC kernel table, Q6_K embedding choice, gemm-config.h |
| 7 | Local clone `.ztmp/bitnet-upstream` @ `0b341e5` (2026-07-27; submodule `390c3077`) | **T1** | all §3 packing layouts: `ggml-bitnet-mad.cpp`, `ggml-bitnet-compute.c`, `ggml-cpu-i2s.c`, `convert-hf-to-gguf-bitnet.py`, `convert-bitnet-embedding-to-gguf.py`, `setup_env.py`, `gguf/constants.py`, `gpu/README.md` |
| 8 | Fusion `transformers/include/quant/types.h:19-48` | **T1** | Q_1 family BPWs, grid contract, G-1/G-2 notes |

## 7. Confidence summary
- **Determined** (T1 code): I2_S/TL1/TL2 code maps, bit-plane layouts, per-tensor scale
  carriage (I2_S), block-fitting rules, activation sum-correction, GPU interleave order.
- **High confidence** (T2, multiple agreeing sources): speedup ranges, losslessness
  table, model facts.
- **Low confidence / vendor-only**: energy-reduction percentages (measured methodology
  not inspectable from repo), A100 end-to-end comparison (baseline config details thin),
  "NPU coming next".
- **My inference (not a source claim)**: §5.1 — fixed-rate ternary floor is log2(3) ≈
  1.585 BPW, hence Fusion Q_1_K_H@1.50 requires entropy/sparsity coding; §5.2 kernel
  portability assessment.

## 8. Open questions / unverified (with suggested follow-up)
1. **TL1/TL2 scale byte offset on wire** — scale carriage is code-verified for I2_S
   (tail at `n/4`, `+32` bytes); for TL the writer pads extra alignment
   (`gguf_writer.py:274-275`) and kernels read `extra->scales` (`ggml-bitnet-lut.cpp:127`),
   but the exact byte offset was not traced. *Follow-up*: read
   `ggml-bitnet-lut.cpp` tensor-extra setup + `llama-model.cpp` tensor loading in the fork.
2. **MSR blog numbers** — the blog page failed to fetch this run; energy claims cited
   from README/paper/model card only. *Follow-up*: fetch
   `https://www.microsoft.com/en-us/research/blog/bitnet-cpp-the-official-inference-framework-for-1-bit-llms/`.
3. **Q1_0 (GGML type 41) in the fork's registry** — present in `gguf/constants.py:4587`
   but unused by any doc read here. *Follow-up*: grep the fork for `Q1_0` usage.
4. **NPU support** — README says "coming next"; no code in repo as of clone. Track
   releases if Fusion cares about NPU-class targets.
5. **P(0) statistics of trained ternary weights** — needed to size a 1.50-BPW entropy
   coder for Q_1_K_H. *Follow-up*: compute zero-fraction on the public
   `microsoft/bitnet-b1.58-2B-4T` packed weights; that single number decides whether
   Q_1_K_H@1.50 is feasible lossless and at what block size.
