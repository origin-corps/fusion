# Research: Datatype bit-layouts for Fusion wire formats

**Task:** exact bit layouts for the Fusion 137-format ladder design — (1) OCP MX element encodings (E2M1, E4M3, E8M0) + block-scale semantics, (2) FP8 E4M3/E5M2, (3) hardware support matrix (GB300/Blackwell, H100, CPU).
**Researched:** 2026-11-29. **Language:** English.
**Evidence tiers:** [S] = spec text fetched verbatim this session (highest); [P] = vendor primary page fetched this session; [T] = technical secondary, cross-checked against [S]/[P]; [D] = derived mechanically from spec fields (no independent source needed). Web sources are cited per claim; all URLs accessed 2026-11-29.

---

## 1. FP8 fundamentals — OCP OFP8: E4M3 and E5M2

The MX spec adopts FP8 wholesale from the OCP 8-bit Floating Point Specification (OFP8) and reproduces its Tables 2–3 verbatim [S: MX v1.1.0 §5.3.1, re-fetched this session; MX reference [5] reads verbatim "OCP 8-bit Floating Point Specification (OFP8) Revision 1.1", June 2026]. OFP8 v1.0 was approved 2023-06-20 (document revision 2023-12-01). **OFP8 Revision 1.1 (effective 2026-06-22) was fetched and verified against this section this session** [S: official OCP GitHub PDF, see Sources]; its Version Table lists one change (entry dated 2026-01-29: "Adjusts the conversion description in Section 5.2 and adds Appendix A") — Tables 1–2 encodings are unchanged from rev 1.0, which was also fetched and matches. Contributors rev 1.1: AMD, Arm, AWS, Google, Intel, Meta, NVIDIA.

### 1.1 Field layout

| Format | Bits | Fields (MSB→LSB) | Exponent bias |
|---|---|---|---|
| E4M3 | 8 | `S EEEE MMM` (1 sign, 4 exp, 3 mantissa) | **7** |
| E5M2 | 8 | `S EEEEE MM` (1 sign, 5 exp, 2 mantissa) | **15** |

Value inference (MX spec §5.3, identical to OFP8) [S]:
- Normal (`E > 0`): `v = (−1)^S × 2^(E−bias) × (1 + 2^(−m)·M)`
- Subnormal (`E = 0`): `v = (−1)^S × 2^(1−bias) × (0 + 2^(−m)·M)`

### 1.2 Special values and ranges (verified directly against OFP8 rev 1.1 Table 2; identical to MX v1.1.0 Table 2) [S]

| Property | E4M3 (bias 7) | E5M2 (bias 15) |
|---|---|---|
| Infinities | **N/A** (no Inf encoding) | `S 11111 00` (0x7C / 0xFC) |
| NaN | **`S 1111 111`** (0x7F / 0xFF) — the only NaN | `S 11111 {01,10,11}` (0x7D, 0x7E, 0x7F / 0xFD, 0xFE, 0xFF) |
| Zeros | `S 0000 000` | `S 00000 00` |
| Max normal | `S 1111 110` = ±2^8 × 1.75 = **±448** (0x7E / 0xFE) | `S 11110 11` = ±2^15 × 1.75 = **±57,344** (0x7B / 0xFB) |
| Min normal | ±2^−6 = 0.0625 (0x10 / 0x90) | ±2^−14 ≈ 6.1e−5 (0x04 / 0x84) |
| Max subnormal | ±0.875 × 2^−6 = 0.013671875 (0x07) | ±0.75 × 2^−14 ≈ 4.58e−5 (0x03) |
| Min subnormal | ±2^−9 = 0.001953125 (0x01) | ±2^−16 ≈ 1.53e−5 (0x01) |

Hex column values are mechanical derivations from the spec field patterns [D].

### 1.3 Overflow conversion modes (verified directly against OFP8 rev 1.1 Table 3; identical to MX Table 3) [S]

| Source value | E4M3 SAT | E4M3 NONSAT | E5M2 SAT | E5M2 NONSAT |
|---|---|---|---|---|
| NaN | NaN | NaN | NaN | NaN |
| ±Inf | ±448 | **NaN** | ±57,344 | **±Inf** |
| > max after rounding | ±448 | NaN | ±57,344 | ±Inf |

