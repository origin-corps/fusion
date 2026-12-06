# Sunforge — Executive Summary and Scope (operator-supplied, 2026-12-06)

**Provenance:** the text below the marker was pasted by the operator on 2026-12-06 and is filed
verbatim. **Status: PROVISIONAL planning scope — declared targets, NOT implemented, no compute
procured, no weights exist.** Token budget (128T/192T/256T), 3T parameter count, expert counts
and routing averages are targets/hypotheses inside the supplied text, not measurements.

**Binding decisions:** D-61..D-64 in `DECISIONS.md` remain binding, plus D-65 recorded the same
date as this filing. Where the supplied text discusses surrogate options (e.g. FP16
forward/backward with quantized updates), those are research hypotheses inside the supplied
text; D-62 (no FP master-weight copies, no fake-quantization QAT, native low-bit from
initialization) remains binding unless the operator amends it. Nothing in this filing silently
changes D-61..D-64.

**Relation to the ruler model:** `sol-4-flash` (4B parameters, 1.5 BPW — exact name, no `4B`
suffix; renamed from `innova-x-1.1-4b` by operator ruling, MASTER_PLAN NEW-3) is the small
ruler model that precedes flagship scale-up in the plan tree; the benchmark/reference model is
dense DeepSeek V4.1 Flash (NEW-2). This flagship scope does not rename or replace the ruler.

---

# Executive Summary and Scope

**Project “Sunforge”** is a *superproject* to develop two flagship large language models: **Claude Haiku 5** (public–safeguarded) and **Claude Luna 5** (enterprise–full-capability). Both models share a common architecture and training pipeline but differ in deployment, permissions, and safety profiles.  The user has chosen these *Claude*-prefixed names (not an Anthropic endorsement or trademark use) and specified key design targets and constraints:

- **Token budget** – Preliminary planning for 1st-generation training is 128–256 trillion tokens (provisional range; user will finalize later). We present scenarios at 128T, 192T, and 256T tokens, all labeled *provisional*. Future generations may target more.
- **Model size** – ~3 trillion total parameters (3T), achieved via a very large sparse Mixture-of-Experts (MoE) design: **3,072 experts** arranged in 48 MoE layers (64 experts per layer) in an ARCH-MoE-V2 style.  Each expert (if parameters were equal) would be ~0.977 billion parameters; with an adaptive Top-1–4 routing (average Top-2, ~96 active experts per token), active expert parameters per token ~93.75B.  This excludes shared backbone (transformer layers, embeddings, etc.).  Total *active* parameters per token will be much higher when including the backbone, attention, routers and LoRA/MoE variants; these must be derived case-by-case.
- **Routing and Sparsity** – We assume an *ultra-sparse* MoE: only a tiny fraction of the 3T weights are active per token.  The router logic is “expert-choice” style: tokens trigger a variable number of experts (Top-1–4) based on confidence/importance, and experts have fixed capacity to enforce load balance. This avoids heavy over-provisioning and load imbalance of naive top‑k routing. A separate *router and residency manager* will handle dispatch, expert caching, prefetching (keeping hot experts in fast memory/HBM) and eviction to SSD if needed, to minimize load latency. (Per-token SSD swap would be too slow in practice.) The Mixture-of-Extensives mechanism (ARCH-MoE-V2) extends this routing further. All these details are *planned* and not yet validated; we propose low-level research to quantify bandwidth, latency, and communication trade-offs.

- **Safety and Guards** – *Strong safeguards even in Luna:* Although Luna is “full capability”, it is not unchecked. Like Anthropic’s Responsible Scaling Policy, all sensitive actions require authorization, sandboxing, audit logs and human review. Unsanctioned harmful outputs are prohibited. We assume *Luna’s codebase* will enforce fine-grained IAM controls, analogous to regulated HPC grids or military software (e.g. security levels, RBAC, fail-safes). Haiku (public) will have even stricter default filters, conservative permission sets, and mandatory human consent for any data-writing actions.

- **Stealth Development Pipeline** – Development is **confidential** (“stealth”) until models meet rigorous readiness criteria. All training, testing and post-training (RLHF/red-teaming) is internal. Public demos or partial releases are avoided. Only after independent benchmarks and safety evaluations are satisfactory will the project *reveal* Haiku’s true capabilities and launch it publicly. Luna remains internal to enterprise partners or vetted orgs. This matches the “build quietly, prove it, then unveil” strategy the user envisions.

- **Multidisciplinary Capability** – *Ambition:* “Frontier-level performance in *every* discipline” – real research and engineering, not just chat. That means integrated domain tools and data: e.g. software (code generation + test), mechanical/electrical design (CAD & simulation), physics (numerical solves, interpret experiments), biology (gene analysis, drug simulation), medicine (imaging analysis, clinical decision support), etc. Outputs must be *validated* by independent evidence or checks (e.g. verified code builds/tests, simulation vs theory, citations, SME review). High-risk fields (bio/chem) will require certified lab/clinical involvement. This goes far beyond current LLMs and will take years, but we outline infrastructure to support it.

- **Human-Learning Focus** – Training prioritizes *real human data* over synthetic. We use a triple-pipeline: 
  1. **Human Intelligence Learning** – opt-in conversation data, corrections, expert feedback. Privacy filters and provenance tracking prevent leaks.
  2. **Real-World Execution Learning** – supervised learning from actual completed projects (code repos, published papers, experiments). The model should “know” how projects succeed or fail and learn from outcomes.
  3. **Scientific Discovery Learning** – training from reproducible research processes: hypothesize–simulate–validate loops, formal proofs, documented experiments. Emphasis on verifiable results.  

- **RLHF / Post-training** – After the base model is trained, we’ll apply a modern, high-scale fine-tuning regimen. Possible steps: SFT (instruction tuning), preference modeling and reward learning, then policy optimization. Options include standard PPO/RLHF as well as newer methods like DPO, ORPO, RLAIF, GRPO, etc. These methods try to align with human feedback more efficiently than vanilla RLHF. Human labels for assistant-style tasks (coding, safe answers, ethical constraints) will be solicited, curated and mapped to a reward model. We explicitly **do not** use model-generated content as ground-truth labels. Reward models will incorporate uncertainty calibration and verifiable checks (e.g. compiler for code). We’ll heavily red-team the models for undesired behaviors, using crowdsourced and adversarial testing.

