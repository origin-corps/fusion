# Inference and Serving

How a quantized model runs: generation, sampling, paging, KV
cache, speculative paths, grammar-constrained output, and the
production serving stack. File maps below are live listings read
while writing this page.

## `src/inference/` file map (14 files)

| Concern | Files |
|---|---|
| Generation core | `generator.cpp` |
| Sampling | `sampler.cpp` |
| Attention path | `inference_attention.cpp` |
| KV and paging | `inference_kv.cpp`, `inference_paging.cpp` |
| Optimization and low precision | `inference_opt.cpp`, `inference_lowprec.cpp` |
| Serving entry | `inference_serve.cpp` |
| Speculative decoding | `inference_speculative.cpp`, `speculative_decoder.cpp`, `mtp_draft_model.cpp` |
| Grammar-constrained output | `grammar.cpp`, `json_schema.cpp`, `json_schema_to_grammar.cpp` |

Headers mirror the surface in `include/quant/`: `generator.h`,
`inference_opt.h`, `sampler.h`, `speculative_decoder.h`,
`mtp_draft_model.h`, `grammar.h`, `json_schema.h`,
`json_schema_to_grammar.h`, `server_kv_paging.h`.

## KV cache and paging

Standard attention pays KV cache linear in sequence length
(`src/model/kv_cache.cpp`, plus `kv_cache_quant4.cpp` as the
quantized-cache variant; headers `kv_cache.h`,
`kv_cache_quant4.h`). Paging (`inference_paging.cpp`,
`server_kv_paging.h`) manages blocks for sequences in flight and
prompt-cache reuse on the server side. Engine-depth record:
`transformers/docs/inference-and-serving/kv-cache-audit.md`, indexed from
`transformers/docs/inference-and-serving/` without moving the file.

Cache behavior is a correctness surface, not only a performance
surface: a cache bug produces wrong tokens. Cache and paging
changes therefore ship with the regression tests named below.

## Constant-memory attention alternative

Alongside standard softmax attention, the engine carries the
constant-memory attention line (Cender): a fixed-size recurrent
state per layer whose memory does not depend on sequence length.
Its design theorems and verification gates (needle sweeps,
resident-memory flatness) are documented in
`../research-and-theorems/README.md`. The distinction is kept
deliberately everywhere: a design theorem is not a measured
result, and no serving claim in this set treats it as one.

## Speculative and draft paths

`speculative_decoder.cpp` and `mtp_draft_model.cpp` implement
draft-model speculation in the MTP lineage. Guards by live name:
`test_speculative_eagle3`, `test_mtp_draft_model`,
`test_fusion_sampler_numerics`, `test_fusion_sampler_remainder`,
`test_sampler`, `test_sampling_portable`.

## Grammar-constrained generation

`grammar.cpp` and `json_schema_to_grammar.cpp` turn
schema-constrained prompts into grammar-bounded decoding.
Guards: `test_grammar_integration`, `test_grammar_parser`,
`test_grammar_portable`, `test_json_schema`,
`test_json_schema_to_grammar`.

## Serving stack

| Layer | Live home |
|---|---|
| Model server | `src/model_server/` (generation lifecycle, manifest consumption, multimodal variants) |
| Production core | `src/server/` (`production` lineage: prompt-cache export, contract surface, base64 token path) |
| Engine-level inference | `engines/inference/` |

Multimodal model code (`src/multimodal/`, `src/fusion_mtmd/`)
feeds the same generator, paging, and serving stack through the
MTMD port; its runtime-verification record is indexed in the
engine set under codec-and-model.

## Guard tests for the serving path

`test_kv_cache_full`, `test_kv_cache_quant4`,
`test_server_kv_paging`, `test_server_prompt_cache_export`,
`test_server_quant_serving`, `test_server_contract`,
`test_server_base64_tokens`, `test_inference_batch`,
`test_inference_opt`, `test_inference_pool`, `test_production`,
`test_streaming_empty_prompt`, and `paged_kv_4m_test.cpp`.

## Identity at serve time

Serving consumes the three-source identity agreement (registry,
manifest, decision log): checkpoint bytes decode exactly as
named, with no format translation between training output and
serving input, because the wire contract in
`../formats-and-ladder/README.md` guarantees the meaning of the
bytes.

## Detailed annex: serving-claim evidence table

| Claim | Required evidence |
|---|---|
| Batch throughput | `test_inference_batch` measured output, dated |
| Optimization benefit | `test_inference_opt` plus measured run |
| KV-cache correctness | `test_kv_cache_full` / `test_kv_cache_quant4` |
| Paging at scale | `test_server_kv_paging`, paged-KV test file |
| Prompt-cache reuse | `test_server_prompt_cache_export` |
| Speculation benefit | Draft guard tests plus measured acceptance data |
| Grammar bound enforced | Grammar guard tests by name |
| Production contract | `test_production`, `test_server_contract` |

## Reading order for serving changes

1. Generator and sampler files for decode-loop shape.
2. KV and paging files for state ownership.
3. Attention file for variant selection.
4. Speculative files for acceptance semantics.
5. Grammar and schema files for output bounds.
6. Server entry and production core for lifecycle.
7. Guard tests named above, run and recorded.

## Cross-reference closure (expanded)

Cache audit record: `transformers/docs/inference-and-serving/kv-cache-audit.md`
(indexed in the engine inference category). Formats:
`../formats-and-ladder/README.md`. Engine inference index:
`transformers/docs/inference-and-serving/README.md`.

## Detailed annex 2: claim-evidence pairing

| Claim type | Evidence pairing required |
|---|---|
| Throughput | Batch/optimization guard runs, dated |
| Cache correctness | KV guard tests by exact name |
| Speculation benefit | Acceptance data plus guard tests |
| Grammar enforcement | Grammar guard tests by exact name |
| Production readiness | Production and contract guard tests |

## Cross-reference closure (annex 2)

Cache audit: `transformers/docs/inference-and-serving/kv-cache-audit.md`. Formats:
`../formats-and-ladder/README.md`. Engine inference index:
`transformers/docs/inference-and-serving/README.md`. Theorems:
`../research-and-theorems/README.md`. Research
theorems: `../research-and-theorems/README.md`.
