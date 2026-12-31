# Completion Plan — 2026-12-31

Operator order: "Kuchh bhi bachna nahi chahiye; jo cheej add karenge wo har
cheej finalized, polished, tested chahiye hogi." This page is the consolidated
work plan: formats, the two archive trees, and the security-audit backlog,
each measured from the live tree on 2026-12-31. Every future slice updates a
row here rather than starting a new register.

## The standard (locked)

A slice is DONE only when all four hold, with evidence:

1. The code is complete — no stub, no TODO, no "tracked, not implemented".
2. Its tests exist and pass in CI (the full suite, not a subset).
3. The docs state the shipped behavior, not the plan.
4. A real-device run where hardware is involved (the Kaggle GPU lane).

Anything less stays PENDING; "prepared" is never reported as "done".

## 1. Formats — wire-ready, compute-thin (measured)

Live state:

| Fact | Evidence (2026-12-31) |
|---|---|
| Live formats: 156 | `include/quant/types.h: FORMAT_COUNT = 156` |
| Encode/decode + BPW + finiteness | `test_format_audit`: **156/156 rows ok, BPW violations 0, non-finite decodes 0** |
| Malformed-payload safety | `test_fuzz_codec`: 69-format corpus then, now the ladder set; 0 crashes |
| Native quantized compute | **3 kernel families** in `src/kernel/kernel_production.cpp` (`gemv_quant_tiled` uniform, `gemv_quant4_tiled`, `gemv_quant8_tiled`) |
| Per-format SIMD dispatch | none: `src/math/math_avx2*.cpp` has no `case Q_` dispatch — SIMD covers float math only |

**The gap** is not wire correctness (all 156 pass); it is the compute path: a
format other than the three kernel families decodes to float and then runs
float math. "Every format ready" therefore means:

- [ ] F1. A measured dequant+gemv (or native gemv) kernel path per format
      family (156 formats collapse into ~20 kernel shapes by bit layout;
      each shape gets scalar + AVX2 + AVX-512 + GPU variants and a bench).
- [ ] F2. Per-format AVX2/AVX-512 dispatch in the math layer, with a
      correctness test per format against the scalar reference.
- [ ] F3. A format × kernel parity test: every one of the 156 formats
      round-trips through the compute path, not just the codec.
- [ ] F4. The Kaggle GPU lane proves the CUDA path for these formats once
      the driver chain (currently being diagnosed) is fixed.

## 2. The two archive trees (measured 2026-12-31)

### `_archive/_refer` — 1.7 GB, 14 upstream projects

| Project | Size | What it holds | Port status |
|---|---:|---|---|
| llama.cpp | 404M | archs, converters, ggml kernels | archs 151 built; converters 33/132 done (99 untouched); kernels: 3 families vs their 12 backends |
| awq / autoawq / auto_gptq / gptq / bitsandbytes | ~1.0G | quant methods + kernels | implementable ideas not yet mined (license-barred excluded) |
| vllm | 190M | paged attention, continuous batching, scheduler | **not ported** |
| transformers | 107M | 130 arch reference defs, tokenizer.json spec | partially (tokenizer, some configs) |
| exllamav3 | 36M | EXL3 codec ideas, dynamic sampling | **not mined** |
| unsloth | 330M | LoRA/QLoRA training tricks | trainer has LoRA; their kernels not mined |
| mlx / mlx-lm | ~55M | Apple-silicon kernels, quant formats | **not mined** |
| lemonade | ~5M | local server UX patterns | **not mined** |
| ggml | 51M | base tensor library | vendored via our fork |

- [ ] A1. Per-project mining note: what is implementable, what is
      license-barred (with the license quoted), what is already covered.
- [ ] A2. vLLM serving port: paged attention + continuous batching
      (the largest single port).
- [ ] A3. exllamav3 + mlx codec/kernel ideas mined into F1's kernel list.
- [ ] A4. bolt/llama.cpp converter batch (the 99 untouched of 132).

### `_archive/_draft` — 295 MB, the planning record

The grind queue (`telemetry/TODO-TREE.md`) is the authoritative backlog:
T1..T15 with the explicit open set below. **The in-repo digest lives at
`docs/telemetry-and-planning/grind-dashboard-detail.md`; this plan defers to
it and tracks only the deltas.**

- [ ] D1. T1.2 – T1.6 (Loop Transformers design decisions + experiments)
- [ ] D2. T2.1 – T2.2 (traditional baseline scan + bench protocol)
- [ ] D3. T3.1, T3.4 (quality-floor rulings, header ruling)
- [ ] D4. T4.1 – T4.4 (**Loop Quantization — Track B, world-first**)
- [ ] D5. T5.1 – T5.3 (mix-quant research + MX ruling + audit 2)
- [ ] D6. T6.1, T6.2, T6.4 (NCM appendix, merger design, audit 3)
- [ ] D7. T7.1 – T7.3 (EAIN scope, stack, benches)
- [ ] D8. T8.1 – T8.3 (Inferno breakdown + audits 4–10 + gap review)
- [ ] D9. T11.1 – T11.3 (archive mining into the repo docs)
- [ ] D10. T12.1 – T12.4 (PDF audit + recovery)
- [ ] D11. T13.1 – T13.2 (publishable research package; operator-led)
- [ ] D12. Draft Spark completion: QuantMagic edge cases, fusion-imatrix
      calibration integration, Fusion Attention per-backend kernels
      (formats track F* feeds this)

## 3. Security audits — 1/10 done (measured)

From the grind queue's own rows (`TODO-TREE.md`):

| # | Slice | State |
|---|---|---|
| 1 | Quant wire path (memcmp NUL, legacy aliases, truncated-header overreads) | **DONE 2026-11-13**, 4 fixes + regression |
| 2 | MX quarantine enforcement (no MX id in the wire path) | open (T5.3) |
| 3 | Generation paths (V20 class: JIT-emitted C++ bounds) | open (T6.4) |
| 4–10 | Inferno set: memory-safety, dead code, bench honesty, plus the remaining named surfaces | open (T8.2) |

- [ ] S1. Audit 2: MX quarantine (with `test_mx_quarantine` as the gate)
- [ ] S2. Audit 3: generation paths (the V20 boundary class)
- [ ] S3. Audits 4–10 split into named slices **before** starting, each with
      its own evidence line; the queue only says "across Inferno" today,
      which is not a scope.

## Ordering (highest value first)

1. **S1 → S2 → S3** (security cannot wait; each is scoped and testable).
2. **F1 → F2 → F3** (the formats gap: kernel shapes, SIMD dispatch, parity).
3. **A2** (vLLM serving) alongside F1, because the scheduler needs the same
   kernel shapes.
4. **D4** (Loop Quantization) once F1 exists — it rides the kernel work.
5. The rest of D* in queue order.

## Standing rules for every row above

- One slice to 100% before the next (grind rule).
- A test is never weakened; a red gate is repaired at its cause.
- Every done claim carries command + output + file:line.
- Hardware claims need the real-device run (the Kaggle lane).
- The dashboard digest is updated with each completed slice.

## Cross-references

Grind queue digest: `docs/telemetry-and-planning/grind-dashboard-detail.md`.
Decisions: `docs/decisions-and-rules/`.
Formats: `docs/quant-formats-and-quality/`.
Engine TODO census: `docs/planning-audits-and-history/engine-todo-census.md`.
