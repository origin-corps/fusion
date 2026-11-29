# DESIGN-KSHIFT — K-Shift Ladder Expansion & Mixture of Extensives
## Master Design Document (decisions D-34…D-50, 2026-11-29)

> Status: DESIGN LOCKED (operator rulings D-34…D-50 in DECISIONS.md) — implementation is a
> separate wave (TODO-TREE §2026-11-29). This document is the spec of record. LADDER.md
> (the implemented contract, 69 formats) is amended only when implementation lands.
> Regeneration rule (TODO-TREE): dashboard after every step; gate must print ALL GREEN.

## 1. Naming scheme (D-36)

Suffix alphabet across ALL families (plain/GRP/MX/ExoSpan): **{_0, K_L, K_M, K_H}**.
Numeric decimal suffixes (`_5/_25/_50/_75`) are banned everywhere. K_ prefix kept; letters
shift up one grid step: K_M→K_L (+0.25), K_H→K_M (+0.50), new K_H (+0.75). Base = `_0` tier
(a.k.a. `Q_B_0`; "formerly L" designation dropped — base is "formerly _0").

Uniform example (base 3): `Q_3` (a.k.a. `Q_3_0`) 3.00 · `Q_3_K_L` 3.25 · `Q_3_K_M` 3.50 ·
`Q_3_K_H` 3.75 (new). Renames keep ids/wire; old names = "formerly known as" aliases
(non-parseable, 98-legacy-spellings rule).

## 2. Format census (design target)

| Family | Formats | Ids |
|--------|---------|-----|
| Plain + GRP (existing, renamed) | 55 | 0–72 (unchanged) |
| MX existing (renamed `_5`→`_K_M`) | 14 | 91–104 (unchanged) |
| ExoSpanFormats (5-bit) | 6 | 105–110 |
| MX full-grid `_0` | 14 | 111–124 |
| MX full-grid `_K_L` | 14 | 125–138 |
| MX full-grid `_K_H` | 14 | 139–152 |
| Q_F8_E4M3 / Q_F8_E5M2 | 2 | 173–174 |
| **Total** | **137** | SLOTS 180 |

Note: `Q_MX_1_K_H` (1.75 mixed target, ternary/INT2 regions, 56 B/256w) is part of the MX
family — target point base-1 K_H. `Q_3_0` (uniform base alias) vs `Q_MX_3_0` (mixed target)
are different things; docs must keep them distinct.

## 3. Packing contract (b = bits/weight, 1–32)

Group minimum `g_min = 8 / gcd(b, 8)`; 8-weight group = **b bytes always** (byte-exact for
every b); GRP 32-weight span = 4b bytes. Odd b (1,3,5,7,9…) → g_min = 8; b≡4 (mod 8) → 2;
b≡2,6 → 4; b≡0 (mod 8) → 1. Ladder bases: 1,2,3,4,5(new),6,8,12,16,24,32. No adapter — one
parameterized packer; Q_3 (b=3) is the odd-bits precedent.

## 4. Gate-Lift lifecycle (D-35)

Per-format: **LOCKED** (valid id, writer-refuse, registry-skip in find_closest_single) →
**GATED** (implementation + benches) → **LIVE** (quarantine clears, dominance eligible).
Gate flag = existing `format_is_quarantined` (91–104). Old-semantics MX payloads orphaned
(accepted); broken 2-iteration-LS allocator + old codec paths deleted (Git-safe). Zero file
risk for renames (name-only).

## 5. Budget rule (G-5 for mixed)

Mixed format target BPW → **exact byte budget per 256w block** = BPW × 32 bytes
(3.0→96B, 3.25→104B, 3.5→112B, 3.75→120B, 4.0→128B, 4.25→136B, 4.5→144B, 4.75→152B,
6.x→192/200/208/216, 8.x→256/264/272/280, 12.x→384/392/400/408, 16.x→512/520/528/536,
24.x→768/776/784/792, 1.75→56B). Writer-enforced; drift impossible (kills the 3.78125 class).
**Budget EXACT, distribution ADAPTIVE.**

## 6. Hybrid Edge-Seeking Adaptive Allocator (D-43)

4-stage parity-gated pipeline: **Stage 1** activation-aware saliency (calibration, AWQ
lineage) + greedy budget-fill → **Stage 2** DP refinement, refine-until-no-gain (measured
quality yardstick, compute-capped) → **Stage 3** learned router / EAIN hooks (Grill stack).
4-level adaptivity: region / tensor / model / input (phase-3). Menus versioned + frozen per
spec; region maps self-describing → allocator evolution is wire-compatible (old files stay
valid). Every stage upgrade passes parity benches. Replaces 2-iteration-LS (D-13 root cause).

## 7. Staircase Contract (D-41)

Every adjacent BPW pair (137-format ladder) shows a measurable quality delta: PPL (WikiText-2)
primary + zero-shot average secondary; paired-bootstrap 95% significance AND ≥0.5% relative
PPL; adjacent pairs only; mixed ≥ uniform at same point. Runtime: content-hash cached
incremental staircheck (dirty nodes + neighbors at gate; full sweep before contract commits).
`staircheck` verifier joins the telemetry gate. Fail = honest block (D-19).

## 8. Dominance bar (D-42)

5 device classes: CPU scalar (bit-exact reference), AVX2, AVX-512, NEON, CUDA
(Metal/Vulkan phase-later). Zone baselines: sub-2-bit → LittleBit/STBLLM/BitNet b1.58;
2–3.75 → GGUF IQ-K/QuIP#/AQLM; 4–5.75 → NVFP4/MXFP4/GPTQ/AWQ; 6–8.75 → FP8 E4M3/INT8;
FP16 anchor everywhere. Same-harness methodology enforced (2048-ctx vs native-ctx are not
comparable). Industrial points off-grid → nearest-point methodology documented. Metrics per
§7; speed/memory secondary.

