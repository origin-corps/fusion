# Transformers Engine — Deep Map

`transformers/` is Transformers-Fusion: a C++20 quantization engine
that owns its wire formats end to end. This page is the deep,
file-level map of the live tree; every listing was read from the
actual folders while writing it. Engine-depth documentation lives
in `transformers/docs/` (index: `../../transformers/docs/README.md`).

## Public headers: `include/quant/` (165 entries)

| Header group | Live examples |
|---|---|
| Ladder and wire | `types.h` (`FORMAT_COUNT = 156`, `kFormatValid`), `format_compat.h`, `format_registry.h`, `format_planner.h`, `constants.h`, `wire_dequant.h` |
| Codec and quantizers | `block_codec.h`, `codebook.h`, `quant_format.h`, `quant_engines.h`, `ste_quantizer.h`, `qat.h`, `vector_quantizer.h`, `mx_ha.h`, `staircheck.h`, `fusion_imatrix.h`, `hash_digest.h`, `qckpt_format.h` |
| Model and architecture | `model.h`, `transformer.h`, `tensor.h`, `tensor_view.h`, `arch_catalog.h`, `arch_executor.h`, `arch_graph.h`, `arch_model.h`, `arch_models.h`, `arch_registry.h`, `arch_features.h` |
| Attention and cache | `kv_cache.h`, `kv_cache_quant4.h`, `flash_attention.h`, `attention_gate.h`, `server_kv_paging.h` |
| MoE and hybrid | `moe_model.h`, `moe_trainer.h`, `moe_enhance.h`, `moe_variants.h`, `hybrid_moe_model.h`, `hybrid_block.h`, `hybrid_expert.h`, `hybrid_scheduler.h`, `mommoe_block.h`, `native_quant_moe.h`, `expert_parallel.h`, `expert_prefetch.h` |
| Multimodal and MTMD | `multimodal.h`, `multimodal_cross_attn.h`, `fusion_mtmd.h`, `fusion_mtmd_text.h`, `fusion_mtmd_helper.h`, `vision.h`, `audio.h`, `image.h`, `video.h`, `ocr.h` |
| Training | `trainer.h`, `native_trainer.h`, `native_weight.h`, `optimizer.h`, `autograd.h`, `autograd_functions.h`, `fine_tuning.h`, `finetune.h`, `ddp.h`, `fsdp.h`, `tensor_parallelism.h`, `zero_optimizer.h`, `training_utils.h` |
| Inference and serving | `generator.h`, `inference_opt.h`, `model_server.h`, `production.h`, `production_internal.h`, `speculative_decoder.h`, `mtp_draft_model.h`, `sampler.h` |
| Backends and kernels | `backend.h`, `gpu_compute.h` plus per-vendor `gpu_compute_*.h`, `igpu_zero_copy.h`, `kernel.h`, `kernel_production.h`, `simd_math.h`, `math.h`, `math_avx512.h`, `math_tiled.h` |
| Inferno | `inferno.h`, `inferno_kernel.h`, `inferno_integration.h` |
| Tokenizer and text | `tokenizer.h`, `bpe_tokenizer.h`, `vocab.h`, `text.h`, `text_utf8.h`, `text_unicode.h` |
| Data and import | `dataset.h`, `dataloader.h`, `mmap_dataloader.h`, `hf_streamer.h`, `parquet_streamer.h`, `gguf_min.h`, `mock_gguf.h`, `qwen35_engine.h`, `qwen35_tokenizer.h` |
| Research modules | `research_eain.h`, `research_ncm.h`, `research_mor.h`, `research_outlier.h`, `research_codebook_merger.h` |
| AGI layer | `agi.h`, `agi_utils.h`, `continual_engine.h`, `meta_cognition.h`, `self_eval.h`, `world_model.h`, `multi_agent.h` |

A public header is an API claim: it must be implemented under
`src/` (or be a genuinely header-only utility) and reachable. No
dead public surface.

## Source tree by folder (final listings)

`src/codec/` (22 files): block codec core; format semantics,
registry, planner; codebook family; split quant engines
(`core`, `fp`, `quant`, `quant1`, `quant2`, `quant4`, `quant8`);
STE and QAT paths; MX hardware-aware path; imatrix and outlier
research; hash digest; `.qckpt` format; staircheck.

`src/model/` (34 entries including `arch/`): transformer core,
arch factory/executor/graph and wire-names include; KV cache and
quantized KV cache; wire dequantization plus tables; MoE core,
model, variants, enhance, advanced support; hybrid block/expert/
model/scheduler; MoM-MoE block; native quant MoE; expert
parallelism and prefetch; autograd engine/functions/gradients;
mock GGUF; quantized-architecture load; research MoR/NCM hooks;
quantized-test cores.

`src/inference/` (14 files): generator, sampler, attention, KV,
paging, optimization, low-precision, serving entry, speculative
decoding (three files), grammar, JSON schema and schema-to-grammar.

`src/trainer/` (29 files): grouped in `../training/README.md`.

