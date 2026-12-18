# Inferno

Category: backends and kernels. Not training. This ruling is
stated on every Inferno page in all three documentation sets so
the engine can never be misfiled by a single-set reader.

Inferno is the engine's kernel-and-training engine, held as a
self-contained top-level folder (`transformers/inferno/`) so it
can be scheduled, simulated, and benchmarked as one unit. The
canonical engine record is `transformers/docs/backend-and-kernels/inferno/INFERNO.md`; this
page is its superproject-level map, written from the live tree.

## Live source surface: `transformers/inferno/` (5 files)

| File | Role |
|---|---|
| `inferno_scheduler.h` | Scheduler interface: the ordering and dispatch contract other code compiles against |
| `inferno_scheduler.cpp` | Scheduler implementation |
| `inferno_format_info.cpp` | Format-information surface: which ladder formats exist and what they cost, exposed to the engine |
| `inferno_training_sim.cpp` | Training-workload simulator: exercises training-shaped load through the kernel engine without a full training run |
| `inferno_bench.cpp` | Inferno benchmark harness: measured numbers only, because bench honesty applies to every printed number |

## Public headers: `include/quant/`

| Header | Role |
|---|---|
| `inferno.h` | Top-level Inferno API |
| `inferno_kernel.h` | Kernel-engine surface |
| `inferno_integration.h` | Integration seam into the wider engine |

A header in this list is an API claim: it must be implemented in
`inferno/` (or be a caller-visible definition) and reachable. No
dead public surface.

## Guard test

`transformers/tests/test_inferno_pin.cpp` pins the Inferno surface
against drift. If the folder, the headers, or the scheduling
contract change shape, this test is the tripwire that forces the
documentation and the code to be updated together.

## The canonical record, reconciled honestly

`INFERNO.md` self-titles as a training-engine specification. Its
read header block records a target device (AMD Radeon Vega iGPU,
Windows x64), a compiler line (Clang, C++20, Ninja, MSVC runtime),
and a build directory with its configure command. Its section map
covers an executive mandate, device specification, a 32x mandate,
architecture, dense/MoE/multimodal engine catalogs, training-system
decisions, PyTorch-to-engine parity, a performance plan, a
device-coverage plan, verified fixes, a modality matrix, test and
verification, conventions, roadmap, file-map reference, manifest,
and appendices A through S including pseudocode for the training
loop, measured benchmark references for its host, a backend probe
matrix, a historical 75-case test index, failure taxonomy, and
maintenance rules.

Reconciliation, stated once and applied everywhere: the record's
title describes what Inferno's engine catalogs do; the category
ruling describes where the technology sits in the stack.
Scheduling, format-aware dispatch, simulation, and benchmarking
are kernel-layer substrate consumed by trainers, inference, and
the codec alike. Filing the substrate under training would bury
it under one of its consumers and duplicate its description.
Hence: backends and kernels, alongside `src/kernel/`,
`src/backend/`, and `src/math/`.

## Boundary rules

- Training documentation links here and contains no Inferno
  content (`../../training/README.md`).
- Format-cost questions route through `inferno_format_info` and
  the ladder registry in `types.h`, never through prose copies.
- Inferno capability claims require a test or a measured bench
  run. Audit scope for Inferno memory safety and breakdown stays
  open in the plan record until closed with evidence; open is
  reported as open.

## Sources

Code: `transformers/inferno/`; headers in
`transformers/include/quant/`; canonical record
`transformers/docs/backend-and-kernels/inferno/INFERNO.md`; guard
`transformers/tests/test_inferno_pin.cpp`; category context
`../README.md`.

## Detailed annex: specification-to-code traceability

| Specification concern (record section) | Live code home |
|---|---|
| Architecture (section 3) | `transformers/inferno/` plus `engines/trainer/` catalogs |
| Dense catalog (section 4) | `engines/trainer/dense/` |
| MoE/multimodal catalogs (section 5) | `engines/trainer/moe/`, `engines/trainer/multimodal/` |
| Training-system decisions (section 6) | `src/trainer/` scheduler/optimizer files |
| Parity checklist (section 7) | Trainer and kernel guard tests |
| Performance plan (section 8) | `inferno_bench.cpp` measured runs only |
| Device coverage (section 9) | `src/backend/` target files plus probe appendix |
| Verified fixes (section 10) | Named tests in the record and suite |
| Modality matrix (section 11) | `src/multimodal/`, `src/fusion_mtmd/` |
| Test index (Appendix F) | `transformers/tests/` (historical count: 75) |

## Era discipline for the record

1. Host-specific appendices (benchmarks, probes) describe their
   host and date; re-measure before quoting.
2. The 75-case test index is a historical count; the live test
   directory listing (152 entries) governs today.
3. Session-log appendices are chronology evidence, cited by date.
4. The header line-budget statement is the record's own rule for
   itself; it is not a claim about all engine headers.

## Verification checklist for Inferno-touching changes

- [ ] Category stated as backends/kernels in every citing page.
- [ ] `test_inferno_pin` included in the recorded test run.
- [ ] Bench numbers carry run provenance (host, command, output).
- [ ] No training-set page gained Inferno content (link only).
- [ ] Format-cost claims route through registry/format-info.

## Cross-reference closure (expanded)

Category parent: `../README.md`. Training boundary:
`../../training/README.md`. Canonical record:
`transformers/docs/backend-and-kernels/inferno/INFERNO.md`. Engine Inferno index:
`transformers/docs/backend-and-kernels/inferno/README.md`.

## Detailed annex 3: citation discipline

1. Cite the record title accurately when quoting it.
2. State the category ruling beside any Inferno citation.
3. Date host-bound benchmark or probe claims.
4. Label historical test counts with their era.
5. Keep training-page references as links only.

## Cross-reference closure (annex 3)

Category parent: `../README.md`. Canonical record:
`transformers/docs/backend-and-kernels/inferno/INFERNO.md`. Engine Inferno index:
`transformers/docs/backend-and-kernels/inferno/README.md`.
