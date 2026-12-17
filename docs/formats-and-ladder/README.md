# Formats and the Ladder

The format ladder is the engine's central contract: the name is
the wire. A format whose name says `B` bits per weight costs
exactly `B` BPW (bits per weight) on disk, and every wire value
sits on the `.0/.25/.50/.75` grid. Canonical registry:
`transformers/include/quant/types.h` (`FORMAT_COUNT`,
`kFormatValid`). This page adds the file-level codec map.

## Live count (read this first)

`types.h` declares `FORMAT_COUNT = 156` today. Its comment records
the progression 138, 153, 154, 156. `kFormatValid[]` is the
validity table; `wire_format_valid()` is the only predicate clamp
sites may use. Older prose stating 69 or 138 describes older
ladder states. Rule for every writer: quote the header, never
memory. The engine master table is a measured snapshot of its
bench run at the 138-format state (262 measured rows, gaussian
plus real, stated in the file as not re-fabricated); its rows are
quoted as that run, and the header is quoted for the current
count.

## BPW arithmetic

A 256-weight block at `B.00` BPW has a total wire budget of
`256 * B` bits, i.e. `bytes = BPW * 256 / 8`:

| Format | BPW | Bytes per block | Format | BPW | Bytes per block |
|---|---|---|---|---|---|
| `Q_1` | 1.00 | 32 | `Q_8` | 8.00 | 256 |
| `Q_2` | 2.00 | 64 | `Q_12` | 12.00 | 384 |
| `Q_3` | 3.00 | 96 | `Q_16` | 16.00 | 512 |
| `Q_4` | 4.00 | 128 | `Q_24` | 24.00 | 768 |
| `Q_6` | 6.00 | 192 | `Q_32` | 32.00 | 1024 |

**Budget proof (why grouped bases are plain layouts).** At name
`B.00` the wire holds `256 * B` bits. If levels consume all of
them, the remaining budget for per-group state is zero bits, a
contradiction because any group scale costs more than zero bits.
Therefore a grouped base at `.00` is the plain base layout under a
grouped name (a naming alias, never a claimed distinct codec), and
genuine grouping lives in the tiers. Dropping levels to `B-1` to
free state would spend 1.00 BPW on state and lose to the plain
format at every high-BPW family; it is never chosen.

## Tier arithmetic (exact)

| Tier | Addition | BPW effect |
|---|---|---|
| M | 1 refinement byte per 32 weights (8 bytes per 256-block; four 2-bit sub-block multipliers) | +0.25 exactly |
| H | 16 bytes per 256-block (wider search plus residual term) | +0.50 exactly |
| GRP-M | Per-16 4-bit group scale codes | grouped M tier |
| GRP-H | Per-16 affine state (4-bit scale plus 4-bit offset) | grouped H tier |

Tier selection keys off format **ID**, never the name string, so a
rename can never silently change encoder effort. Ternary tail
policy at exact 1.50: where the layout does not decompose cleanly,
drop to the largest tier that fits the budget exactly; never
inflate past the name.

## Codec file map: `transformers/src/codec/` (22 files)

| Concern | Files |
|---|---|
| Block codec core | `block_codec.cpp` |
| Format semantics | `quant_format.cpp`, `format_registry.cpp`, `format_planner.cpp` |
| Codebooks | `codebook.cpp`, `vector_quantizer.cpp`, `research_codebook_merger.cpp` |
| Quantizer engines | `quant_engines_core.cpp`, `quant_engines_fp.cpp`, `quant_engines_quant.cpp`, `quant_engines_quant1.cpp`, `quant_engines_quant2.cpp`, `quant_engines_quant4.cpp`, `quant_engines_quant8.cpp` |
| Training-side quantization | `ste_quantizer.cpp`, `qat.cpp` |
| MX path | `mx_ha.cpp` (quarantined family) |
| Importance | `fusion_imatrix.cpp`, `research_outlier.cpp` |
| Integrity | `hash_digest.cpp` |
| Checkpoints | `qckpt_format.cpp` |
| Verification | `staircheck.cpp` |

