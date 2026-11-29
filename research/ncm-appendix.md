# NCM (arXiv 2610.14162) — Appendix F Ablations: Full Read Notes

> Research item: blueprint OPEN-RESEARCH "NCM Appendix F.1.1/I read" — completed 2026-11-29.
> Source: arXiv 2610.14162 "Next-Concept Modeling: Fast, Parallel Coarse-to-Fine Text Generation"
> (Khare, Mlauzi, Woen, Ding, Buchanan, Arora, Mirhoseini, Ré — Stanford + Together AI).
> Read from arXiv HTML (fetched 2026-11-29); main text §1–3.4 + Appendix F in full.

## Paper core (for DSpine×NCM merger context)

- Two-stage framework: **multiscale residual VQ-VAE** encodes text into K levels of discrete
  codes (coarse→fine, ℓ₁ < ℓ₂ < … < ℓ_K = L); a transformer generates **one level at a time,
  all codes within a level in parallel**, conditioned on the cumulative reconstruction ẑ^(k−1).
- Generation = K ≪ L steps; tokenizer frozen after VQ-VAE training; nested dropout makes
  partial reconstructions informative.
- Results: better generative PPL than strongest DLM baseline on LM1B at **21× faster**;
  XSum ROUGE-L matched at **31× faster**; 4–5× fewer training tokens; Sudoku reasoning wins.
- Scale evaluated: ~100M params.

## F.1.1 Number of Levels

- Ladders K ∈ {4, 8, 16, 32}, linear schedule 1 → 128, 4096 codes per level,
  tokenizer 40k steps + transformer 10k steps, no code corruption, TinyStories.
- **Gen. PPL decreases as K grows, with diminishing returns** (largest K still improving).
- All ladders reconstruct ≥ 99.95% of tokens; longer = slightly better final reconstruction.
- Without corruption, errors accumulate across levels — **adding corruption may narrow gaps**.

## F.1.2 Level Schedule

- Six schedules compared (linear, quadratic, square-root, logarithmic, exponential, cosine),
  K = 12, 1 → 128, lengths rounded. Results in Figure 10 (Gen. PPL over training, final
  checkpoint bars, code lengths, final entropy). Winner not stated in text — figure evidence.

## F.2.1 Attention Pattern

- Compared: causal / block-causal / two-level sliding window / **block-diagonal (NCM)**.
- **Block-diagonal is best**: low PPL + fastest sampling + entropy preserved
  (block-causal 1.40×, sliding-window 1.21× the block-diagonal time, Table 9).
- Attention stays within the current block — the block input already summarizes earlier levels.
- **Fusion relevance:** per-level independent attention + cumulative-reconstruction conditioning
  is the evidence-backed pattern for the DSpine×NCM merger attention design.

## F.2.2 Context Encoder

- Frozen T5-small vs own VQ-VAE encoder (XSum): T5 = +0.10/+0.15/+0.24 ROUGE-1/2/L
  but **+35.3M params (~40% of the 88M model) + external dependency** → VQ-VAE encoder chosen.

## F.2.3 Loss Weighting

- w_k ∝ ℓ_k^(−α): α=0 equal-code (ELBO), α=1 equal-level.
- Gen. PPL stable 18.9–19.0 for α ≤ 1; **rises to 19.4 at α = 1.5**. Coarse-level loss share
  19% → 63% as α: 0 → 1.5.

## F.3 Code Corruption

- Train/generate mismatch: teacher forcing on clean codes vs self-generated codes at inference
  → errors accumulate across levels.
- **Fix: conditioning corruption** — replace a fraction of input codes with same-level codebook
  entries during training (targets stay clean). **Moderate corruption greatly improves quality;
  excessive degrades.** Used: linearly decreasing rate across levels.
- Future work: corruption based on the model's **actual errors** (better matches inference).

## F.4 Sampling (inference-time, no retraining)

- Classifier-Free Guidance (VAR-style per-scale, w = 0.5 peak ROUGE; BLEU peaks w = 1.0).
- MBR decoding: K candidates, keep highest average similarity — monotonic gains,
  +4.48 ROUGE-1 from K=1→256; main tables: K=16 (XSum, 128 NFE), K=12 (WMT14, 132 NFE).

## Fusion action items (from this read)

1. **Hierarchy depth:** pick K from the cost-quality curve (diminishing returns documented) —
   not "max levels".
2. **Attention:** block-diagonal within-level + cumulative-reconstruction conditioning —
   evidence-backed for the merger spec.
3. **Corruption-style training:** Inferno training with conditioning corruption (quantized-code
   resilience) — maps to our mixed-format region errors; error-based corruption = our
   opportunity (model's actual quantization errors as corruption source).
4. **Inference-time boosts:** MBR/CFG compatible with any Fusion generator — zero retraining.
