# MX Scale-Budget Design — `_0` points + D-59 bases (T-KS3/T-KS4 wave)

**Created:** 2026-12-05 (AutoClaw session). **Status:** DESIGN — implementation pending operator `Go`.
**Inputs:** D-59 (ladder completeness, +15 formats), D-40 (1.75 mixed precedent), D-38/D-37 (grid),
live `.ztmp/ladder.json`. **No code changes yet — this document locks the per-format byte-budget
plan so the codec wave implements against a verified design, not guesses.**

---

## 1. The fixed math (256-weight block, 32-wide MX groups)

- Block = 256 weights. Standard MX groups = 32-wide → **8 groups/block → 8 scale bytes**
  (E8M0 exponent, 1 byte/group).
- Wire budget(bytes) = `bpw × 32`. Scale cost = 8 bytes for standard MX.
- **Key insight:** `+0.25 BPW × 256 ÷ 8 = 8 bytes` — **the `K_L` tier (+0.25) is EXACTLY the
  standard MX scale cost.** The grid's fractional tiers are the scale budget by design:
  - `K_L` (+0.25) → 8B headroom = standard MX scales fit **exactly**
  - `K_M` (+0.50) → 16B headroom → e.g. FP16 group scales (2B × 8 = 16B) fit exactly
  - `K_H` (+0.75) → 24B headroom → FP16 scales + metadata/finer grouping headroom
  - `_0` (integer) → **0 headroom → deficit of exactly 8B** against uniform base-b elements
    → every `_0` point needs a packing fix (§3).

## 2. Problem map (verified against ladder.json + D-59)

| Group | Scale problem? | Why |
|---|---|---|
| Non-MX `Q_*` / `Q_G_*` (all bases) | ✅ already solved | scales live inside their working wire formats; codecs + ctest green |
| MX `K_L`/`K_M`/`K_H` (existing 111–152 + new D-59) | ✅ fits (math above) | tier offset = scale budget |
| MX **`_0` points, bases 3..24** (14 formats incl. GRP twins) | ❌ tight (−8B) | uniform b-bit elements + 8B scales = +0.25 BPW over |
| **`Q_MX_1_0` / `Q_G_MX_1_0` (1.00)** | ❌ **hardest** | 32B budget; binary needs all 32B; **zero** bytes for anything |
| **`Q_MX_2_0` / `Q_G_MX_2_0` (2.00)** | ❌ tight | INT2 uniform 64B + 8B scales = 72B > 64B |
| `Q_MX_1_K_H` (153, mixed, existing) | ✅ solved | D-40 precedent: 56B/256w mixed ternary/INT2 |

## 3. Fix toolbox (all patterns proven in-repo or spec'd)

- **A. Entropy/codebook packing** — elements are not uniform b bits; pack indices/codebook
  entropy-style. *Proven:* existing `Q_2`/`Q_3` formats fit their integer wire with scales
  today. First candidate for `_0` points b ≥ 3.
- **B. D-40 mixed groups** — inside one block, downgrade some groups one bit (importance/
  saliency-based), freeing exactly the scale bytes. *Proven:* `Q_MX_1_K_H` 1.75.
  Arithmetic: downgrading one 32-w group by 1 bit saves 4B → **2 downgraded groups = 8B** =
  the deficit. Works for every `_0` point with b ≥ 2.
- **C. Wider scale groups** (64/128-wide) — fewer scale bytes; **quality tradeoff must be
  measured** before adoption (no guessing).
- **D. Shared/global exponent** — one exponent for the whole block; last resort, measured.

## 4. Per-format plan (new D-59 points + tight existing `_0`)