Public headers mirror this surface in `include/quant/`
(`block_codec.h`, `format_compat.h`, `format_registry.h`,
`format_planner.h`, `codebook.h`, `quant_engines.h`,
`ste_quantizer.h`, `qat.h`, `mx_ha.h`, `staircheck.h`,
`fusion_imatrix.h`, `hash_digest.h`, `qckpt_format.h`,
`wire_dequant.h`).

## Scale fitting

`fit_scale_true_mse`: least-squares seed, 9-point grid,
12-iteration golden-section refinement, FP16 snap sweep of plus
or minus 6. Acceptance is measured against the predecessor format
(meet or beat within margin), never asserted. The historical
`Q_12` versus `Q_G_8` inversion is the recorded regression this
gate exists to prevent.

## Families and honest flags

| Family | Shape | Status stance |
|---|---|---|
| Plain | `Q_<base>` | Live |
| Grouped | `Q_G_<base>` plus K tiers | Live; `.00` bases are plain-layout aliases per the budget proof |
| Microscaling | `Q_MX_...`, `Q_G_MX_...` | Quarantined: kept and marked, excluded from dominance claims; wire and persistence contracts hold |
| Mixed | Exact-budget combinations | Live machinery for fractional wire points |
| K-shift | `_0`, `K_L`, `K_M`, `K_H` suffixes | Ladder expansion wave, decisions D-34 onward |

## Persistence contract

Old `.quant` files survive: ids stay in place, retired holes are
remapped by `legacy_format_id_remap()` with one log line per file,
and every clamp site uses `wire_format_valid()`. `.idx` magic:
`Transformers-FusionIDX` plus the legacy alias read-only.
`.qckpt`: training checkpoints with own magic and SHA-256 tag
(see `../training/README.md`).

## Guard tests by live name

`test_wire_budgets`, `test_wire_edge_cases`, `test_quant_wire`,
`test_format`, `test_format_audit`,
`test_format_registry_complete`, `test_fuzz_codec`,
`test_staircheck`, `test_monotonicity`, `test_tier_order`,
`test_grp_quality_proof`, `test_mixed_precision_proof`,
`test_mx_quarantine`, `test_qckpt`, `test_quant_sha256_tag`,
`test_sha256_corrupt`, `test_ternary_tail`. Engine-depth tables:
`transformers/docs/quant-formats-and-quality/`.

## Detailed annex: format-change checklist

| Step | Action | Evidence |
|---|---|---|
| 1 | Read live `types.h` registry area | `FORMAT_COUNT` line quoted |
| 2 | Check validity table usage | Clamp sites use `wire_format_valid()` |
| 3 | Verify wire bytes by BPW arithmetic | Bytes per block recomputed |
| 4 | Check tier selection keys off ID | No name-string tier logic added |
| 5 | Persistence: old files still decode or fail loudly | Legacy remap path exercised |
| 6 | Run guard tests by name above | Results recorded verbatim |
| 7 | Update master-table provenance if affected | Run identity stated, rows not patched |
| 8 | Update this page and engine category page | Same change, counts quoted from header |

## Count-citation protocol

1. Current count: header line, quoted with file path.
2. Historical counts: named with their decision or table era.
3. Bench rows: named with their run (file and row basis).
4. Target counts (future waves): labeled targets, never states.
5. Any page caught mixing eras in one sentence gets repaired
   in the change that touches it next.

## Cross-reference closure (expanded)

Engine records: `transformers/docs/quant-formats-and-quality/README.md`.
Training checkpoints: `../training/README.md`. Reference:
`../reference/README.md`. Decisions (ladder rulings):
`../decisions-and-rules/README.md`.

## Detailed annex 2: era-labeling rule

| Number kind | Label required |
|---|---|
| Live header count | Header path plus declaration line |
| Bench-run row | Run identity plus table era |
| Target count | Decision ID plus "target" word |
| Historical count | Decision or table era named |
| Mixed-era sentence | Split it; never blend eras in one claim |

## Cross-reference closure (annex 2)

Engine records: `transformers/docs/quant-formats-and-quality/README.md`.
Training: `../training/README.md`. Reference:
`../reference/README.md`. Decisions:
`../decisions-and-rules/README.md`.
