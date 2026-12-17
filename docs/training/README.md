# Training

How models are trained in the engine, at file level. First, the
binding category note:

> Inferno is not documented here. Inferno belongs to backends and
> kernels: `../backend-and-kernels/inferno/README.md`. This page
> links to it and contains none of it.

## Trainer engines (`transformers/engines/trainer/`)

`engines/trainer/` splits by model kind: `dense/`, `moe/`,
`multimodal/`. Shared sources live in `src/trainer/` (29 files,
grouped below). The trainer has its own native format id-space,
deliberately separate from the wire ladder in
`include/quant/types.h`: training-time representations are an
internal concern, and only exported checkpoints cross into the
wire formats documented in `../formats-and-ladder/README.md`.

## `src/trainer/` file map (29 files, by concern)

| Concern | Files |
|---|---|
| Core loop | `trainer_core.cpp`, `trainer_data.cpp`, `training_utils.cpp`, `eval.cpp` |
| Native low-bit path | `native_trainer.cpp`, `native_weight.cpp`, `qckpt_optimizer_bridge.cpp` |
| Fine-tuning | `fine_tuning.cpp`, `finetune.cpp` |
| Reinforcement paths | `trainer_rl.cpp`, `trainer_rl_ops.cpp`, `reward.cpp`, `rollout_worker.cpp` |
| Distributed | `ddp.cpp`, `fsdp.cpp`, `pipeline.cpp`, `tensor_parallelism.cpp` |
| Memory-offload optimizers | `zero_optimizer_core.cpp`, `zero_optimizer_mem.cpp`, `zero_offload.cpp` |
| Hyperparameters and scheduling | `optimizer.cpp`, `scheduler.cpp`, `hpo_nas.cpp` |
| Data streaming | `hf_streamer.cpp` |
| MoE training | `moe_trainer.cpp` |
| Continual and code generation | `continual_engine.cpp`, `code_gen.cpp` |
| Research | `research_eain.cpp` |

Public headers mirror this surface in `include/quant/`
(`trainer.h`, `native_trainer.h`, `native_weight.h`,
`fine_tuning.h`, `finetune.h`, `optimizer.h`, `scheduler.h`,
`ddp.h`, `fsdp.h`, `tensor_parallelism.h`, `zero_optimizer.h`,
`autograd.h`, `autograd_functions.h`, `hf_streamer.h`).

## Native low-bit pre-training (Sunforge)

Below 2 BPW, post-training quantization cannot honestly reach the
project quality floor: the information is not there to recover
after the fact. The recorded direction (decision D-62) is genuine
native low-bit pre-training: train from initialization at the
target representation (around 1.75 to 2.00 BPW), with no
post-training quantization step and no fake-quantization stand-in.
Gradients and the optimizer may use higher precision; the
persisted representation stays native low-bit. This is a recorded
programme with measured gates, not a finished claim. Any quality
statement about sub-2-BPW delivery must cite a model-level
measurement, and post-training caps stay honest with the physics
bound stated until measurements say otherwise (decision D-61
family, as amended by D-62).

## Checkpoints: `.qckpt`

Training checkpoints use the `.qckpt` format (decision D-63). Its
job is to preserve the native low-bit representation across
training restarts, so a resumed run continues from the same
discrete state it saved, with no round-trip through a
higher-precision master copy. Engine record (read in place):
24-byte packed `QCK1` header (version 1.0.0 encoding, SHA flag,
tensor/section counts, config size), config blob, format table
with the same 9-byte entries as `.quant`, tensor table, blocks
with framing identical to `QuantWriter` blocks, named sections
(`optimizer.adamw` with `QOPT` payload version 1, `trainer.meta`),
and a 32-byte SHA-256 trailer with domain-separated generation
semantics. Reader rules are fail-closed and bounds-checked.
Engine-depth record: `transformers/docs/quant-formats-and-quality/qckpt-format.md`,
indexed under `transformers/docs/quant-formats-and-quality/`.

## Fine-tuning and reinforcement paths

Engine capabilities in this area include native fine-tuning in
quantized formats and GRPO training paths, each covered by
registered tests. The test names are the contract: if a capability
is not exercised by a registered test, treat it as unverified
until a test exists.

## Guard tests by live name

`test_trainer`, `test_trainer_core`, `test_trainer_engine`,
`test_trainer_moe_multimodal`, `test_unified_trainer`,
`test_training`, `test_training_features`, `test_native_quant`,
`test_native_weight`, `test_fine_tuning`, `test_grpo`,
`test_rll_e2e`, `test_optimizer`, `test_moe_training`,
`test_continual_anticollapse`, `test_unsloth_training`,
`test_code_gen`, `test_qckpt`.

## Where training meets the substrate

Training loops run on the same SIMD kernels and GPU backends as
inference. That shared substrate (kernels, backends, math, and the
Inferno engine) is documented once under
`../backend-and-kernels/README.md`. Trainer engines consume it;
they do not redefine it.

## Detailed annex: trainer-surface ownership

| Capability | Primary files | Guard names |
|---|---|---|
| Dense training | `trainer_core.cpp`, engine `dense/` | `test_trainer_core`, `test_trainer_engine` |
| MoE training | `moe_trainer.cpp`, engine `moe/` | `test_moe_training`, `test_trainer_moe_multimodal` |
| Multimodal training | Engine `multimodal/` | `test_trainer_moe_multimodal`, `test_unified_trainer` |
| Native low-bit | `native_trainer.cpp`, `native_weight.cpp` | `test_native_quant`, `test_native_weight` |
| Fine-tuning | `fine_tuning.cpp`, `finetune.cpp` | `test_fine_tuning` |
| GRPO and RL | `trainer_rl*.cpp`, `reward.cpp`, `rollout_worker.cpp` | `test_grpo`, `test_rll_e2e`, `test_rollout_worker` |
| Distributed | `ddp.cpp`, `fsdp.cpp`, `pipeline.cpp`, `tensor_parallelism.cpp` | Trainer-engine suite names |
| ZeRO offload | `zero_optimizer_*.cpp`, `zero_offload.cpp` | Trainer-engine suite names |
| Continual | `continual_engine.cpp` | `test_continual_anticollapse` |
| Checkpoints | `qckpt_optimizer_bridge.cpp` | `test_qckpt` |

## Checkpoint round-trip checklist

- [ ] Save through the `.qckpt` suffix path.
- [ ] Reload verifies the SHA trailer when the flag bit is set.
- [ ] Optimizer moments restore by parameter name.
- [ ] Unknown names or count mismatches fail loudly.
- [ ] Native low-bit blocks persist without FP master copies.

## Cross-reference closure (expanded)

Substrate (Inferno excluded here by ruling):
`../backend-and-kernels/README.md`. Checkpoint record:
`transformers/docs/quant-formats-and-quality/qckpt-format.md`. Engine training index:
`transformers/docs/training/README.md`. Formats:
`../formats-and-ladder/README.md`.

## Detailed annex 2: trainer-change checklist

- [ ] Engine folders versus shared sources distinguished.
- [ ] Checkpoint path exercised through `.qckpt` suffix.
- [ ] Optimizer restore verified by parameter name.
- [ ] Native low-bit persistence stated without FP round-trip.
- [ ] Guard tests named and recorded.
- [ ] Inferno referenced by link only.

## Cross-reference closure (annex 2)

Substrate: `../backend-and-kernels/README.md`. Checkpoint
record: `transformers/docs/quant-formats-and-quality/qckpt-format.md`. Engine training
index: `transformers/docs/training/README.md`. Formats:
`../formats-and-ladder/README.md`.