| Format | Wire | Plan (initial) | Fallback |
|---|---|---|---|
| `Q_MX_1_K_L` / `Q_G_MX_1_K_L` 1.25 | 40B | 32B binary elements + 8B E8M0 scales — **exact fit** | — |
| `Q_MX_1_K_M` / `Q_G_MX_1_K_M` 1.50 | 48B | 32B binary + 16B FP16 scales — **exact fit** | entropy |
| `Q_MX_2_K_L` / `Q_G_MX_2_K_L` 2.25 | 72B | 64B INT2 + 8B scales — **exact fit** | — |
| `Q_MX_2_K_M` / `Q_G_MX_2_K_M` 2.50 | 80B | 64B INT2 + 16B FP16 scales — **exact fit** | entropy |
| `Q_MX_2_K_H` / `Q_G_MX_2_K_H` 2.75 | 88B | INT2 + FP16 scales + 8B spare | — |
| `Q_MX_2_0` / `Q_G_MX_2_0` 2.00 | 64B | **Fix B:** 2 of 8 groups binary → 56B elements + 8B scales | wider groups (C) |
| `Q_MX_1_0` / `Q_G_MX_1_0` 1.00 | 32B | **Option A1:** binary elements + exponents constrained to 0 → wire omits scale bytes (32B exact). Honest value: quality == `Q_1`; the format exists for **allocator uniformity** (MX-HA mixes include it without special-casing). **Operator ruling needed at implementation review** — alternative is dropping the point (target 152) | return to operator |
| `Q_MX_{3..24}_0` + GRP twins (14 existing) | b×32B | **Fix A first** (entropy, like Q_2/Q_3); else **Fix B** (2 groups −1 bit) | C/D, measured |
| `Q_G_MX_1_K_H` (new twin of 153) 1.75 | 56B | same mixed layout as 153 (GRP flavor) | — |

Rules: every implemented format ships with a **D-40-style exact byte budget** (bytes per 256w,
element layout, scale layout) documented next to the codec; **no off-grid wire**; **no silent
drop** — a point that cannot be made honest comes back to the operator with options.

## 5. Verification protocol (per format, no fake)

1. Exact byte budget asserted in-code (writer refuses otherwise — D-33 fail-loud).
2. `test_fuzz_codec` roundtrips + per-format NMSE caps (`kCaps`, 138 → 153 rows).
3. Quality hierarchy pin holds: `MSE(K_H) ≤ MSE(K_M) ≤ MSE(K_L) ≤ MSE(L)` per family.
4. `test_wire_budgets` extended to every new id.
5. `staircheck` real-PPL sweep (now unblocked — see §7) once formats land.
6. Telemetry `gen_dashboard.py` after every change.

## 6. Sequence (T-KS3/T-KS4 wave integration)

1. `types.h` tables + `ladder.json` regen for the +15 D-59 formats (ids appended after 175).
2. Mixed-group packing helper (Fix B) shared by `_0` points + base-1/2 formats.
3. Codec implementations in the §4 order (exact-fit points first, then mixed, then `_0` b≥3).
4. `kCaps`/budget tests + hierarchy pins + docs (`LADDER.md`, D-59 reconciliation report).

## 7. Compute availability update (2026-12-05)

Operator set up **Kaggle + Google Colab with TPU and GPU access**. Effect on this plan and the
wider board — honestly stated:

- **Unblocked now:** staircheck real-PPL sweep (T-KS5 → Gate path), V1/D-42 full dominance
  measurements, CUDA backend on-device verification (Colab T4 vs our `sm_75` PTX), my-engine vs
  llama.cpp head-to-head runs, MTP speed measurement with real speculative decoding.
- **NOT auto-solved:** the codecs/registry/ladder code itself (§6) still has to be written and
  reviewed; session limits (Colab/Kaggle quotas + timeouts) and flaky internet apply; the engine
  must be built on Linux for those runs (CI Build already proves it compiles there).
- Conclusion: the **critical blockers are cleared** — completion is now a function of
  implementation + measurement work, sequenced P0→P4 in
  `STATUS-AND-PRIORITIES-2026-12-05.md`, not of missing hardware.