`src/kernel/` (11), `src/backend/` (22 entries), `src/math/`
(6), `src/gle/`: grouped in `../backend-and-kernels/README.md`.

`engines/`: `inference/`, `quant/`, `trainer/` with trainer split
into `dense/`, `moe/`, `multimodal/`.

`inferno/` (5 files): scheduler pair, format info, training
simulator, bench. Category: backends and kernels, never training.
Deep page: `../backend-and-kernels/inferno/README.md`.

`tests/` (152 entries): test sources, `testing.h`,
`CMakeLists.txt`, synth-file headers. The registered subset is
defined by `tests/CMakeLists.txt`; never quote a prose test count.
Guard names cited across this documentation set (wire budgets,
format registry completeness, staircheck, MX quarantine, Inferno
pin, qckpt, KV cache, server paging) are live test-file names.

## Ladder contract in one paragraph

Name equals wire: a format named for `B` bits per weight costs
exactly `B` BPW on the `.0/.25/.50/.75` grid. `FORMAT_COUNT = 156`
live in `types.h` today. M/H tiers add exact refinement bytes;
GRP grouping lives in the tiers (budget proof); MX is quarantined,
not deleted; old `.quant` files decode via legacy remap or fail
loudly. Full treatment: `../formats-and-ladder/README.md`.

## Build and test

```powershell
cmake --build transformers/build-norm
ctest --test-dir transformers/build-norm -C Release --output-on-failure
```

## Where to go next

| Topic | Superproject page | Engine depth |
|---|---|---|
| Formats/codec | `../formats-and-ladder/README.md` | `transformers/docs/quant-formats-and-quality/` |
| Model records | this page | `transformers/docs/codec-and-model/` |
| Training | `../training/README.md` | `transformers/docs/training/` |
| Backends/kernels/Inferno | `../backend-and-kernels/README.md` | `transformers/docs/backend-and-kernels/` |
| Inference/serving | `../inference-and-serving/README.md` | `transformers/docs/inference-and-serving/` |
| Converters | — | `transformers/docs/converters-and-compatibility/` |

## Detailed annex: header-surface ownership

| Surface | Examples | Owning deep page |
|---|---|---|
| Ladder registry | `types.h`, `format_compat.h` | `../formats-and-ladder/README.md` |
| Codec implementation | `block_codec.h`, `quant_engines.h` | `../formats-and-ladder/README.md` |
| Model architecture | `arch_*.h`, `transformer.h` | this page, model section |
| MoE and hybrid | `moe_*.h`, `hybrid_*.h` | this page, model section |
| Training | `trainer.h`, `native_trainer.h` | `../training/README.md` |
| Inference | `generator.h`, `model_server.h` | `../inference-and-serving/README.md` |
| Kernels and backends | `kernel.h`, `gpu_compute*.h` | `../backend-and-kernels/README.md` |
| Inferno | `inferno*.h` | `../backend-and-kernels/inferno/README.md` |
| Tokenizer | `tokenizer.h`, `bpe_tokenizer.h` | this page, tokenization row in source map |
| Import and data | `gguf_min.h`, `hf_streamer.h` | engine converters category |

## Test-surface ownership (by live test-file name)

| Surface | Guard names |
|---|---|
| Wire budgets and formats | `test_wire_budgets`, `test_format_registry_complete`, `test_wire_edge_cases` |
| Codec fuzz | `test_fuzz_codec` (claimed-plus-one-byte allowance on record) |
| Staircase and tiers | `test_staircheck`, `test_monotonicity`, `test_tier_order` |
| MX quarantine | `test_mx_quarantine` |
| Checkpoints | `test_qckpt`, `test_quant_sha256_tag`, `test_sha256_corrupt` |
| Kernels and math | `test_kernel`, `test_simd_math`, `test_math`, `test_math_tiled` |
| Backends | `test_gpu_capability`, `test_backends_realonly`, `test_quant_first_backends` |
| Inferno | `test_inferno_pin` |
| KV cache and serving | `test_kv_cache_full`, `test_server_kv_paging`, `test_inference_batch` |
| Grammar | `test_grammar_integration`, `test_json_schema_to_grammar` |

## Cross-reference closure (expanded)

Superproject index: `../README.md`. Architecture:
`../architecture/README.md`. Getting started:
`../getting-started/README.md`. Reference glossary:
`../reference/README.md`. Engine set index:
`../../transformers/docs/README.md`.

## Detailed annex 2: map-maintenance rules

1. Header-surface claims are re-listed before reuse.
2. Source-folder counts are re-listed on any tree change.
3. Test names cited are live file names, verified by listing.
4. Registered-test counts come from CMake, never from prose.
5. Inferno references always resolve to the nested page.

## Cross-reference closure (annex 2)

Index: `../README.md`. Architecture: `../architecture/README.md`.
Getting started: `../getting-started/README.md`. Reference:
`../reference/README.md`. Engine index:
`../../transformers/docs/README.md`.
