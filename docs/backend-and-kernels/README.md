# Backends and Kernels

The compute-substrate category: SIMD kernels, GPU backends, the
math library, GLE support code, and Inferno, which belongs to this
category and not to training. Every listing below is live folder
content read while writing this page.

## SIMD kernels: `transformers/src/kernel/` (11 files)

| File | Role |
|---|---|
| `flash_attention.cpp` | Flash-attention kernel path |
| `kernel_gemm.cpp` | GEMM kernel |
| `kernel_production.cpp` | Production kernel set |
| `kernel_tl.cpp` | Tile-loop kernel lineage |
| `int8_quant.cpp` | INT8 quantized kernel support |
| `kernel_quant4.cpp` | 4-bit quantized kernel |
| `kernel_quant8.cpp` | 8-bit quantized kernel |
| `kernel_q3.cpp` | 3-bit tier kernel |
| `kernel_q6.cpp` | 6-bit tier kernel |
| `kernel_q12.cpp` | 12-bit tier kernel |
| `kernel_q24.cpp` | 24-bit tier kernel |

Kernel contract: parity with reference math, loud bounds (no silent
overflow into adjacent memory), and no dead kernels. Every file
must be reachable from a caller or a registered test
(`test_kernel`, `test_simd_math`, `test_math`, `test_math_tiled`).

## GPU backends: `transformers/src/backend/` (22 entries)

Core entries: `backend.cpp`, `gpu_compute.cpp`,
`gpu_compute_full.cpp`, `gpu_extras.cpp`, `igpu_zero_copy.cpp`,
`vulkan_gemm_spirv.h`, and the `shaders/` directory.

One `gpu_compute_<target>.cpp` per device family (15 targets):

| Target file | Family |
|---|---|
| `gpu_compute_cuda.cpp` | NVIDIA CUDA |
| `gpu_compute_hip.cpp` | AMD HIP |
| `gpu_compute_metal.cpp` | Apple Metal |
| `gpu_compute_opencl.cpp` | OpenCL |
| `gpu_compute_vulkan.cpp` | Vulkan compute |
| `gpu_compute_sycl.cpp` | SYCL |
| `gpu_compute_webgpu.cpp` | WebGPU |
| `gpu_compute_openvino.cpp` | OpenVINO |
| `gpu_compute_cann.cpp` | CANN (Ascend) |
| `gpu_compute_hexagon.cpp` | Qualcomm Hexagon |
| `gpu_compute_musa.cpp` | MUSA |
| `gpu_compute_zdnn.cpp` | ZDNN |
| `gpu_compute_zendnn.cpp` | ZendNN |
| `gpu_compute_virtgpu.cpp` | Virtual GPU |
| `gpu_compute_rpc.cpp` | RPC backend |

Honesty contract (binding): real-device-only. A backend present in
source but unavailable on the current machine is documented as
unavailable; capability checks fail loud (`test_gpu_capability`,
`test_backends_realonly`, `test_quant_first_backends`,
`test_cuda_backend` where applicable). Presence in the tree is
never a support claim. The engine verification matrix record
(`transformers/docs/backend-verification-matrix.md`, titled for 16
unverified tensor-core backends with dated expansion sections)
carries per-backend evidence state.

## Math library: `transformers/src/math/` (6 files)

`math.cpp` (portable scalar), `simd_math.cpp`, `math_avx2.cpp`,
`math_avx2_vec.cpp`, `math_avx2_tiled.cpp`, `math_avx512.cpp`.
One numerics definition with several instruction-set
realizations, parity-tested (`test_math`, `test_simd_math`,
`test_math_tiled`) so scalar and SIMD paths cannot silently
diverge. Headers: `math.h`, `simd_math.h`, `math_avx512.h`,
`math_tiled.h` in `include/quant/`.

## GLE: `src/gle/`

Small support subtree with its own telemetry guard
(`test_gle_telemetry`). Documented here as substrate support code;
its depth record stays at engine level.

## Inferno

Inferno is the engine's kernel-and-training engine: scheduler,
format information, training simulation, and benchmarking, in its
own top-level folder (`transformers/inferno/`, five files) with
public headers `inferno.h`, `inferno_kernel.h`, and
`inferno_integration.h`. By operator ruling for this
documentation set, Inferno is categorized under backends and
kernels. Full page: `inferno/README.md` in this folder. Engine
record: `transformers/docs/backend-and-kernels/inferno/INFERNO.md`, indexed under
`transformers/docs/backend-and-kernels/inferno/`.

## Cross-links

Codec consuming these kernels: `../formats-and-ladder/README.md`.
Training consuming this substrate: `../training/README.md` (link
only for Inferno). Inference consuming both:
`../inference-and-serving/README.md`. Engine depth:
`transformers/docs/backend-and-kernels/README.md`.

## Detailed annex: substrate verification matrix

| Surface | Guard tests (live names) | Failure meaning |
|---|---|---|
| Kernels | `test_kernel`, `test_simd_math` | Parity or bounds regression |
| Math realizations | `test_math`, `test_math_tiled` | Scalar/SIMD divergence |
| GPU capability | `test_gpu_capability`, `test_backends_realonly` | Capability dishonesty |
| Quant-first backends | `test_quant_first_backends` | Ordering regression |
| CUDA where present | `test_cuda_backend` | Device-path regression |
| GLE | `test_gle_telemetry` | Telemetry surface drift |
| Inferno | `test_inferno_pin` | Surface contract drift |

## Backend-claim protocol

1. Name the target file (`gpu_compute_<target>.cpp`).
2. Name the host and toolchain the claim was verified on.
3. Cite the capability guard output, not file presence.
4. If unavailable on this host, write "unavailable here" and stop.
5. Matrix records carry the per-backend evidence state; quote
   the latest dated section, with its date.

## Cross-reference closure (expanded)

Inferno: `inferno/README.md` in this folder. Codec consumers:
`../formats-and-ladder/README.md`. Training consumers (link only
for Inferno): `../training/README.md`. Inference consumers:
`../inference-and-serving/README.md`. Engine depth:
`transformers/docs/backend-and-kernels/README.md`.

## Detailed annex 2: substrate-claim evidence form

| Claim | Required evidence |
|---|---|
| Kernel parity | Kernel/math guard names plus run output |
| Backend support | Host, toolchain, capability guard output |
| Backend unavailable | Matrix section plus date |
| Inferno surface | Five files plus three headers listed live |
| Math realization | Scalar/SIMD parity guard names |

## Cross-reference closure (annex 2)

Inferno: `inferno/README.md` in this folder. Codec:
`../formats-and-ladder/README.md`. Training (link only):
`../training/README.md`. Inference:
`../inference-and-serving/README.md`. Engine depth:
`transformers/docs/backend-and-kernels/README.md`.
