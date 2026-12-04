# Delegation Reconciliation — 2026-11-29 research dispatch + 2026-12-04 verification passes

> Reconciliation of the 7 delegated research tasks + 2 verification tasks. Final state as of
> 2026-12-04. This file supersedes the 2026-11-29 draft reconciliation (which failed to write
> when the session run stopped — noted honestly here).

## Final state: 9 children, 8 completed + 1 stopped → all research scopes now covered

| Task | Deliverable | Final status |
|------|-------------|--------------|
| T1 LittleBit deep-read | research/littlebit.md | ✅ completed (method, quality tables, Inferno gaps) |
| T2 BitNet.cpp | research/bitnetcpp.md | ✅ completed (code-verified @0b341e5; 1.667 fixed-rate floor vs our 1.50 = differentiator) |
| T3 MoR read | research/mor.md | ✅ completed (expert-choice routing; Q-exit sweep + routed-KV-quant = unpublished gaps) |
| T4 Self-adapt cluster | research/selfadapt.md | ✅ completed (ZOA ΔL∝1/2^(2n) backs Staircase; DMR naming erratum recorded) |
| T5 Codebook landscape | research/codebooks.md | ✅ completed |
| T6 Tensor-network cluster | research/tensornet.md | ✅ completed (KARIPAP abstract-only LOW confidence remains — see gaps) |
| T7 Datatype layouts | research/datatypes.md | ✅ completed (OFP8 primary-verified 2026-12-04 — see V-pass) |
| V1 [T3] codebooks verification | research/codebooks.md (in-place update) | ⚠️ first attempt STOPPED (scratch-only); **re-dispatch completed the work** — 0 [T3] markers remain, QTIP §6b added, harness A/B split documented |
| V2 OFP8 primary verification | research/datatypes.md (in-place update) | ✅ completed (OFP8 rev 1.1 fetched from official OCP GitHub; 2 wrong annotations FIXED: E5M2 NaN hex includes 0x7F/0xFF, E4M3 max-subnormal = 0.013671875; UE8M0 confirmed MX-only) |

## Remaining gaps (plainly stated)

1. **tensornet.md — KARIPAP (arXiv 2510.21844): abstract-only, LOW confidence.** Its numbers
   mirror CompactifAI; the full paper was not readable this pass. Why: source availability.
2. **tensornet.md — block-term decomposition:** cited as related work in Minima only; not
   deep-read. Why: out of the delegated depth.
3. **codebooks.md — 5 former [T3] items RESOLVED, but two harness caveat stands:** Zone A/B
   bars are only valid within their harness (2048-ctx vs native-ctx); cross-harness claims
   remain forbidden (A6/D-42 same-harness rule).
4. **Not research gaps but implementation status:** all notes are RESEARCH-only — the A5
   tensor-network implementation (1-bit TN cores) remains unproven anywhere = Fusion's gap
   to fill (research/tensornet.md §4).

## Erratum

Ledger entries D-42/D-47 reference "DMPR" — the paper at arXiv 2602.02711 uses **DMR**.
Correct at the next DECISIONS append.