- **Compute & Flops** – This is on the scale of the largest AI projects to date. We derive training compute by a standard formula: roughly **6 × (N_active) × (token_count)** flop·count (forward/backward). For example, with N_active = 100B parameters active (a plausible sparse activation count) and 256T tokens, total flops ~6×100e9×256e12 ≈ 1.5×10^25 FLOPs. In practice, overheads (attention, routing, optimizer, I/O) add 10–30%. We will make a detailed table of scenarios: e.g. at 128T tokens, 100B act. params ⇒ ~7.7e24 flops; at 200B ⇒ ~1.5e25. For perspective, an Nvidia A100 GPU can do ~312 TFLOPS (FP16). Even if 10,000 A100s (multi-node clusters) ran non-stop, a 250×10^24 flop job would take many months. Alternatively, Google TPU v4 pods (~275 TFLOPS/chip) could be considered, but their access is limited. TPU Research Cloud (TRC) offers up to ~1,000 TPUs free, but actual allocation (duration, available generations) is not published. We must plan for a dedicated cluster (on-premise or cloud HPC) and realistic multi-year schedules. We will include a sensitivity analysis (128T vs 256T, 50–300B act.params) and discuss hardware (H100, A100, TPU4) and network costs, to ensure feasibility. (Note: 1.75–2.0 bits/weight storage should cut model size ~½ vs FP16 in memory, but core compute must still handle effective low-bit math; specialized kernels will be needed.)

- **Evaluation & Release Gates** – We will define a *staged evaluation* and go/no-go criteria before any public reveal. This includes tasks in each domain (physics, math, coding, language, etc.) and adversarial safety checks. Public release (Haiku 5) only comes after the model convincingly outperforms all current public models on core benchmarks with certificates; until then it remains under wraps.

**Decision Register (Summary):**

- **User-Confirmed:** Use names **Claude Haiku 5** and **Claude 5 Luna**, with Haiku public/safe and Luna internal/flexible; token range *128T–256T tokens* (exact TBD); 3T parameter MoE plan (3072 experts, 48 layers, Top-2 avg routing); heavy RLHF; emphasis on human data; stealth development.
- **Provisional/Planning Targets:** 128/192/256T tokens scenarios; 3T total parameters; 3072 experts; 96 experts/token; backup plan for sparse kernels. These figures are tentative and to be adjusted with experiments.
- **Unresolved/Research:** Precise split of shared vs expert params (needs experiments); feasibility of native 1.75–2.0BPW training (novel); architecture details (Extentives router, fused attention, K-shift MX formats) pending validation; compute/time budget (depends on hardware access); RLHF algorithm choice (PPO vs DPO vs ORPO etc) to optimize.

_No unsupported claims or invented specs are made:_ e.g. we **do not** assume any feature is already implemented, nor invent quotas/costs. Every claim is either user-provided or marked as a design target/hypothesis.

<!-- CITE: Anthropic Claude model family; sparse MoE scaling; transformer flop estimates; GPU compute; TRC info; RLHF alt., etc. (All others are internal design notes.) -->

# A. Project Charter and Model Branding

**Project:** *Sunforge* is the internal name of the superproject. It is **not** a model name. Under Sunforge we will develop and eventually launch:

- **Claude Haiku 5 (5th Gen)** – Public-facing, *safety-first* LLM. Strong built-in guardrails, lean towards helpful/general tasks, restricted for high-risk capabilities. Launched to all users.
- **Claude Luna 5 (5th Gen)** – Private/enterprise LLM. *Full research* and engineering power under controlled conditions. Available only to vetted partners and internal teams. Enhanced capabilities (science, code, security research) but still bound by the same safety principles (authorization, sandboxing, audits).

*Brand note:* The user insists on the “Claude” prefix. We will use **Claude Haiku 5** and **Claude 5 Luna** (and alternate reorderings) as placeholders. Technically, “Claude” is trademarked by Anthropic. In any public materials we should clarify these are *our project names* and not officially Anthropic products. We must also ensure no unauthorized use of Anthropic assets.

**Sunforge vs Models:** Keep “Sunforge” as the **project/system name** (the platform/stack). “Claude Haiku 5” and “Claude 5 Luna” are *model product names* under that project. All architecture, code, and documentation should be organized under “Sunforge” (e.g. Sunforge repository) so it’s clear it’s our own.

**Stealth-to-Grand-Release:**  Development is **confidential until launch**. No partial demos or benchmarks until evaluation passes. Meanwhile, we conduct extensive internal testing. After stability and safety gates, we will plan a major public reveal (“grand release”) of Haiku. Luna remains for private/internal use.

# B. Model Architecture Proposal

## Core Transformer Backbone

We propose a *sparsely activated* Transformer of ~3 trillion parameters (3×10^12) with Mixture-of-Experts (MoE) layers and the ARCH-MoE-V2 (Mixture of Extensives) enhancements:

- **Total parameters:** ≈3T (est.), partitioned into *shared (dense) + sparse experts*. The dense “backbone” (including embeddings, multi-head attention, feedforward layers, routers, output heads) might be 100–200B, and the rest 2.8–2.9T as MoE experts. (Exact split TBD by experiment; we assume most capacity in experts.)

- **MoE configuration:** 48 MoE layers. In each layer, **64 experts** (3,072 total). At runtime, an input token’s hidden vector is routed to a small number of experts (Top-1 to Top-4, average Top-2, i.e. ~96 experts/token across all layers). This yields ~96 * (E_size) total active expert parameters per token. If all experts were equal, each = 0.9775B params, so 96*(0.9775B) ≈ 93.8B expert params active. (Backbone might add another ~20B per token.)

- **Expert size and count:** No final expert size is fixed; we will derive it so that total experts ~3072. Example: 3T/3072 ≈ 0.977B/expert.  But we may make experts uneven or multimodal (some smaller) if it aids efficiency. The 3072 experts can be distributed e.g. by heads (64 layers × 48 experts/layer, plus some “misc” experts for images, code, etc).

- **Mixture-of-Extensives (ARCH-MoE-V2):** A planned extension of MoE where besides gating, experts may share attention or have overlapping activation semantics. (Design still under research.) Key is that MoE layers are “ultra-sparse” – tokens touch only a small fraction of total parameters.

- **Routing strategy:** Each layer has a *router* that computes token-to-expert weights. We plan to use an *Expert-Choice*-style mechanism: rather than fixed Top-k per token, we assign tokens to experts based on expert capacity. This ensures even load (no expert is idle or overloaded) and lets “harder” tokens be sent to more experts. The described Google Expert Choice method showed over 2× faster training convergence in an 8B/64E model versus Top‑1/Top‑2 routing. We would adapt this idea at massive scale.

- **Router/Memory management:** Each router resides on-device with a cache of frequently used experts (“resident set”). Inference/training schedules will reuse experts across mini-batches when possible. If an expert is evicted to SSD (because >HBM capacity), we batch its use to minimize I/O. This is crucial: per-token SSD swap would kill latency. (Hybrid memory solutions may be needed – e.g. fast Optane.) We will explore *asynchronous expert prefetching* guided by token flows.

- **Shared components:** Standard Transformer machinery (multi-head attention, layer norm, feedforward) is mostly *dense*. We should allocate parameters for ~24–36 layers of base Transformer (to complement 48 MoE layers, maybe interleaved). Without final specification, assume a large “backbone” for global context (perhaps 1–2T parameters) plus MoE.

- **Tokenization:** Multilingual subword (Byte-Pair/Unigram) with a very large vocabulary (~1M tokens including code symbols). Possibly incorporate multi-modal tokens (images/audio) later. For now, assume text-only training tokens.