## 9. Wire-relevant datatype facts (research/datatypes.md)

- MX v1.1.0 (Oct 2026): scale type is **UE8M0** (unsigned, bias 127, 0x00–0xFE = 2^(e−127),
  0xFF = NaN; no zero/Inf). E2M1 = ±{0, .5, 1, 1.5, 2, 3, 4, 6}, no Inf/NaN. k = 32.
- FP8: E4M3 bias 7, max ±448, SAT/NONSAT modes (Q_F8 wire ruling needed); E5M2 bias 15,
  ±57344, IEEE Inf/NaN.
- Fusion labels (D-52/D-54): E2M1→F2M1, E4M3→F4M3, UE8M0→F8M0 (industry E#M# names kept as
  formerly-known-as chips; D-54's M→T variant reverted same day).
- Hardware: GB300 Ultra 15 PF dense FP4, FP8 5 PF; H100 FP8 per-tensor only; CPU FP8 absent
  until Diamond Rapids 2027 → Q_F8 CPU path = INT-emulation (bit-exact).
- Grid match: MXFP4 4.25 / FP6 6.25 / FP8 8.25 — industry mixed-points on our grid.

## 10. Interop policy (D-39)

MXFP4/NVFP4/E5M2/FP8 are reachable via the ADAPTER layer (import/export/transcode) — never
native ids. Native layouts are Fusion-invented; standard datatypes (E2M1/E4M3/UE8M0 —
Fusion labels F2M1/F4M3/F8M0 per D-52/D-54) are the
alphabet, our spans/blocks/scales/allocator are the sentence. Paper framing: "standard scalar
datatypes, original mixing architecture."

## 11. Research-open ledger (D-47 — permanent)

research/: littlebit.md · bitnetcpp.md · codebooks.md · mor.md · selfadapt.md · tensornet.md ·
datatypes.md · ncm-appendix.md. Open tracks: LittleBit/LittleBit-2/NanoQuant, BitNet.cpp,
INT+FP dual, tensor-network MPS/TT (A5), codebooks, GGUF IQ-K, AWQ/GPTQ, MoR/routing,
self-adapt cluster, NCM. Nothing closes.

## 12. Key research findings feeding this design

- LittleBit: PPL 10.47/12.00/15.92 @ 0.55/0.3/0.1 BPW (Llama2-7B); 31× memory; QAT (Inferno
  fit); Inferno gaps: factorized-layer format, SVD init, SmoothSign.
- MoR: expert-choice routing wins; recursion-wise KV caching (N_r+1)/2N_r; Q-exit sweep +
  routed-KV quantisation = unpublished gaps (paper claims).
- ZOA: ΔL ∝ 1/2^(2n) — backs Staircase; forward-only quantized adaptation (2 fwd passes).
- DMR: router picks bf16-vs-W4 per step → maps to K-shift tier routing.
- Codebooks: two WikiText-2 harnesses (not comparable); Zone-A bar VPTQ 2.02b→6.13 (7B);
  GPTQ collapses ≤3 bit; QTIP post-2024 SOTA (to-verify).
- bitnet.cpp: fixed-rate floor 1.667 vs log2(3)≈1.585 — our structured 1.50 wire (slot-sign +
  zero-mask) beats the fixed-rate floor = differentiator; kernels portable (W2A8 MAD, ELUT).
- NCM (Appendix F): block-diagonal attention best; corruption-style training (moderate improves;
  error-based = future work); K-from-cost-curve; MBR/CFG inference boosts.
- Tensor networks: Minima −35–40% params PPL+≤3%; CompactifAI 30% size >90% acc after
  healing; 1-bit TN cores unproven = Fusion's gap to fill.

## 13. Naming layers (D-48)

- Initiative: **QuantumFusion** (honest-branding note: quantum = brand, physics claim nahi).
- Category (model type): **Recursive Cognition Models (RCM)** — phrase-name, no acronym fight.
- Transformer types: Static / Loop / **Grill** (self-cooking).
- MoE-alternative paradigm: **Mixture of Extensives** → paper tag **ARCH-MoE-V2**.
- Wire family label: **MX** (naam, not brand). `Q_X_*` prefix: reserved-unused (D-46).
- No model family/products — category/type names only.

## 14. Hybrid-by-default principle (D-51)

Wherever multiple viable approaches exist, the default is the HYBRID; single-option only
where benches prove single is best. Applied to: delta-trigger (TTT + EAIN + Extensives-router
pipeline), attention precision (per-head mixed), KV strategy (hybrid), self-cooking trigger,
cost accounting, kernels, MoE/MoP/MoR space, and the research methodology itself.

## 15. F-prefix datatype naming (D-52)

Fusion datatype labels: E#M# → **F#M#** (E2M1→F2M1, E4M3→F4M3, UE8M0→F8M0; future
E2M9→F2M9, E3M8→F3M8 style). Every F-name carries a **formerly known as E#M#** chip.
Bit encodings unchanged — label layer only. Used in this doc's region menus going forward.
(D-54's M→T variant was reverted same day — operator: "M hi rehne de".)

## 16. Universal dominance mandate (D-53, amends §8)

Every Fusion format beats EVERY industrial competitor at its BPW point — the zone-baseline
list is the minimum set, not the ceiling. Exact implementation of everything decided, har ek
BPW par.