Both SAT and NONSAT **must** be supported by compliant implementations; the saturate attribute is configurable [S: MX §5.3.1]. Practical reading for Fusion: E4M3 NONSAT turns overflow into NaN (like IEEE Inf→NaN promotion would not) — overflow policy must be explicit in any codec that targets E4M3.

**OFP8 rev 1.1 Appendix A (new in v1.1) — the exact conversion overflow boundary differs by format under the required Round-to-Nearest-Ties-to-Even [S]:** E4M3's max (448) has an even mantissa LSB (S.1111.110), so magnitudes up to half an ULP above — 448 < x ≤ 464 — round **down** to 448; E5M2's max (57,344) has an odd LSB (S.11110.11), so the half-ULP tie value 61,440 rounds **up** into overflow (NONSAT → ±Inf; SAT → ±57,344). Fusion codec consequence: E4M3 overflow threshold is >464; E5M2 overflow threshold is ≥61,440.

Secondary cross-check: fprox "Partial Taxonomy of 8-bit Floating-Point Formats" confirms E5M2 carries Inf+NaN while E4M3 does not [T: https://fprox.substack.com/p/partial-taxonomy-of-8-bit-floating].

---

## 2. OCP Microscaling / MicroXcaling (MX) — element encodings + block-scale semantics

**Current spec: OCP MicroXcaling (MX) Specification v1.1.0, dated October 9, 2026** [S, fetched verbatim: https://www.opencompute.org/wp-content/uploads/2026/10/OCP_MicroXcaling_Spec_v1.1.0-1.pdf]. It supersedes v1.0 (Sept 2023, https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf).

**v1.0 → v1.1.0 changes (Version History, verbatim) [S]:** (1) §6.3 conversion description updated; (2) **E8M0 renamed to UE8M0**; (3) FP8/FP6/FP4 conversion-mode and rounding-terminology refinements; (4) NaN edge-case (§5.1) and out-of-range (§5.1, 6.1, 6.2) clarifications; (5) minor wording. → Fusion design docs should use **UE8M0**; `E8M0` is the legacy v1.0 name (still common in NVIDIA/AMD marketing: "MXFP8 with E8M0 scale").
Consortium: AMD, Arm, Intel, Meta, Microsoft, NVIDIA, Qualcomm (v1.0); Google joins in v1.1 authors/license [S].

### 2.1 MX block structure (§5.1, §5.2) [S]

- An MX block = shared scale `X` + `k` private elements `P_i`; all elements share one data type; scale and element types are chosen independently.
- Block storage = `w + k·d` bits (w = scale bits, d = element bits). **Physical layout is not prescribed** — scale may be stored contiguously with or separate from elements; repeated scales may be compressed away.
- Concrete formats (Table 1): **MXFP8 (E4M3 or E5M2), MXFP6 (E3M2 or E2M3), MXFP4 (E2M1), MXINT8** — all with **k = 32** and **UE8M0, w = 8**. Implementations may support any subset; E4M3-MXFP8 and E5M2-MXFP8 are distinct formats.

**Storage math** [D from Table 1]: MXFP4 block = 8 + 32·4 = **136 bits = 17 bytes** → **4.25 BPW**; MXFP6 = 200 bits = 25 bytes → 6.25 BPW; MXFP8 = 264 bits = 33 bytes → 8.25 BPW; MXINT8 = 264 bits → 8.25 BPW. (17/33-byte figures independently confirmed by [T: fpros substack](https://fprox.substack.com/p/ocp-mx-scaling-formats).)

### 2.2 UE8M0 scale encoding (v1.1.0 Table 7) [S]

| Property | UE8M0 |
|---|---|
| Bits | 8, unsigned (no sign bit) |
| Exponent bias | **127** |
| Value | `2^(E−127)` for encodings 0x00–0xFE → range **2^−127 … 2^127** |
| Infinities | N/A |
| Zeros | **N/A** (pure power-of-two format; no zero encoding) |
| NaN | **`11111111₂` (0xFF)** — the single NaN encoding |

The spec states UE8M0's exponent range is a superset of the Float32 exponent range (MX paper §2.2) [S: arXiv 2310.10537]. Because the scale multiply is by an exact power of two, scaling introduces **no rounding error** — all quantization error comes from element rounding.

UE8M0 is **not** defined in OFP8 rev 1.1 — the document contains no UE8M0/E8M0/MX mention, and its §4 Scope excludes "scaling factor selection, representation, or maintenance" [S, fetched this session]. UE8M0's primary source remains MX v1.1.0 §5.4.1 Table 7 above (bias 127, NaN = `11111111₂`, no Inf/Zero encodings), re-fetched verbatim this session.

### 2.3 E2M1 element encoding (v1.1.0 Table 5) [S]

Bias **1**; **no Inf, no NaN encodings** — all 16 bit patterns are finite values [D enumeration from Table 5 + §5.3 formula]:

| Encoding (S E E M) | Value | | Encoding | Value |
|---|---|---|---|---|
| `0 00 0` | +0 | | `1 00 0` | −0 |
| `0 00 1` | +0.5 (only subnormal; also max subnormal) | | `1 00 1` | −0.5 |
| `0 01 0` | +1.0 (min normal) | | `1 01 0` | −1.0 |
| `0 01 1` | +1.5 | | `1 01 1` | −1.5 |
| `0 10 0` | +2.0 | | `1 10 0` | −2.0 |
| `0 10 1` | +3.0 | | `1 10 1` | −3.0 |
| `0 11 0` | +4.0 | | `1 11 0` | −4.0 |
| `0 11 1` | +6.0 (**max**) | | `1 11 1` | −6.0 |

Range −6…+6; only one subnormal magnitude (0.5). Required rounding for conversion: roundTiesToEven (other modes optional); overflow → clamp (saturate) to ±6.0 preserving sign; NaN→E2M1 conversion is implementation-defined [S: §5.3.3].

### 2.4 FP6 companions (v1.1.0 Table 4, for completeness) [S]

- **E2M3**: bias 1; max normal ±7.5 (2^2 × 1.875); min normal ±1.0; max subnormal ±0.875; min subnormal ±0.125; no Inf/NaN.
- **E3M2**: bias 3; max normal ±28 (2^4 × 1.75); min normal ±0.25; max subnormal ±0.1875; min subnormal ±0.0625; no Inf/NaN.

### 2.5 MXINT8 (v1.1.0 Table 6) [S]

Two's-complement with **implicit scale 2^−6** (1 sign + 1 integer + 6 fractional bits): max ±(1 + 63/64), min ±1/64. The maximum-negative encoding (−2 = `1 0.000000`) **may be left unused** to keep symmetry. No Inf/NaN.

### 2.6 Dequantization and NaN semantics (§5.1) [S]

For block value `v_i` from scale `X` and element `P_i`:
1. If `X = NaN` → **all k values in the block are NaN**, element bits are ignored.
2. Else if `P_i ∈ {Inf, NaN}` → `v_i = P_i` (only possible for E4M3/E5M2 elements; FP4/FP6/INT8 cannot encode specials).
3. Else if `|X·P_i| > Vmax_Float32` → **implementation-defined** (MX encodings are expected to stay within Float32 range).
4. Otherwise `v_i = X·P_i` exactly.

### 2.7 Dot-product semantics (§6.1–6.2) [S]

`Dot(A,B) = X_A · X_B · Σ_i P_i^(A) · P_i^(B)`; A and B may use different element types; internal precision and summation order are implementation-defined; the general (multi-block) dot product should produce a **Float32** result; out-of-range output is implementation-defined.

### 2.8 Scale derivation (§6.3, updated in v1.1) [S]

Normative conversion recipe (others allowed):
- `SF(V) = 2^⌊log2(max_i |V_i|) − maxExp + expAdj(V)⌋`, where `maxExp` = maximum normal exponent of the element type (**2** for E2M1, **8** for E4M3, **15** for E5M2) and `expAdj(V) ∈ {0,1}` is an optional implementation-defined adjustment (e.g., +1 if the rounded amax crosses a binade, or +1 for E4M3 when round(amax) ∈ {1.875·2^n}).
- `X = NaN₁` if the block contains NaN or Inf (even in SAT mode); if all values are zero, X is a non-NaN implementation-defined value; SF above 2^127 → implementation-defined; SF below 2^−127 → clamp to 2^−127; otherwise `X = SF(V)`.
- Elements: `P_i = quantize(V_i / X)`; normal values exceeding the element max must be **clamped to max normal preserving sign** (Inf/NaN are not clamped in this recipe); roundTiesToEven must be supported.

The MX paper's Algorithm 1 (arXiv 2310.10537 §3) matches this with `expAdj = 0` [S]. Implementation note: production kernels additionally clamp `shared_exp` to the UE8M0 range — cuBLAS/TE do this in software (behavior is implementation-defined territory in the spec, see also NVFP4 blog discussion of E8M0 vs E4M3 scale error) [T].

---

## 3. NVFP4 (NVIDIA Blackwell-native; not OCP MX)

Structure (NVIDIA NVFP4 blog, fetched verbatim) [P: https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference]:
- Elements: E2M1, same 16 values as MXFP4.
- Scale level 1: **one E4M3 (FP8) scale per 16-value micro-block** — non-power-of-two scales allowed (block of 16, vs 32 for MX).
- Scale level 2: **one FP32 scale per tensor** (re-extends the range that E4M3 scales give up).
- Storage: 8 + 16·4 = 72 bits per block → **4.5 bits per value** + negligible per-tensor amortization (blog states 4.5 BPW).
- Blackwell 5th-gen Tensor Cores handle the microscaled data (grouping, dynamic scaling, 4-bit MMA) natively.

**MXFP4 vs NVFP4** (same blog Table 1) [P]: MXFP4 = E2M1 + one power-of-two (UE8M0) scale per 32; NVFP4 = E2M1 + one E4M3 scale per 16 + FP32 per-tensor. NVFP4's E4M3 scale yields ~9× lower scale-encoding MSE in NVIDIA's example (0.08 vs 0.72) [P].

---

## 4. Hardware support matrix

### 4.1 NVIDIA GPUs

Peak numbers from NVIDIA primary pages/blogs fetched this session [P]. "Dense/sparse" as printed by NVIDIA; H100 page numbers are the with-sparsity figures (dense = half).

| Platform | Compute cap | Native element formats (Tensor Cores) | Scale handling | Peaks (per GPU) |
|---|---|---|---|---|
| Hopper H100/H200 (SXM) | 9.0 | FP8 **E4M3 + E5M2** (4th-gen TC), FP16/BF16, TF32, INT8. **No FP4, no FP6, no MX** | Per-tensor scales in software (TE `DelayedScaling` default); no hardware block scaling | FP8 **1,979 TFLOPS dense / 3,958 sparse**; FP16/BF16 989 dense / 1,979 sparse; INT8 1,979/3,958 TOPS [P: https://www.nvidia.com/en-us/data-center/h100 + Blackwell Ultra blog Table 2 "Hopper FP8 2/4 PF"] |
| Blackwell B200/GB200 | 10.0 | FP4 (**MXFP4** E2M1, **NVFP4**), FP6 (MXFP6 E3M2/E2M3), FP8 (MXFP8 E4M3/E5M2 + per-tensor), FP16/BF16, INT8 — 5th-gen TC | Hardware block scaling: UE8M0 per 32 (MX*), E4M3 per 16 + FP32 per tensor (NVFP4) | NVFP4 dense **9–10 PF** / sparse 18–20 PF (B200 9/18, GB200 10/20 per NVFP4 blog Fig. 1; Blackwell Ultra blog Table 2 lists "Blackwell 10/20" — SKU/power difference); FP8 **5 PF dense / 10 sparse** |
| Blackwell Ultra B300/GB300 | 10.3 | Same format set as Blackwell; NVFP4 is the headline format | Same as Blackwell | NVFP4 **15 PF dense / 20 sparse** (1.5× Blackwell); FP8 **5 PF dense / 10 sparse** (unchanged); 288 GB HBM3e @ 8 TB/s; 160 SMs / 640 TC; SFU attention (EX2) 10.7 TeraExp/s vs 5 (Blackwell) vs 4.5 (Hopper). GB300 NVL72 rack = **1.1 EFLOPS dense FP4** |

Sources [P]: https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era (Table 2 chip comparison; all of the Ultra numbers), NVFP4 blog (Figure 1 per-GPU dense/sparse FP4 evolution: A100 0.3/0.6, H100 1.9/3.9, B200 9/18, B300 13/18, GB200 10/20, GB300 15/20 PF).

Relative MX throughput on Blackwell [T: fprox](https://fprox.substack.com/p/ocp-mx-scaling-formats): MXFP4 = 2× MXFP8 raw rate; MXFP6 shows no raw advantage over MXFP8 (same datapath) — plan FP6 formats as storage-only wins on NVIDIA, not compute wins.

### 4.2 Transformer Engine recipe/hardware matrix (software truth per GPU generation) [P]

Fetched verbatim: https://nvidia.github.io/TransformerEngine/support_matrix.html (TE 2.22.0.dev0):

| Compute cap | FP8 per-tensor | FP8 block scaling | MXFP8 | NVFP4 |
|---|---|---|---|---|
| 8.0/8.6 Ampere | No | No | No | No |
| 8.9 Ada | Yes (cuBLASLt ≥12.1.3) | No | No | No |
| 9.0 Hopper | **Yes** | Yes (CUDA ≥12.9) | **No** | No |
| 10.0/10.3 Blackwell DC | Yes | Yes | **Yes** | **Yes (full)** |
| 12.0 Blackwell workstation | Yes | Yes | No (limited to 10.0–10.x) | Partial (no RHT/stochastic-rounding path) |

Default recipes: Hopper → `DelayedScaling`; Blackwell DC → `MXFP8BlockScaling`; 12.0 → `Float8CurrentScaling` (temporary). Confirms: **MXFP8 is Blackwell-datacenter-only today**; H100 FP8 is per-tensor-scaled in software (delayed/current scaling), so block-scaled MX formats have no Hopper hardware path.

### 4.3 CPU (x86)

| ISA / generation | Status | FP8? | Sources |
|---|---|---|---|
| **AVX512-FP16** (Sapphire Rapids, Xeon 4th gen, 2023) | Shipping | **No** — FP16 vector FMA/convert only; FP8 exists nowhere in the ISA | [P: Intel 4th-gen Xeon overview](https://www.intel.com/content/www/us/en/developer/articles/technical/fourth-generation-xeon-scalable-family-overview.html) ("AVX-512 includes FP16… new FP16 data type") |
| **AMX INT8 + BF16** (SPR) | Shipping | No — tiles are INT8/BF16 only | Same Intel overview ("Intel AMX (INT8 & BFLOAT16)") |
| **AMX-FP16** (Granite Rapids / Xeon 6, 2024-25) | Shipping | No — FP16 tile matmul; adds nothing below 16 bits | [P: Intel GCC 13 article](https://www.intel.com/content/www/us/en/developer/articles/technical/build-innovation-and-performance-with-gcc13.html) (`-march=graniterapids` enables AMX-FP16) |
| **AMX-FP8 + AVX10.2** (Diamond Rapids, Xeon 7, 18A-P, up to 256 cores) | **Announced, not shipping** — targeting 2027 after a slip | **Yes — first x86 native FP8**: "AMX & AVX 10.2 with FP8, FP16 & BF16 support" | [P: Intel Hot Chips 2026 keynote PDF](https://cdrdv2-public.intel.com/926846/diamond-rapids-hot-chips-2026-keynote-presentation.pdf) (verbatim: "256 cores AMX & AVX 10.2 With FP8, FP16 & BF16 support"); [T: Phoronix](https://www.phoronix.com/news/Intel-Diamond-Rapids-APX-AVX10) (AVX10.2-512, AMX-FP8); [T: aiweekly](https://aiweekly.co/alerts/intel-bumps-xeon-7-diamond-rapids-to-256-cores-slips-to-2027) (2027 slip) |

**Bottom line for the ladder:** as of 2026-11-29, **no shipping x86 CPU has native FP8, FP4, or MX/block-scale instructions**; every sub-8-bit Fusion format must be software-emulated on CPU (element tables above + UE8M0 shifts are cheap to emulate exactly). Diamond Rapids changes this for FP8 only; no announced x86 MXFP4/UE8M0 hardware.

### 4.4 Ecosystem context (beyond requested scope, one line each)

- **Arm:** FP8 (E4M3 + E5M2) is optional from Armv9.2-A, selected via FPMR; conversions + arithmetic (dot, MMA, outer-product) accumulating to FP16 [T: fprox, quoting Arm docs](https://fprox.substack.com/p/ocp-mx-scaling-formats).
- **RISC-V:** Zvfofp8min (OFP8↔BF16/FP32 conversions) and Zvfofp4min (OFP4→E4M3 widening) extensions in progress, conversion-only; no MX scale support [T: same fprox article, April 2025 status].
- **AMD Instinct MI355X (CDNA4, gfx950):** MXFP4 production kernels (online rotation) and MXFP4 LLM serving in ROCm 7 — OCP MX hardware outside NVIDIA [P: ROCm blog index](https://rocm.blogs.amd.com/verticals-ai.html).

---

## 5. Implications for the Fusion ladder (design hooks, not findings)

1. **The +0.25 BPW staircase is exactly MX's k=32 amortization:** the 8-bit UE8M0 scale spread over 32 elements costs 0.25 BPW, so MXFP4 = 4.25, MXFP6 = 6.25, MXFP8 = 8.25 sit on the Fusion K-shift grid (base 4/6/8 + 0.25). A "K-shift" notation for MX formats can be read as "element base + scale-amortization step".
2. **Naming:** use **UE8M0** (v1.1.0), not E8M0, in the datatype alphabet; keep a compatibility note that ecosystem material (cuBLAS, ROCm, NVIDIA blogs) still says E8M0.
3. **NaN policy is per-element-type:** E5M2 = IEEE-style Inf+NaN; E4M3 = one NaN encoding, no Inf, SAT/NONSAT conversion modes (NONSAT overflow → NaN); E2M1/FP6/INT8 = no specials, so the only block-level NaN route is the UE8M0 0xFF scale (which poisons all 32 elements). The codec must define: scale-NaN propagation, element-Inf pass-through (E4M3/E5M2 only), and |X·P|>Float32-max handling.
4. **Scale overflow is implementation-defined by the spec** (SF > 2^127): Fusion should pin its own behavior (e.g., clamp to 2^127) rather than leaving it undefined.
5. **Hardware-first ordering:** E2M1+UE8M0 and E4M3+UE8M0 have native silicon (Blackwell TC, MI355X); NVFP4 (E4M3-scale/16) is Blackwell-only; E5M2+UE8M0 has hardware MX support but is gradient-oriented; CPU runs all of these emulated until Diamond Rapids (FP8 AMX, 2027 target).
6. **E4M3 max = 448** (not 240) and **E5M2 max = 57,344**; the dominance bar vs industrial baselines should use these as the range anchors for FP8 tiers.

---

## 6. Sources (all accessed 2026-11-29)

**Primary specs [S]**
- OCP MicroXcaling (MX) Specification v1.1.0, 2026-10-09 — fetched verbatim (Tables 1–7, §5–6): https://www.opencompute.org/wp-content/uploads/2026/10/OCP_MicroXcaling_Spec_v1.1.0-1.pdf
- OCP Microscaling Formats (MX) v1.0, 2023-09: https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf
- OCP 8-bit Floating Point Specification (OFP8) **Revision 1.1** (effective 2026-06-22) — fetched this session: OCP document page https://www.opencompute.org/documents/ocp-8-bit-floating-point-specification-ofp8-revision-1-1-final-pdf; PDF downloaded from the official OCP GitHub https://github.com/opencomputeproject/FP8 (`OCP 8-bit Floating Point Specification (OFP8) Revision 1.1 FINAL.pdf`, 527 KB, 16 pp; local text extract `.ztmp/OFP8_Rev1.1.txt`). Verified: Tables 1–3, §4.2, §5.1–5.2, Appendix A.
- OCP OFP8 rev 1.0 (2023-12-01 doc) — fetched this session; Tables 1–2 identical to rev 1.1: https://www.opencompute.org/documents/ocp-8-bit-floating-point-specification-ofp8-revision-1-0-2023-12-01-pdf-1 (FP8 tables above are also the verbatim OFP8 reproduction in MX v1.1.0 §5.3.1, whose reference [5] = OFP8 Revision 1.1)
- Microscaling Data Formats for Deep Learning (Rouhani et al., NeurIPS-adjacent 2023), arXiv 2310.10537 — dequant rules, Algorithm 1: https://arxiv.org/abs/2310.10537 (full text via ar5iv)

**Vendor primary [P]**
- NVIDIA NVFP4 blog (Blackwell format set, NVFP4 structure, Figure 1 peak table): https://developer.nvidia.com/blog/introducing-nvfp4-for-efficient-and-accurate-low-precision-inference
- NVIDIA Blackwell Ultra deep dive (GB300/B300 chip table: NVFP4 15/20 PF, FP8 5/10 PF, Hopper FP8 2/4 PF, HBM, SFU; GB300 NVL72 1.1 EF dense FP4): https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era
- NVIDIA H100 page (FP16 1,979 / FP8 3,958 TFLOPS with sparsity, SXM vs PCIe): https://www.nvidia.com/en-us/data-center/h100
- Transformer Engine datatype & hardware support matrix: https://nvidia.github.io/TransformerEngine/support_matrix.html; MXFP8 feature page (Blackwell SM 10.0+): https://docs.nvidia.com/deeplearning/transformer-engine/features/low_precision_training/mxfp8/mxfp8.html
- Intel 4th-gen Xeon overview (AVX512-FP16, AMX INT8/BF16): https://www.intel.com/content/www/us/en/developer/articles/technical/fourth-generation-xeon-scalable-family-overview.html
- Intel GCC 13 / Granite Rapids (AMX-FP16): https://www.intel.com/content/www/us/en/developer/articles/technical/build-innovation-and-performance-with-gcc13.html
- Intel Diamond Rapids Hot Chips 2026 keynote (AMX & AVX10.2 with FP8/FP16/BF16, 256 cores): https://cdrdv2-public.intel.com/926846/diamond-rapids-hot-chips-2026-keynote-presentation.pdf
- AMD ROCm blog index (MI355X MXFP4 kernels): https://rocm.blogs.amd.com/verticals-ai.html

**Technical secondary [T]**
- fprox, "OCP MX Scaling Formats" (UE8M0/NaN rules, MXINT8 fixed-point view, Blackwell MX throughput ratios, Arm/RISC-V status): https://fprox.substack.com/p/ocp-mx-scaling-formats
- fprox, "Partial Taxonomy of 8-bit Floating-Point Formats": https://fprox.substack.com/p/partial-taxonomy-of-8-bit-floating
- Phoronix (Diamond Rapids AVX10.2-512/AMX-FP8): https://www.phoronix.com/news/Intel-Diamond-Rapids-APX-AVX10
- aiweekly (Diamond Rapids 2027 slip): https://aiweekly.co/alerts/intel-bumps-xeon-7-diamond-rapids-to-256-cores-slips-to-2027

**Known gaps / unverified [U]**
- RESOLVED 2026-11-29: OFP8 Revision 1.1 fetched and verified against §1 (see Sources). Two mechanical [D] annotations in §1.2 were wrong and are fixed: E5M2's NaN hex set includes 0x7F/0xFF (previous list omitted them), and E4M3 max-subnormal decimal is 0.013671875 (was misprinted 0.0546875). UE8M0 (bias 127, 0xFF = NaN) is outside OFP8's scope and remains verified against the MX v1.1.0 primary PDF (§5.4.1 Table 7, re-fetched this session).
- Exact Blackwell MXFP4/MXFP8 TMEM/dual-CTA mechanics and GB300 FP8 *tensor-core* vs dense-PF distinctions beyond NVIDIA's published table were not independently verified.
- AMD MI355X native MX scale-format details (UE8M0 per 32) are inferred from "MXFP4" naming + ROCm blog titles, not read from an AMD ISA doc.