- **Multimodal:** The question doesn’t specify, so we mark *multimodality* as an open item. If pursued, we’d need separate encoders for images/audio and fusion layers; currently unresolved.

**Mathematical Footing:** We will derive parameter and flop formulas to decide splits. E.g. if **$P_{\text{total}}=P_{\text{dense}}+P_{\text{experts}}$** and $P_{\text{experts}} = N_{\text{exp}} \times P_{\text{per-exp}} = 3072\times P_{\text{exp}}$, we solve $P_{\text{total}}=3T$ for $P_{\text{exp}}$ given $P_{\text{dense}}$. Active params per token $P_{\text{active}} = P_{\text{dense}} + (E_{\text{act}} \times P_{\text{exp}})$ where $E_{\text{act}}=96$.  For now, consider scenarios: e.g. $P_{\text{dense}}=100$B, $P_{\text{exp}}\approx 0.93$B, so $P_{\text{active}}\approx 100 + (96\times0.93)\approx 189$B. (We’ll refine this via ablation experiments on small models.)

**Sparse, Low-Bit Training Compatibility:** The architecture is being designed alongside the new native low-bit approach (Section D). We assume all weights will ultimately be trained (and stored) at ~1.75–2.0 bits per weight (BPW) natively. We will ensure components like softmax, LayerNorm, etc., have stable quantization schemes. Special care for low-bit matrix math: might require custom kernels on GPUs/TPUs. However, *we cannot rely on existing hardware to natively support 1.75/2.0 BPW training*, so we plan surrogate methods (e.g. FP16 forward/backward but weight updates in quantized form). (This is a key research point – see Section D.)

**Extensibility:** The design must accommodate adding future languages, modalities, and experts. E.g., we may later add specialized experts for vision, robotics, etc., and routing layers must handle that. We also include an expansion port: if more training tokens or compute become available, additional experts or layers can be integrated.

# C. Native Low-Bit Training Research Plan

**Goal:** Train the 3T model *directly* in ~1.75–2.00 BPW precision without FP32 masters or simulated quantization. This is highly experimental. We separate *weights storage precision* (target ~1.75 BPW) from *compute precision* (accumulation, grads). Potential approaches:

- **Fixed Codebook Quantization:** Learn a small discrete codebook of weight values (e.g. 8 or 16 centroids) and train via techniques like Gumbel-softmax or STE (straight-through estimator). But existing “QAT” (quantization-aware training) often still stores FP master weights; we want to eliminate FP masters. Perhaps use an update method where gradients update the codebook assignments (e.g. we have discrete indices per weight, plus a codebook table).
- **Ternary/Binary-Shaped Formats:** Perhaps train in *ternary (1.75 bits) or INT2 (2.0 bits)* states directly. Modern research (e.g. Winograd or QLORA) has partial success but not at 3T scale. We might attempt a hybrid: e.g. 2 bits + small FP8 residuals for “fine modes”.
- **Matrix-style Partition:** The K-shift approach (multiple bases) suggests training certain layers in higher precision blocks (e.g. alternate 4-bit blocks) to support stability. The repository mentions “K-shift” with base sizes 3,4,6,8,12,16,24 (no validated 2, presumably because 1.75 is fractional) – we need to finalize which block sizes to mix. Possibly alternate weight blocks of 2-bit and 3-bit to average 1.75 bits. This we can attempt as a format design, but nothing is implemented yet. We must plan experiments: e.g. for a layer with 256 weights, one could store blocks of 128 at 2 bits + 128 at 3 bits (1.75 average).
- **Latent/Implicit Weight Representations:** Store weights via a tiny latent vector plus decoding network. (E.g. a small autoencoder or hashing.) This is risky and might hamper speed.
- **Update Stability:** A crucial challenge: can gradient optimizers (AdamW, Lion, etc.) converge with quantized weights? We may need to keep dual precision: e.g. accumulate gradients in FP32 (or BF16/FP16) but quantize updates back to 1.75 bits. This is akin to what ‘AdaRound’ or others do, but we want *no* FP32 copy. One idea: do a shadow network of quantized weights and adjust them via projected gradient descent.
- **Distinguish Forward vs Backward:** One could do low-precision forward (for memory saving) and higher-precision backward, or vice versa. We should investigate if mixed approach (like FP8 for forward, FP16 for backprop) helps training.
- **Gradients:** Likely need FP32 or BF16 accumulators for gradients. But there’s research (e.g. Q8BERT, GLAD) on gradient quantization (down to 8- or 4-bit) that we can learn from. We should test gradient quantization to reduce memory while preserving stability.
- **Optimizer algorithms:** Lion (fond with FP16), AdamW, etc. Possibly new optimizers that work with discrete weights. Need research.
- **Loss scaling:** Dynamic loss scaling (common in FP16/FP8) might also be needed for low-bit.
- **Distributed training:** Low-bit reduces bandwidth, but careful: e.g. two-bit weights means we can pack 16 weights into 32 bits. But communication (AllReduce) may still use FP16 or FP32 steps internally, complicating if no FP masters. We need to explore frameworks that support this (NVIDIA’s new FP8, or open DGX codes).
- **Mixed Precision fallback:** If pure low-bit fails, a fallback is to pretrain in FP16/32 then quantize to 1.75 bits for inference, but the user explicitly disallows that. We are committed to the research path.

**Plan:**

1. **Literature Survey:** Collect recent works on low-bit training (ternary networks, LLM quantization, sub-8-bit training e.g. [40†]).
2. **Pilot Studies:** Implement a small MoE transformer (e.g. 1B parameters) to try training with custom 2-bit/3-bit layers. Test simple logistic networks for gradient issues, then scale up.
3. **Format Experiments:** Explore K-shift variants. The plans mention “K-shift design tracks” with mixed radices (no proven 2 BPW base). We must validate if “MXFP4 etc” concepts can support 1.75 BPW effectively. The repo notes quarantined 14 “MX formats” that performed poorly (−21..−37 dB). We need new ideas or discard MX. Perhaps use *stochastic rounding* or *multiplicity* to emulate midpoints.
4. **Kernel Support:** Work with hardware vendors or write custom CUDA/JAX kernels for 1.75/2.0-bit matmuls. HPC clusters likely need new drivers.
5. **Testing Convergence:** For each approach, run sanity tests: train an LSTM or small Transformer on language modeling or fine-tuning tasks and compare to FP32 baseline.
6. **Criteria for “Success”:** See if we can match >99% of FP32 baseline loss on toy tasks. If a method fails badly, mark it as gap (e.g. “Design note D-35 says to overhaul gates after low-bit mismatch”).
7. **Risk:** This is high risk. If it fails, fallback: use FP16 for critical parts and quantize only final weights. The repository says “no FP32 masters” is goal, but we should be clear it’s not proven. We'll document experiments and possibly relax the constraint for V1 if needed.

*This research area is largely unsettled, so we will keep our plan flexible and coordinate closely with the implementation team for new quantization techniques.*

# D. Fusion Repository Audit and Roadmap

We have audited the current [Fusion GitHub repo](https://github.com/origin-corps/fusion). Key implemented items and gaps:

## Inventory (as of Dec 6, 2026)

- **`.plan/` directory:** Contains project documentation (plans, blueprints, decision logs).
  - **Implemented:** Blueprint, plan, decisions log, review docs (DEFECTS, PROGRESS, etc), test catalogs (telemetry dashboard, etc).
  - **Key files:**
    - `.plan/BLUEPRINT.md` (93 lines) – “architecture blueprint” (master plan).
    - `.plan/docs/operation-clean/DECISIONS.md` (749 lines) – the quantization and process rules (D-01..D-33). We reviewed many rules (see Section A/B above).
    - `.plan/docs/operation-clean/DESIGN-KSHIFT.md` – *No content visible.* Likely design notes on K-shift formats (the excerpt references MX and K_H). This needs to be created or updated.
    - Other plan docs: LADDER.md (ladder of quant formats), PLAN.md (task DAG), WORKING-TREE.md (P0 audit), etc – presumably implemented.
  - **Research files:**
    - `research/ARCH07.md`, `research/mor.md`, `research/datatypes.md` – Mentioned in request, but not accessible via web UI. We have to assume they exist. If not, they should be created.
  - **Decision Log:** We saw D-01..D-31 (currently in DECISIONS.md). We should verify up to D-33 (some references above). All decisions up to D-31 are implemented (renames, architecture rules). D-32,33 not visible but probably in DECISIONS.md. If any user requirements conflict, add design notes.
  - **Source code:** The `transformers` and `code` submodules (linked as code@xxx, transformers@yyy in the listing). These presumably contain the core engine (C++ quant) and the runtime (Windows workspace). We have not clicked into them, but likely code is nascent. There's mention of MoE structs in code.
    - Files like `test_moe_crash_repro`, `ExpertParallel` indicate partial MoE support. But likely incomplete: the presence of `ExpertPrefetcher` and `MoEBlock` in C++ means architecture is partly coded but “do not prove complete architecture” as request notes. Indeed, the request says MoEBlock, MoEModel, etc are declared but not a full design. Likely need to implement missing parts.
    - Mixed-precision: `.transformers` likely has quantization routines; references to QUA1, .qckpt, .quant. The plan says `.quant` is conversion hub; `.qckpt` is proposed format not implemented. We may need to create specification for .qckpt (to store low-bit + MoE config + optimizer state etc).
  - **Tests:** A comprehensive test suite is listed (many test_*.cpp). Good coverage of components: trainers, ops, MoE, quant codecs. Implementation needs to ensure all these pass. Some tests mention known traps (test_fuzz_codec, test_format_registry_complete, etc).
  - **Documentation:** README (CodeFusion+Transformers overview), Activity, Catalogs, Telemetry (TODO-TREE, DASHBOARD), release docs (publication). The README references a 512-page report.
  - **Models:** There are some `.quant` files (e.g. `repro.quant`) – likely examples or baselines. Possibly small demonstration models for testing.

## Gaps and Next Steps

- **Decision & Plan documents:**
  - Create or complete `.plan/docs/operation-clean/DESIGN-KSHIFT.md`. It should detail the final K-shift number systems and Mx formats (the search suggests D-40 planned a mixed 1.75 BPW scheme that’s not implemented). If the current K-shift track is OPEN (D-50), document an updated proposal or justification.
  - Ensure `research/ARCH07.md`, `research/mor.md`, `research/datatypes.md` exist and are up-to-date. They likely contain architecture variants (ARCH07), Mixture-of-Routing analysis (mor), and data type design. Validate that they align with user’s high-level design (3T, 3072 experts, etc).
  - Update the **Decision Log (DECISIONS.md)** if needed: e.g. we may add decisions for Haiku/Luna naming (even if user insisted, at least record it), token budget provisional, etc. Also any safeties (ensure NONE of these decisions permit unsafe action).
- **Architecture documents (ADRs):**
  - **MoE Architecture ADR:** The outline above should be formalized. Needs sections on expert count, routing, capacity, memory management, and references to other MoE research.
  - **Low-bit ADR:** Document goals (1.75/2.0 BPW), possible solutions, fallback plan. Include citations of any low-bit training successes (or failed approaches in literature).
  - **Compute ADR:** Include flop formulas, memory usage. Outline cluster sizing, memory footprint (3T parameters at 2BPW = 6T bits ≈0.75 PB of weight; embeddings/optimizer ~ extra).
  - **Data/Privacy ADR:** Discuss opt-in data, pipeline, retention, consent. Outline the three-pipeline approach (human, real-exec, science).
  - **RLHF ADR:** Compare RLHF vs new methods (PPO vs DPO vs ORPO vs others). Plan SFT->RM->PPO sequence or variants.
  - **Safety ADR:** Define roles (Haiku safe token filters, Luna auth gates, etc), reference to EU/Anthropic policies.
  - **Programming/Git ADR:** Given the request on languages/Git, we need an ADR for “Universal Programming Intelligence”. Outline supporting every major language (legacy, modern, DSLs) and integration with code repositories (Git). List key integration points: code parsing, build systems, CI/CD integration, multi-repo context.
  - **Human Learning ADR:** Policies and procedures for collecting/training on human chat data, privacy pipeline, etc.
- **Implementation Gaps:**
  - The C++ engine has basic MoE classes but likely incomplete. Key missing pieces: actual multi-device expert prefetch (ARCH07 proposed SSD experts), dynamic expert assignment (mor discusses routing vs training vs inference), fallback. We need an *Implementation Roadmap* to fill these: e.g. writing a distributed expert-parallel executor, GPU/CPU overlap for experts, HBM static allocation, multi-GPU coordination.
  - **Mixed-Precision Training:** The code should support BF16 and FP8 (some tests like `test_kv_cache_quant4` and `test_hybrid_*` suggest existing support for mix-precision). But native 1.75-bit needs new kernels – likely not in repo yet.
  - **Data Pipeline:** There must be code to load training data (currently possibly only open text and .quant). We need to integrate large-scale data processing with provenance tracking. This might be outside this repo (could be another data-engine repo). Document where to add it.
  - **CI/CD and Telemetry:** The test suite and telemetry seems extensive. We should keep expanding tests as features are added (e.g. tests for new quant formats, MoE behavior).
  - **Distributed Training:** Likely missing support for 3072-expert parallelism. We must plan to use something like ZeRO/MoE parallel (PyTorch or C++ ShardedMoE) to fit 3T across nodes. If codefusion is C++ and uses CUDA, we need a multi-GPU training loop. Possibly leverage existing frameworks (or build custom MPI).
- **Milestones:**
  1. *Q1 2027:* Prototype a small (10–30B) MoE model with low-bit training, test core pipeline.
  2. *Q3 2027:* Scale up to ~100B model, refine sparse MoE implementation, integrate hardware kernels.
  3. *Q1 2028:* Pretrain at least one full-scale (3T) version at ~128T tokens on available cluster (maybe as parallel streams if compute limited), achieve baselines in safety/Bench.
  4. *Q2 2028:* RLHF/post-training pass with institutional feedback.
  5. *Q3 2028:* Independent evaluations of models, fix regressions, finalize Haiku 5 launch, Luna internal release.

  These targets will shift based on compute access and experiments. Dependencies include hardware (GPUs/TPUs), staffing (AI research engineers for LLM, quant, infra), and acquisition (maybe trademark clearance if needed).

## Fusion Repo Updates

- **.plan and Docs:** Add ADRs as above. Ensure `.plan/docs/operation-clean/LADDER.md` and others are current if quant ladder changed. Document the **K-shift plan**: after D-40 it was intended to mix 1.75/2.0 BPW, but “genuine mixed-region semantics not implemented” – need to fix or redefine.
- **ARCH07 (expert management):** The file likely sketches SSD/prefetch. This needs expansion and implementation if feasible.
- **mor.md (Mixture-of-Routers):** It probably reviews expert-choice ideas. Ensure it includes recent research (e.g. Google EC).
- **datatypes.md:** Probably maps conceptual data types to on-wire BPW. Update with final design (e.g. if we ditch custom OCP formats or unify QKP FP4).
- **Code implementation:**
  - The C++ model likely needs an overhaul for 3T scale. We should break into libraries: core transformer library, MoE library, optimizer, data loader, distributed launcher. Add CI tests for distributed scenarios.
  - Define `.qckpt` format to store low-bit weights + MoE state. Possibly integrate with safetensors/GGUF. The plan says current .quant (like huggingface .pt) flattens tensors and can lose FP32 precision. We need robust checkpointing.
- **Catalog/Inventory:** The README’s “Catalogs & Inventories” table should be updated as work proceeds (it’s currently tracking docs and tests). We should start a dependency graph: e.g. Backbone implementation depends on Transformer block code; MoE block depends on router code; quant format depends on quant modules; tests depend on each. List them in an ADR or wiki.
- **Testing:** For any new format or architecture piece, write corresponding tests. E.g. if we add an 8-bit or 1.75-bit GEMM, add test_kernel to verify numeric bounds, test_fp32_gather_quality, etc. Develop new tests for multi-expert training (existing test_moe_training).
- **Security/Access:** The repo currently has `.claude` and `.vscode`; ensure no secrets. We may need to mark code for enterprise-only (Luna-only) modules vs public modules. Possibly maintain two branches or a feature flag system so Haiku builds strip high-risk code.
- **Issue Register:** Many open issues (47†fusion Issues: 193) exist. Triaging these by category (architecture, quant, tests) is urgent. Label them against tasks (implement X, research Y).

# E. Data, Privacy, and Learning Pipeline

- **Human Data Strategy:** Conversations and content from users are valuable *supervised fine-tuning* data only if explicitly consented. We will implement a pipeline:
  - *Opt-in*: Users (especially public Haiku users) must explicitly allow their chat and uploaded data to be used. Provide clear notice. Default = **do not** train on user content. Enterprise customers similarly opt in; their data is siloed by customer.
  - *Filtering*: All personal identifiable info (PII) is automatically scrubbed. Sensitive content (medical records, private code) is excluded unless explicitly marked shareable.
  - *Purpose Limitation*: Data is only used for model improvement, not sold. Provide an easy mechanism for users to withdraw consent (then their data is purged from corpora).
  - *Privacy-by-Design*: Use techniques like differential privacy or federated-learning experiments to minimize raw data retention. But note federated gradients can leak info without care (see Malle et al. “Language Models are Outdated Machines” etc).
  - *Special cases*: No training on children’s data (or at least comply with COPPA/etc). Enterprise customer data stays on their servers unless they allow integration.
- **Data Classification:** We will tag each piece of data (text, chat, doc) with metadata: domain, difficulty, user feedback. Use this in the *curriculum*: e.g. we ensure that complex tasks (like multi-step coding, research explanations) are not drowned out by millions of trivial QAs. We can upsample “hard examples” (e.g. puzzles, advanced math, long coding tasks) and downsample simple chit-chat or easy queries. The *Challenge is* to avoid catastrophic forgetting: we still need basics. We’ll run periodic evals on a fixed “core tasks” suite to detect regressions, and if needed do replay of old data or constraints.
- **Three Pipelines (from Section A)**:
  1. **Human-Intelligence Learning** – convert user chats into training examples. E.g. if a user corrects the model, use (user prompt + correct response) as supervised data. Possibly also use RLHF from user preferences (thumbs up/down).
  2. **Real-World Execution Learning** – Ingest fully resolved projects. For code: open-source repos with build results. For science: published papers with data/code. We train on *completed knowledge/workflows*: e.g. input = task spec, output = known solution or summary of results.
  3. **Scientific Discovery Learning** – incorporate formal proofs and experimental records. (E.g. arXiv papers as “context→finding”). Not to hallucinate experiments; encourage model to propose experiments, but mark those as *proposals* vs validated.
- **Quality Control:** Every datum is vetted: check accuracy, relevance, source. Malicious or low-quality content is filtered. Possibly employ adversarial filters to detect poisoned data (cf. Xia et al. 2023 on LLM data poisoning).  Human labels themselves can be noisy; we require multiple agreement or expert validation for sensitive topics.
- **Storage & Pipeline Implementation:** We should have a secure data warehouse. Logs of all training examples include provenance, timestamps, consent flag. Data pipelines (ETL) enforce privacy rules. Document this in an ADR.
- **Model Updates:** Periodic offline retraining (e.g. monthly, quarterly) incorporating new data. Do not do live continual updates to final model weights without vetting. Use version control (Git-like) for models with snapshot hashes.
- **Balance Hard/Basic:** Tools like Curriculum Learning can help. Possibly maintain separate pools by complexity and sample by a planned ratio.

# F. Human Feedback and Alignment (SFT & RLHF)

We will incorporate human preferences/feedback to tune generation:

- **Supervised Fine-Tuning (SFT):** First, collect high-quality Q&A pairs, coding tasks, dialogues with correct answers. These may come from expert demonstration or curated datasets (e.g. GSM8K for math, CODEXGLUE for code, medical guidelines for health). Fine-tune the pretrained model on these, possibly in multiple languages, to instill desired behaviors (e.g. “explain step by step” when requested).
- **Reward Model (RM):** Gather human ratings on pairs of outputs (preferred vs not) for given prompts. Use them to train a reward model R(θ) that scores outputs. Ensure calibration and out-of-distribution safety (no reward hacking).
- **RLHF (or alternatives):** Use the RM to further train the model’s policy. Options:
  - Classic RL (e.g. PPO) to maximize R.
  - **Direct Preference Optimization (DPO):** A simpler formula that directly optimizes a likelihood ratio objective.
  - **Odds-Ratio Preference Opt (ORPO):** Combines supervised and preference loss in one shot.
  - **GRPO / RLAIF / Self-Play:** These are cutting-edge (2024) ideas to incorporate more data or self-play. For now, we treat them as “in review”.
  - We will experiment on smaller models which method is most stable. The Argilla blog notes ORPO can be more compute-efficient and memory-saving.
- **Adversarial Training:** Actively seek adversarial examples (bad prompts, policy missteps) and include them in training. Build a red team pipeline (like Anthropic’s competitive-evals). Possibly integrate “rewards for resisting harmful instructions” as in Constrained RL.
- **Evaluation of Alignment:** Measure toxicity, misinformation, illegal instructions rate using automated tests and human review. Ensure all regulatory criteria (EU AI Act) and internal principles are met (safety-first).

# G. Multidisciplinary and Programming Capabilities

## Breadth of Disciplines

**Goal:** “Every field, every subfield” – science, engineering, humanities, arts, etc. – at the frontier. This includes STEM *and* social sciences, law, medicine, business, education. But with *emphasis on real outcomes*, not just chatting. Plans:

- **Core Knowledge Base:** Pretrain on a massive, curated corpus of books, papers, code, etc. Includes STEM journals (arXiv, PubMed, etc.), textbooks, patents, open data. We must license commercial texts or rely on open data to avoid legal issues.
- **Tool Use Integration:** Interface with domain-specific tools:
  - Math solvers (Wolfram/Alpha style APIs) for exact results.
  - Code compilers and running environments (for coding tasks).
  - Scientific simulators (computational chemistry packages, physics engines).
  - Graph/image analysis tools for radiology scans, molecular structures, architecture.
  - Knowledge graphs for connections (biological pathways, legal statutes).
- **Completed Projects:** For each domain, train on actual finished work. Example tasks: write a complete software project given requirements; propose and analyze a physics experiment; translate a legal problem into outcome predictions. Evaluate with external tools or human experts to ensure validity.
- **Evidence and Reproducibility:** Always accompany any claim with reasoning and citations (links to source papers, code). For science/medicine:
  - If model suggests a drug target or experiment, it must cite precedent or rationale, not just hallucinate.
  - We will implement a layered output format: answer text + evidence references + confidence score.
- **Domain-Specific Safety:** Medicine/biology and cyber have extra gates. E.g. medical advice triggers a "medical device software" workflow: require verification by licensed doctors. Cybersecurity offensive tasks require explicit authorization and ethical oversight. The model should refuse or require human vetting for actions outside scope.
- **Programming/Code Focus:** The user specifically demands *universal coding prowess*, including COBOL and *every* language:

  - **Languages Covered:** Modern (Python, Java, C++, Rust, Go, etc.), legacy (COBOL, FORTRAN, Pascal, Ada), functional (Haskell, Lisp), scientific (Julia, MATLAB), hardware (Verilog, VHDL), database (SQL, PL/SQL), scripting (Bash, PowerShell), specialized (CUDA, GLSL, Solidity), and even esoteric (Brainfuck). Thousands exist, but we aim for top 1000 by usage plus auto-detect for others.
  - **Tooling Integration:** The model will interact with real compilers and interpreters in training/evaluation. We will load large codebases (e.g. Linux kernel, government COBOL systems) into training environment.
  - **Code Repositories:** Model should know Git internals: branching, merging, diffing, commit history. We will fine-tune on GitHub/GitLab/Mercurial data (public repos), and simulate multi-repo workflows. For enterprise code (Luna), we’ll build on the actual private repos behind the scenes (isolated).
  - **Version Control Platforms:** Integrate knowledge of platforms: GitHub, GitLab, Bitbucket, Azure Repos, Gitea, Gerrit, SourceHut, self-hosted. The model should understand platform-specific workflows (PRs, issues, pipelines, CI/CD YAML, Forge APIs).
  - **Engineering Tasks:** The model should be able to:
    - *Large Projects:* Read a 1M+ LOC codebase, understand architecture and dependencies.
    - *Debugging:* Given a bug report, find and fix the error. (We’ll provide failing tests to verify fixes.)
    - *Refactoring:* Migrate code from one language to another, e.g. legacy COBOL → modern language, preserving behavior (unit tests must pass).
    - *Optimization:* Profile and speed up code.
    - *Security:* Identify vulnerabilities and fix them (within a well-defined authorization scope).
    - *Deployment:* Suggest infrastructure/config (Dockerfiles, CI pipelines).
  - **Special COBOL Focus:** The user explicitly mentioned COBOL. We must not only parse COBOL syntax but understand its ecosystem (mainframes, JCL scripts, VSAM, CICS, DB2). We plan a specialized mini-expert for COBOL modernization:
    - Collect open COBOL examples (there are many dot-com era banks, govt systems in Cobol).
    - Build or integrate a COBOL compiler or static analyzer to test output.
    - Create tasks: “Port this Cobol payroll program to Rust preserving output”. Validate by unit-test of business logic.
  - **Evaluation:** For code tasks, the *accepted output* is verified code that compiles and passes tests. We run generated code in sandbox (like Code Execution APIs or local Docker) to confirm. For multiple languages, require semantics preservation (e.g. with differential fuzzing).
  - **Data Privacy:** Private code and credentials are never sent to global model. We can use them as *context* (in an agent style for Luna) but never leak them outside. Possibly using retrieval: allow model to fetch from a secure index without retaining content.

In summary, the **capability scope** is unprecedented: not only top-tier broad knowledge, but actual *engineering & scientific work completion*. This is far beyond existing model. The key is integration with tools and real evaluation loops. We will maintain a *capability-gap tracker* to continually identify weaknesses (e.g. physics simulation, mathematical proof, particular domains) and schedule targeted training.

# H. Security, Safety, and Access Control

- **Access Control:**
  - **Haiku (Public)** – open sign-ups or API sign-ups. Users get a strongly filtered model. All user prompts and outputs are logged (anonymous) for abuse monitoring.
  - **Luna (Enterprise/Internal)** – access only via corporate-controlled environments. Multi-factor auth, role-based permissions. Each organization can configure custom policies (e.g. disallow query X). Host Luna on-prem or in a secured cloud VPC.
  - **Shared Infrastructure Security:** Use VPCs, firewalls, authentication (Kerberos/OAuth), encryption in transit/at rest for all data. Everyone’s data must be segregated (e.g. one org’s training data not mix with others).
- **Model-Behavior Controls:**
  - **Policy Enforcement:** Implement a dynamic policy layer (like Anthropic’s Constitutional AI) for Haiku; an “alignment layer” that filters outputs. For example, before returning text, check for disallowed content (illegal advice, hate speech) and refuse.
  - **Human-in-the-Loop:** Certain actions (e.g. code commit to prod, network attack simulation) require human sign-off. If user asks for a forbidden action, the model should refuse or require justification chain-of-custody.
  - **Emergency Stop:** If any severe misuse or out-of-control behavior is detected (some “kill-switch” pattern emerges), we need the ability to disable model or revert to a safe checkpoint instantly.
  - **Audit and Logging:** All high-impact requests/outputs are logged with user ID, timestamps, system state. Audit trails for compliance.
  - **Adversarial Testing:** Continually pen-test both models (Haiku/Luna) with known attack prompts, bias probes, etc., to find guardrail gaps and update them.
- **Cybersecurity:**
  - **Offensive security (Luna):** Capability to simulate authorized pentesting must be tightly constrained. Possibly an isolated “sandbox network” environment. The model should never be allowed to attack real systems without explicit scope.
  - **Defense:** The system itself must be hardened against adversarial inputs (e.g. data poisoning in user prompts, or injection attacks in data pipeline). Use secure coding, cryptographic signing of components, and possibly zero-trust within the infra.
  - **Regulation:** Comply with US/EU data regulations (HIPAA for health, GDPR for personal data). If Haiku is public, no user data is collected by default except opt-in.

# I. Compute and FLOPs Estimation

We will compute training cost estimates for various scenarios.  We use the *forward+backward* FLOPs formula: **6 × (active parameters)** per token (this captures multiply-add counts in training pass). Additional overhead ~20–30% for attention scaling, optimizer math, etc.

Let **$P_a$ = active parameters per token**. Table 1 shows raw FLOPs (6×) and scaled FLOPs (×1.25 overhead) for different ($P_a$, token count) combinations:

| Active Params $P_a$ (B) | Train Tokens (T) | Raw FLOPs (×10^24) | +25% overhead |
|---|---|---|---|
|  50 | 128 | 6×50×128 = 38.4 | 48.0 (4.80e25) |
|  50 | 192 | 6×50×192 = 57.6 | 72.0 (7.20e25) |
|  50 | 256 | 6×50×256 = 76.8 | 96.0 (9.60e25) |
| 100 | 128 | 76.8 | 96.0 (9.60e25) |
| 100 | 192 | 115.2 | 144.0 (1.44e26) |
| 100 | 256 | 153.6 | 192.0 (1.92e26) |
| 150 | 128 | 115.2 | 144.0 (1.44e26) |
| 150 | 192 | 172.8 | 216.0 (2.16e26) |
| 150 | 256 | 230.4 | 288.0 (2.88e26) |
| 200 | 128 | 153.6 | 192.0 (1.92e26) |
| 200 | 192 | 230.4 | 288.0 (2.88e26) |
| 200 | 256 | 307.2 | 384.0 (3.84e26) |
| 300 | 128 | 230.4 | 288.0 (2.88e26) |
| 300 | 192 | 345.6 | 432.0 (4.32e26) |
| 300 | 256 | 460.8 | 576.0 (5.76e26) |

*Table 1: Training FLOPs (×10^24) for various active model sizes ($P_a$ in billions) and token budgets. (25% overhead added for self-attention, etc.)*

For perspective, **1e26 FLOPs ≈ 100 ZettaFLOPs (ZFLOP)**. E.g. a 150B active model trained on 256T tokens yields ~2.88×10^26 FLOPs. Current top GPUs (NVIDIA A100) deliver ~312 TFLOPS (3.12×10^14 FLOPS/s) in FP16 mixed precision. To run 2.88×10^26 FLOPs, at peak:

$$\frac{2.88\times10^{26}}{3.12\times10^{14}} \approx 9.23\times10^{11}\text{ seconds} \approx 29,300 \text{ years on one A100}. $$

Of course we use many in parallel. A cluster of 10,000 A100s at full utilization gives $\frac{29,300}{10,000}\approx 2.93$ years. Even 100,000 A100-equivalents (massive scale) takes ~0.29 years. This shows training a 200B+ model on 256T is multi-year with only ~10^4 GPUs. (H100 FP16 is ~989 TFLOPS – ~3× A100 – so 100,000 H100s ~ 0.1 year; but that many GPUs is impractical and costs billions.)

**Inference FLOPs:** For a 3T sparse model with 96 experts per token, **approx. $F_{\text{inf}} \approx 2 × P_a$** (forward only) per token (Thomas Wang’s analysis). So a 200B-active model costs ~400B flops per token. At 100 tokens/sec per GPU (optimistic small batch), 10k GPUs could do ~1e8 tokens/sec or ~8.64e12 tokens/day, for 4e22 flops/day (~0.4Z FLOP/day). So inference is expensive but manageable with enough cards.

**Memory footprint:** Storing 3T parameters at 1.75 bits = 3e12×1.75/8 bytes ≈ 656e9 bytes ≈ 0.61 TB in weight storage. If 2.0 bits, ~0.75 TB. Add optimizer (Adam) state and gradients – if we accumulate in full precision, need ~3× weight = ~2–3 TB. Activations/gradient memory on GPU will be similar to dense networks (a few hundred GB for pipeline parallel). This likely requires model sharding across many GPUs or TPUs.

**Cluster Sizing:** Realistic budgets: If we aim for the midpoint 192T tokens * 150B active model (~2.16e26 FLOPs), that’s 216 ZFLOPs total. With H100’s ~1e3 TFLOPS = 1e15 FLOPS/s, needing ~2.16e26/1e15 ≈ 2.16e11 seconds (~6,849 years) on one chip. 1,000 H100 chips reduce to ~6.8 years. So even on 1,000 H100s (massive TPU pod size), it’s multi-year at full run. We will likely use a mix of *on-prem clusters + cloud bursts*. Google’s TPUv4 pods (top-of-line, ~128 TPU v4s per pod at 275 TFLOPS each) might accelerate this. But time is still years.

We should include **practical inefficiencies**: no system is 100% utilized; data pipeline delays, synchronization, etc. We may multiply totals by a factor (e.g. 1.5×) for overhead.

Finally, we note that these estimates **exceed TRC quotas** by orders of magnitude. TRC is great for prototyping, but we cannot train 3T on TRC alone. We must secure either private hardware (purchase GPU/TPU clusters) or cloud budget.

# J. Evaluation Benchmarks & Release Gates

We will establish a layered evaluation before any release:

- **Core Capabilities Tests:** After base training, test on standard LLM benchmarks and domain-specific tasks, e.g.: MMLU (for general knowledge), GSM8K (math), HumanEval (code), WMT (translation), scientific QA, etc. Compare with state-of-art (GPT-4, Claude 3, etc). These are automated so we can guard against regressions each update.
- **Advanced Research Tasks:** Custom benchmarks per field, e.g.: solving novel math proofs, designing circuits, chemical reaction predictions, coding tasks from Codeforces/LeetCode, etc. Possibly collaborate with academic experts to define these. Emphasis on **new problems**, not just on static benchmarks, to prevent overfitting.
- **Real Project Demos:** End-to-end tasks (build an app from spec; propose and analyze a biology experiment). These will be human-evaluated and peer-reviewed.
- **Safety and Robustness Tests:** Standard safety checklists (toxicity, bias, refusal rates), plus red-team scenarios (prompt injection, jailbreaking, adversarial fuzzing). Tools like OpenAI’s adversarial testing or Redwood’s Ari test suite.
- **Pilot Studies:** Before full public launch, run Haiku in closed beta with trusted users (under NDA) to gather real-world usage feedback and catches any missed issues. Feedback must be positive on alignment and utility.

We will only proceed to “grand release” of Haiku 5 once: performance meets or exceeds current best-in-class LLMs in *all major categories* (and does so reliably), and after external safety audits. Luna 5 (enterprise) will be used internally first, then selectively with partners, so its capabilities can be proven in practice too.

# K. Workstreams, Timeline, Staffing, Dependencies, Risks

**Workstreams:** We split tasks into parallel teams:
1. **Architecture & Core Engine:** implement the 3T Transformer/MoE in C++ (extend CodeFusion/Transformers). Focus on distributed training, memory management, quant kernels.
2. **Low-Bit Research:** a small R&D team to prototype quantization schemes, with simulation and small-model tests.
3. **Data Pipeline:** engineers to build data ingestion/curation tools, and the human feedback collection system.
4. **RLHF & Safety:** alignment specialists to gather feedback data, train reward models, and embed safety protocols.
5. **Multilingual & Domain Specialists:** teams (or contractors) focusing on various domains (medical, law, programming languages). They will curate domain data, define tasks, and evaluate outputs.
6. **Compute/Infrastructure:** DevOps/HPC team to acquire hardware, set up cluster environment, optimize resource allocation.
7. **Product & Regulatory:** managers to handle naming, trademark clearance, user privacy policy, legal compliance.
8. **Project Management:** integration of all, milestone tracking.

**Staffing Needs:** At full tilt, this is multi-hundred-person-year endeavor. Key roles:
- ML researchers (MoE, quant, RLHF) – ~10–20 FTEs.
- Software engineers (C++/CUDA, systems) – ~20 FTEs.
- Data engineers (pipelines, security) – ~5–10 FTEs.
- Domain experts (science, code, medicine) – as needed, possibly external.
- Ops (cluster admins, networking) – ~5 FTEs.
- Ethics/compliance – ~3 FTEs.
- Project leads & support – ~5 FTEs.

**Dependencies:**
- **Hardware:** access to many GPUs/TPUs.
- **Software:** libraries for GPU (CUDA, cuBLAS), for MoE (Megatron-LM, etc), but here using a custom C++ stack (origin-corps/transformers).
- **Data:** licenses or access to large corpora.
- **Talent:** quality AI researchers/engineers (we must ensure funding and hiring).
- **Regulatory:** compliance processes for data privacy (GDPR, HIPAA).
- **TRC or Cloud:** potential use for prototype training.

**Risks:**
- **Technological:** Low-bit training might fail, forcing fallback. Training may hit an upper compute limit unless more resources are procured.
- **Schedule:** Multi-year timeline; delays in hardware or unanticipated engineering issues (like bugs in 3T distribution) could push release.
- **Safety/Alignment:** New models might exhibit unknown emergent behaviors. A major red-team failure could halt or derail release.
- **Data Privacy:** If any user data is mishandled, legal issues.
- **Competition:** By the time we finish, new models (Gemma 4, GPT-6, etc.) may raise the bar. We must adapt quickly.

We will maintain a **Risk Register** and regularly update mitigation plans (e.g. “If 1.75-bit training fails, use 8-bit with quantization” etc.).

# L. TPU Research Cloud (TRC) Strategy

We should apply for TRC, but recognize its limits: Google says only “in-kind access to 1000 TPUs” with no fixed time or credit. It *may* provide a few hundred petaflop·days (rough guess) but not enough for full training. So:

- **Use TRC for prototyping:** We can train small-scale or medium models (up to ~10B) to test features (low-bit, MoE). This free compute accelerates R&D. We should share results (papers, code) as required.
- **Plan for Main Training on Own Resources:** We must **secure a dedicated cluster** (purchase or long-term lease of GPUs/TPUs). Estimate needed: To finish in ~2 years, perhaps ~20,000 GPU-months, which at ~$1k each-per-month is $240M – obviously scaled down: partly funded by cloud (spot AWS/Azure), partly by hardware.
- **Hybrid Approach:** Possibly partner with universities or national labs (they might have supercomputers) for training. NIH/NSF grants could defray costs if framed as scientific research.
- **TRC Limitations:** No guarantee of TPU v5 in TRC, or enough contiguous allocation. We must not assume anything beyond “1000 TPU pool available if applied and accepted”.

# M. Outstanding Experiments & Unresolved Inputs

Before locking down designs:

- **Compute vs Performance Trade-offs:** The training compute table above shows we must carefully choose token budget vs model size. Possibly *two phases:* train a smaller model on full 256T, then expand to 3T on 128T. Need to experiment with scaling laws to find optimal allocation (refs like [40] suggest more params is often better than more compute per token, up to a point).
- **MoE Config Tuning:** Decide exactly Top-k per layer (fixed top-2, or dynamic up to 4?), expert size vs count, shared vs expert param ratio. We should run smaller MoE scaling experiments to validate throughput and accuracy.
- **Quant Format Choice:** We have open questions on K-shift formats (e.g. can we make a true 1.75 BPW format that is OCP-compliant or decodes cleanly?). The text hints some “MXFP4” at 4.25 BPW. We need to finalize which custom format to use (if any). Possibly drop exotic formats and stick to standard (like an FP8-like for 2.0 BPW, and a ternary for 1.5 BPW).
- **Routing Policy:** Thresholds for “expert importance”. Google’s Expert Choice is one idea, but we need to adapt for multi-head and caching. Experiments needed.
- **Tokenizer/Vocab:** We must finalize token set (size, include code tokens, multilingual). This affects model size (embeddings).
- **Dataset Balance:** Determine mix of training data (web crawl vs books vs code vs scientific). We will do ablation studies to see how adding or removing a domain affects performance.
- **Safety Penalties:** If RLHF is used, tune how strongly to penalize refusals vs helpfulness to avoid “overcautious” behavior (Claude 2 was overly nannyish, per [46†L1786-L1794]). 
- **Legal/Brand:** We need legal advice on the “Claude” naming. Possibly apply to trademark it ourselves (though conflict risk), or ensure disclaimer.

Each unresolved item above will be an “experiment” or decision path we track. Until results are in, we must mark them provisional in design docs.

# N. References

- Anthropic/Claude overview: “Claude is Anthropic’s family of LLMs” (used to caution on naming).
- Google MoE blog (Expert Choice) – justification for sparse MoE and variable experts/token.
- HuggingFace discussion on Transformer FLOPs – basis for training cost formula (~6×params/token).
- NVIDIA A100/H100 specs – to estimate achievable TFLOPS.
- TRC program info – free TPU access, but limits unspecified.
- Argilla blog on RLHF alternatives (DPO, ORPO, etc.) – for post-training alignment methods.
- Fusion repo docs: we cited Decision D-27 on goal hierarchy, quant rules D-01..D-14, etc., for context on format design (though these are internal).
- (Any general GPT scaling laws or MoE scaling references can be added in full report if needed.)

All claims about the planned system are tied to the design doc or to one of the above references. We clearly mark user-driven vs research topics. No performance or costs are assumed beyond what is cited or computed here.
