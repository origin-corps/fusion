<div align="center">
  <img src="./docs/assets/F.png" alt="Fusion" width="200" />

  # Fusion

  **One superproject. Two components. One exact goal.**

  Fusion is the umbrella over the C++20 quantization engine (Transformers-Fusion) and the Windows
  launcher workspace (CodeFusion). It owns the detailed documentation set that carries the
  decision log (`docs/decisions-and-rules/decision-log-detail.md`), the grind tree and telemetry
  (`docs/telemetry-and-planning/grind-dashboard-detail.md`), the research index
  (`docs/research-and-theorems/research-index-detail.md`), and the blueprint and master-plan
  mechanisms (`docs/architecture/blueprint-masterplan-detail.md`). Living counts in this README
  are verified against the live tree (latest audit 2026-12-29) with the commands in the colophon;
  dated historical sections keep their era labels.

  <p>
    <a href="#-table-of-contents"><b>TOC</b></a> •
    <a href="#-vision"><b>Vision</b></a> •
    <a href="#-the-problem"><b>Problem</b></a> •
    <a href="#-what-fusion-is"><b>Fusion</b></a> •
    <a href="#-research-foundation"><b>Research</b></a> •
    <a href="#-architecture"><b>Architecture</b></a> •
    <a href="#-the-decision-log-d-01--d-33"><b>Decisions</b></a> •
    <a href="#-the-mathematics"><b>Math</b></a> •
    <a href="#-theorems-and-proofs"><b>Theorems</b></a> •
    <a href="#-phase-by-phase-roadmap"><b>Roadmap</b></a> •
    <a href="#-catalogs--inventories"><b>Catalogs</b></a>
  </p>

  [![Decisions](https://img.shields.io/badge/decisions-65plus-8b5cf6?style=flat-square)](docs/decisions-and-rules/README.md)
  [![Ladder](https://img.shields.io/badge/ladder-156%20formats-f59e0b?style=flat-square)](docs/formats-and-ladder/README.md)
  [![Research](https://img.shields.io/badge/research-18plus%20items-22c55e?style=flat-square)](docs/research-and-theorems/README.md)
  [![Goal](https://img.shields.io/badge/side%20goal-exact%201.0%20BPW-16a34a?style=flat-square)](docs/decisions-and-rules/README.md)
  [![Audits](https://img.shields.io/badge/security%20audits-1%2F10-ef4444?style=flat-square)](docs/telemetry-and-planning/README.md)
</div>

---

```powershell
# The three-repo reality
git submodule status          # live pins: transformers 52f52a5c, code 3213e9dc7 (2026-12-29 audit)
node code/scripts/rebrand/check-consistency.mjs   # 13-check launcher gate
# Detailed instruments, distilled into this repo from the snapshot mirror:
#   docs/decisions-and-rules/decision-log-detail.md
#   docs/telemetry-and-planning/grind-dashboard-detail.md
#   docs/research-and-theorems/research-index-detail.md
#   docs/architecture/blueprint-masterplan-detail.md
```

---

> **Status:** experimental superproject under active development. Component revisions are
> pinned. **For users and contributors:** start with the commands below, then `docs/README.md`;
> the decision-log detail, grind/dashboard detail, research-index detail, and blueprint detail
> pages linked above carry the full distilled records in this repository.

---

## 📋 Table of Contents

- [Vision](#-vision)
- [The Problem](#-the-problem)
- [What Fusion is](#-what-fusion-is)
- [The Context-Recovery Contract](#-the-context-recovery-contract)
- [Research Foundation](#-research-foundation)
- [Architecture](#-architecture)
- [The Decision Log (D-01..D-65)](#-the-decision-log-d-01--d-65)
- [The Mathematics](#-the-mathematics)
- [Theorems and Proofs](#-theorems-and-proofs)
- [The Documentation Programme (D-31)](#-the-documentation-programme-d-31)
- [The Publication Package](#-the-publication-package)
- [Git and Submodule Protocol](#-git-and-submodule-protocol)
- [The Security Audit Programme](#-the-security-audit-programme)
- [Phase-by-Phase Roadmap](#-phase-by-phase-roadmap)
- [Current State](#-current-state)
- [Catalogs & Inventories](#-catalogs--inventories)
- [Honest Flags](#-honest-flags)
- [Contributing](#-contributing)
- [References](#-references)
- [License](#-license)
- [Changelog](#-changelog)

---

## 🎯 Vision

Build the **complete Fusion superproject**: a C++20 engine that owns its quantization ladder
end to end, a Windows launcher that hosts nine seats under one registry, and a knowledge base
that makes every claim reproducible. Nothing about the product is approximate: the wire is
exact, the counts are exact, the goal is exact.

### Core vision (from the decisions)

- **Main goal** = the entire superproject: every domain, every seat, every track complete.
- **Side goal** = the maximum quality at **exact 1.0 BPW** — 1.5 BPW is the stepping stone.
- **156 live formats** (`FORMAT_COUNT` in `types.h`, progression through 153/154/156), every name == nominal == wire BPW, every wire value on the
  `.0 / .25 / .50 / .75` grid.
- **One registry**: `arch/windows.json` is the single source of truth for the launcher's nine
  seats; aliases resolve to exactly one part.
- **One decision log**: snapshot detail D-01..D-65 in
  `docs/decisions-and-rules/decision-log-detail.md`, append-only, every rule with provenance;
  the living log extends beyond the snapshot.
- **One grind tree**: T1..T15 in `docs/telemetry-and-planning/grind-dashboard-detail.md`,
  one item to 100% before the next starts.
- **Ten security audits**, each producing a finding, a severity, a fix and a regression test.
- **A long-form publication programme** (the 512-page target is programme-era wording;
  build material is excluded from the documentation sets by ruling and page counts are
  quoted only from live verification runs — see `docs/publication/README.md`).

### Why?

- **Exactness is verifiable.** An approximate target cannot be checked; an exact one is one
  `wc -l` away from proof.
- **Wire truth survives time.** Old checkpoints must decode or fail loudly — never silently
  reinterpret.
- **Research earns the format.** Every format decision cites a paper, a measurement or a proof;
  the research foundation below carries the live-verified sources.
- **The documentation is the product.** A capability that cannot be explained is not finished.

---

## 🔥 The Problem

Three failure modes kill AI infrastructure projects, and Fusion is built against all three:

1. **The lie in the wire.** A format named 2.0 BPW that actually writes 2.625 BPW poisons every
   size estimate downstream. Fusion's answer: the name is the contract (D-03), and 27
   name-vs-wire gaps were rewired, not renamed.
2. **The silently open task.** A defect list that lets items fade into prose loses track. The
   answer: the defect register stays the ledger (flow distilled in
   `docs/telemetry-and-planning/grind-dashboard-detail.md`), and the grind tree checkboxes
   leave nothing open without a line that says so.
3. **The unexplainable product.** A capability without documentation is unfinished — the
   publication package, the three READMEs and the theorem note are deliverables, not
   afterthoughts.

The quantization reality that motivates the ladder: neural weights are not uniform. A small
fraction of blocks are salient and need high precision; most blocks tolerate aggressive
quantization. A single uniform format either wastes bits on the easy blocks or destroys the
salient ones. Fusion's ladder assigns formats per block, and the wire arithmetic proves what
each tier costs before any encoder is written.

## 📦 What Fusion is

Fusion is the superproject that turns three repositories into one product:

| Repository | Role | Contents |
|---|---|---|
| `fusion/` (this repo) | the superproject | decisions, telemetry, research, blueprint detail pages under `docs/`, publication programme |
| `transformers/` | the engine | C++20 quantization, training, inference, serving |
| `code/` | the launcher workspace | Launcher Desktop, nine component seats, payloads |

The superproject does not duplicate component source. It records which commit of each component
is pinned, and it owns the cross-repository claims that neither component can make alone. The
engine owns the model, the quantization ladder, training, inference, serving and the numerical
kernels. The launcher owns the desktop shell, the component registry and the reverse-engineered
seats. The plan owns the decisions, the evidence and the grind tree. A change that spans two
components is recorded here, with the two pins that make it reproducible.

The product name is Fusion. The engine is Transformers-Fusion. The launcher workspace is
CodeFusion. The three are related but not interchangeable, and this README keeps the distinction
visible.

### The four instruments

| Instrument | Path | What it answers |
|---|---|---|
| Dashboard | `docs/telemetry-and-planning/grind-dashboard-detail.md` | live state: heads, gates, dirt, ledger (snapshot structure and discipline; live gate state only from an actual run) |
| Grind tree | `docs/telemetry-and-planning/grind-dashboard-detail.md` | what is next, with sub-to-dos (T1..T15 snapshot digest with era labels) |
| Decision log | `docs/decisions-and-rules/decision-log-detail.md` (summary: `docs/decisions-and-rules/README.md`) | every binding rule D-01..D-65, with provenance and status |
| Research index | `docs/research-and-theorems/research-index-detail.md` (summary: `docs/research-and-theorems/README.md`) | what was studied (R-01..R-18) and what it proved, with evidence labels |
| Blueprint and master plan | `docs/architecture/blueprint-masterplan-detail.md` | mechanisms: loop taxonomy, G/S, NCM, DSpine, EIN, context rot, K-shift |

The dashboard is regenerated, not hand-edited. The todo tree and the decision log are edited by
hand and then reflected in the dashboard. The archive is reference-only: it preserves deleted
documents once and never overrides them (D-26). Retired and verified facts enter through dated
records, never through silent rewrites.

## 🧭 The context-recovery contract (regenerated 2026-12-29)

A new agent orients itself from the checked-in documentation set
and the live tree, in this order:

1. `docs/README.md` — the three-set map, binding placements, and
   reading paths for every topic.
2. `docs/architecture/README.md` — repository topology from the
   live submodule file and component boundaries; then
   `docs/architecture/blueprint-masterplan-detail.md` — the
   blueprint, the master-plan completion loop, and the mechanisms
   registry (loop taxonomy, G/S, NCM, DSpine, EIN, context rot),
   distilled from the operator snapshot mirror.
   (Verified presence finding: no plan-record folder exists in
   this checkout, so the detail pages under `docs/` are the
   in-repository homes of those records.)
3. `docs/decisions-and-rules/README.md` — how binding rulings are
   recorded; then `docs/decisions-and-rules/decision-log-detail.md`
   — the full per-decision digest D-01..D-65 with dates and status.
4. `docs/telemetry-and-planning/README.md` — dashboards, grind
   discipline, and defect flow; then
   `docs/telemetry-and-planning/grind-dashboard-detail.md` — the
   grind tree, dashboard structure, census method, and defect
   register flow in detail.
5. `docs/research-and-theorems/README.md` — research summaries;
   then `docs/research-and-theorems/research-index-detail.md` —
   the full R-01..R-18 index with evidence labels and audit slots.

The contract exists because the project is larger than one context window and older than one
session. A reader who skips the order tends to re-litigate a closed decision or to re-open a
finished task. A reader who follows the order can name the current state, the next action and
the rule that constrains it — from documents that exist in this repository.

```text
# Re-read live counts before quoting them; detail pages carry the snapshot records.
wc -l README.md code/README.md transformers/README.md   # current file lengths, re-read live
```

---

## 🔬 Research foundation

Every format decision in this project cites a source. The six external anchors below were
re-verified live on 2026-11-14 via the in-app browser against the arXiv abstract pages; the
internal anchors are the project's own audit trail.

### The six live-verified papers

| Paper | Verified claim |
|---|---|
| **NCM — Next-Concept Modeling** (arXiv 2610.14162) | A multiscale residual VQ-VAE encodes text into a hierarchy of discrete codes; a transformer generates one level at a time, predicting all codes within a level in parallel. LM1B: better generative perplexity than the strongest diffusion baseline at **21× faster**; OpenWebText **10×**; XSum ROUGE-L matched at **31× faster**; Sudoku beats autoregressive and diffusion baselines with fewer function evaluations. |
| **LoopQ** (arXiv 2605.16343) | Looped models are PTQ-sensitive for three reasons: distribution shift across roles, state reuse across loop transitions, and recursive error accumulation. LoopQ answers with loop-aware activation scaling, cross-loop state alignment and trajectory-aware calibration. W4A4: **67.8%** average relative five-task accuracy improvement across four backbones; **75.2%** conservative average relative perplexity reduction across eight backbone-dataset pairs vs the strongest static PTQ. |
| **LoopQuant** (arXiv 2610.16368) | Three components: Cross-Loop Distribution Canonicalization (CLDC), Interaction-Aware Loop-wise Precision Allocation (ILPA), Loop-Conditioned Task Calibration (LCTC). On Ouro-2.6B, W4A4 surpasses all W4A8 baselines with **−65.3%** memory, only **+3.4%** storage over naive INT4, and a **1.7×** decode speedup over BF16. |
| **Feedback exposure** (arXiv 2609.30820) | Two failure modes of standard PTQ on looped transformers: **feedback exposure** — the non-residual loop-entry adapter fails first, because a quantized layer perturbs the recurrent state without an identity path and the error feeds back at later steps (shown outside transformers too: linear filters, Mamba SSMs); **calibration blindness** — one-step GPTQ builds its Hessian from step-0 activations, so on 9 checkpoints from 7 looped architectures it is worse than RTN on 5. Accumulating the Hessian across recurrence steps wins **9/9** and recovers bf16-level accuracy on Huginn-3.5B. |
| **Microscaling formats** (arXiv 2310.10537) | A per-block shared exponent with narrow FP/INT element types; the first sub-8-bit weights+activations+gradients training with no recipe change. This is the family the project quarantined (D-13) after measuring its 2-iteration-LS tier allocator at −21..−37 dB. |
| **DeltaNet** (arXiv 2406.06484) | Delta-rule linear transformers with a hardware-efficient Householder-product algorithm; 1.3B/100B tokens beats Mamba and GLA on perplexity and zero-shot tasks. The proof basis for the delta associative lemma in Theorem 2. |

### The internal research record

The research index tracks 18 items (R-01..R-18; full detail in
`docs/research-and-theorems/research-index-detail.md`). The audit-ready half: the master-plan loop
(R-01: 117-row source coverage map, 13 gaps, KAT inventory, 156 line-anchors, 7-tree audit,
8 decision gates, arXiv re-resolve 67/67), loop transformers research (R-02: three loop shapes,
G/S formulations as master plan §5c.6), the traditional baseline (R-03), Track A ladder (R-04;
69-format wording in its snapshot title — live count 156), CodeFusion per-part research (R-05:
64 sections × 32 lines of prose), the seat reverse-engineering record (R-06; nine live seat
folders, seven registry parts), the effort-slider RE (R-07: `dsh-claude-effort-slider`
v0.9.4, 38/38 tests), Claude Code effort-slider archaeology (R-08), deleted-docs recovery
(R-09: 288 files into the archive at snapshot time) and the workspace rename (R-10).

The open half: INT × FP programme (R-11), loop quantization Track B (R-12 — never implemented
anywhere; the published numbers sit near 4 BPW, the gap at 1.5 BPW on a looped model is the
project's intersection thesis), mix quantization (R-13), NCM Appendix F.1.1 + I read (R-14),
EIN (R-15), Inferno deep breakdown (R-16), the long-form publication programme (R-17 —
build artefacts excluded from the documentation sets by ruling; see the publication section
below), the three READMEs (R-18 — refreshed; current counts re-read live), and VL-JEPA
(arXiv:2512.10942 — deep research recorded 2026-12-18, implementation later and gated).

Track B's obligations follow directly from the verified papers: protect the loop-entry adapter
(feedback exposure) and accumulate calibration statistics across the recurrence (calibration
blindness). A Track-B design that ignores either reproduces the published failure modes.

## 🏗️ Architecture

### Repository topology

| Pin | Value |
|---|---|
| `code` submodule | `3213e9dc782ae7345404dee1f965427f9b7d4353` (`heads/main`; 2026-12-29 audit, `git submodule status`) |
| `transformers` submodule | `52f52a5c8a820f250f95f09cdd8c95fbfa08b883` (2026-12-29 audit, `git submodule status`) |
| Branch | `main` on all three (`.gitmodules` is the source of truth) |
| Remotes | `origin-labs-ai/code.git`, `origin-labs-ai/transformers.git` (per `.gitmodules`) |

The submodule pins are commits, not branches. A component change lands in the component first;
the superproject then records the new pin and the cross-repository consequence. The pin update
is a real commit, not a note in a chat. A dirty component tree is reported by the dashboard, not
hidden; the operator decides when to commit it.

### The two components at a glance

**The engine** (`transformers/`): C++20, CMake, Ninja + clang builds (`build-norm/`).
156 live formats (`FORMAT_COUNT = 156`, `types.h`), 164 public header files (165 entries
including the `detail/` directory), `tests/` 152 entries excluding `CMakeLists.txt`
(153 files listed in total; the registered set is defined by `tests/CMakeLists.txt` — count
with `ctest -N` on a configured tree) including the codec fuzz corpus over the live ladder.
Source folders at the audit: `src/codec` 22, `src/kernel` 11, `src/backend` 21 files plus
`shaders/`, `src/math` 6, `src/model` 33 files (34 entries), `src/inference` 14,
`src/trainer` 29; `tools/` 28 files; `inferno/` 5 files; `engines/` holds `inference`,
`quant`, and `trainer` (dense, moe, multimodal). Security audit 1/10 complete (quant wire
path, 23/0 regression, dated 2026-11-13). Build gate: configure with CMake + Ninja, then
`ctest --test-dir build-norm -C Release` (see Verification & reproduction below).

**The launcher** (`code/`): 9 folders, 7 registry parts, 2 utility trees (merger, vs-ext).
Aliases Lite → Plus → Pro → Studio → Max → Ultra (retired `#` for GSX-CLI). Registry:
`arch/windows.json`. Gate: 13/13 consistency checks. Payloads: 954 skill directories /
6,959 files, 4 extras zips (7 entries in `extras/` including manifest, README, and the
extracted tree). Onyx's executable is `Onyx.exe` (the RE'd Qoder build is retired;
VS Code OSS 1.147.0 source is Onyx's present content).

### The engine's internal structure

```
transformers/
├─ include/quant/        public headers — types.h (156-format registry), format_compat.h
├─ src/
│  ├─ codec/             block_codec, quant_format, codebook, scale fitting (22 files)
│  ├─ kernel/            SIMD kernels (txn_delta, attention, matmul) (11 files)
│  ├─ model/             transformer, kv_cache, attention, additive_delta_attention (33 files)
│  ├─ inference/         generator, paging, serving (14 files)
│  ├─ trainer/           trainer core paths (29 files)
│  ├─ adapters/          tools, qwen35 engine, import bridges
│  ├─ backend/           GPU compute (D3D12, OpenCL, igpu zero-copy) (21 files + shaders/)
│  ├─ server/            production_core serving
│  ├─ math/              math library (6 files)
│  └─ gle/               the GLE tree (2 files)
├─ engines/              inference, quant, trainer (trainer: dense, moe, multimodal)
├─ tests/                registered tests (CMake-defined; 152 entries excl. CMakeLists.txt)
├─ bench/                benchmarks — not part of the default test run
├─ inferno/              the Inferno kernel + training engine (5 files)
└─ tools/                CLI tools (28 files)
```

### The launcher's internal structure

```
code/
├─ launcher/             index.html, launch.ps1, window.json — "Launcher" window
├─ arch/                 windows.json (registry), brand.ts, layouts.json, README.md
├─ windows/
│  ├─ ingot/             ZCode (Zhipu) source monorepo — 160,239 files (3.9 GB, registry contents string)
│  ├─ onyx/              VS Code OSS source (SOURCE/vscode-main); Qoder build retired
│  ├─ codeix/            OpenAI Codex MSIX (ui-old, ui-new); browser = Chromix
│  ├─ gsx-cli/           opencode workspace (MiMoCode source); alias seat retired (#)
│  ├─ zingma/            Qoder's native Quest/agents window (SOURCE/ extracted)
│  ├─ sonar/             merger/ trees + window.json — DSH seat, not empty live
│  ├─ zenix/             native Claude Desktop 5.1231.2 (SOURCE/ extracted)
│  ├─ merger/            merged window utility (windows.lnk)
│  └─ vs-ext/            VS Code extension utility tree
├─ payloads/             skills (954 dirs / 6,959 files), extras (4 zips), agents/commands/hooks/loops/mcps/mods/plugins/settings
├─ scripts/rebrand/      rename, sync, consistency tooling (12 files at audit)
└─ BRAND.md              what is decided and what is not
```

### The consistency gate (13 checks)

| # | Check | What it catches |
|---|---|---|
| 1 | `arch/windows.json` parses | registry corruption |
| 2 | every part folder exists | a seat pointing at a missing tree |
| 3 | every alias resolves to exactly one part | alias drift |
| 4 | every assigned alias is on the ladder | ladder drift |
| 5 | layout mapping agrees with the registry | launcher card ↔ registry mismatch |
| 6 | launcher cards ↔ registry one-to-one | missing or extra cards |
| 7 | `window.json` files are derived, not hand-edited | manual drift of derived files |
| 8–13 | folder-level facts (contents, status, exe) | seat-level drift |

The gate is not advisory. A red gate stops the step and is recorded in the dashboard record
(distilled in `docs/telemetry-and-planning/grind-dashboard-detail.md`). The seven snapshot
plan verifiers (verify_step1, step2_fix2_verify, step3_verify, step3_subanchors, verify_step5
with 65 checks, step6_audit, arxiv_recheck) are recorded history in that detail page with
their era exit codes; a red verifier is visible, not averaged away. Live gate state today is
only ever quoted from an actual run in this checkout (launcher gate above; engine `ctest`
on a configured tree).

## 📜 The Decision Log (D-01..D-65)

The decision log is the constitution: append-only, every rule with provenance and trace. The
digest below carries D-01..D-33 distilled; the full per-decision detail for D-01..D-65 (dates,
status, supersession chains) lives in
`docs/decisions-and-rules/decision-log-detail.md` (distilled from the snapshot mirror;
the living log extends beyond the snapshot — see also
`docs/decisions-and-rules/README.md`).

### The quantization rules (D-01..D-14)

**D-01 · Ladder pattern L/M/H.** In every family, L = base at exact `.0` BPW, M = base + `.25`,
H = base + `.50` — three genuinely different codecs. The old standalone L duplicate is retired;
the base id IS the L tier.

**D-02 · Q_1 = binary, Q_1_K_H = pure ternary.** `Q_1` keeps binary slot-sign at exact 1.00.
`Q_1_K_H` is pure ternary (−1/0/+1) at exact 1.50 — 48 bytes per 256-weight block: trits base-3
packed + FP16 scale + implicit-zero slots. Q-10/Q-11 are cancelled (F-0).

**D-03 · Rewire direction.** Name says X ⇒ wire costs exactly X: the LAYOUT comes down to the
name, never the reverse. Eight GRP rewire targets (2.625→2.00, 3.5→3.0, 4.5→4.0, 6.5625→6.0,
8.5→8.0, 12.5→12.0, 16.5→16.0, 24.5→24.0). Negative-gap formats retire rather than inflate.

**D-04 · GRP naming.** `QG2` → `Q_G_2` everywhere; canonical pattern `Q_/Q_G_/Q_MX_/Q_G_MX_`
plus `_K_M/_K_H` tiers. Renames carry "formerly known as" comments in code.

**D-05 · Casing.** The all-caps `QUANT` exists only in C/C++ macros and env vars; type names,
comments, docs and printf strings are `Quant`. The lowercase namespace `quant` stays distinct.

**D-06 · BPW granularity.** Every format lands on exact `.0 / .25 / .50` steps. No other wire
values survive — this killed 3.78125, 3.4375, 6.5625 and 2.625.

**D-07 · Zero dead code.** No dead helper, no stub — except ~18 GPU backends that exist but are
unavailable, kept and documented accurately until the backend-completion effort.

**D-08 · Persistence compatibility.** Old `.quant` files survive the ladder change: ids kept in
place, 36 retired holes remapped by `legacy_format_id_remap()` with one log line per file, and
all four clamp sites use `wire_format_valid()` from `format_compat.h`.

**D-09 · M-tier encoder.** Base layout + 1 refinement byte per 32 weights (4 × 2-bit sub-block
scale multipliers ×0.75/×1.0/×1.25/×1.5) — engine-agnostic, provably +0.25 BPW exact.

**D-10 · Ternary tail policy.** Where the exact-1.50 layout does not decompose cleanly, the
encoder never inflates: it drops to the largest tier that fits the name's budget exactly
(ternary → M → L, per size).

**D-11 · K-variant honesty.** Tier logic keys off format ID, never the NAME string — a rename
must never silently change encoder effort.

**D-12 · Scale fitting.** The shared fitter `fit_scale_true_mse`: LS seed → 9-point grid →
12-iteration golden-section → FP16 snap ±6 sweep, in Q3/Q6/Q12 + Q2/Q4. Acceptance: `Q_12 ≥`
old K_H within margin; the `Q_G_12 < Q_G_8` inversion gone.

**D-13 · MX quarantine (D-13 era set).** The 14 MX formats of that era are quarantined: kept,
registry-marked, documented as catastrophic (2-iteration-LS tier allocator, −21..−37 dB),
excluded from dominance claims, not deleted — wire/persistence contracts hold.
`Q_G_MX_3_5` rewires 3.78125 → 3.50. Later waves expanded the MX grid and the Gate-Lift
lifecycle governs it now (see the decision-log detail page, D-35/D-38).

**D-14 · Bench honesty.** Every printed bench number is measured, not hardcoded; every
comparison uses one byte basis. `write_quant_mixed` honors `target_bpw`; the `pick(rs, q_ids, 7)`
OOB read gets real bounds; "negligible" is not a number.

### The process rules (D-15..D-23)

**D-15 · Priorities.** P0 → S (memory safety) → L (ladder) → T (tests) → Q (quality) → Z
(hygiene) → V1 (dominance proof) → R (review findings, code-fusion last because pausable).

**D-16 · One task to 100%.** Serial execution, one worker session per task, DoD gate green
before the next starts.

**D-17 · Execution gate.** Implementation starts only after review workflow `wf_ce1d51d7-91d`
reaches 100%, with a documented complete-by-reconstruction fallback.

**D-18 · Execution name.** This effort is called **Operation Clean**.

**D-19 · Strictness.** "There must be no lapse" — every task's DoD includes evidence
(grep-zero counts, test names, measured numbers), not claims. What is hidden or faked is a
defect by definition.

**D-20 · Known traps.** Field-tested facts feeding the DoDs: the claimed+1-byte fuzz allowance,
the mis-named test_block_codec, the N=256-only audit, the singles>=19 floor, the silent GGUF
zero-fill, and the separate NativeFormat trainer id-space.

**D-21 · Operation Clean ≠ review findings only.** Review findings and the quant overhaul
execute through the same greatest-strictness process; quant tasks run before the R-series.

**D-22 · Ladder count resolved: 69.** 10 base + 18 plain M/H + 9 GRP base + 18 GRP M/H + 14 MX.
The §1.0 budget argument survives as design note D-22a (the mathematics section carries the
proof). Any future claim of 60 is stale — this line supersedes it.

**D-23 · Live defect found during D-22 verification.** All four `.quant` clamp sites used the
old predicate, so every valid format with id ≥ 69 silently decoded as `Format::Q_32` — 17 valid
formats affected. Fixed via `format_compat.h` + `wire_format_valid()`.

### The naming and governance rules (D-24..D-31)

**D-24 · Workspace rename.** `code-fusion/` → `code/`, `transformers-fusion/` → `transformers/`
(2026-11-12); remotes follow; product vocabulary unchanged.

**D-25 · Effort slider.** `code/slider/effort` = `dsh-claude-effort-slider` v0.9.4 (MIT) — a
DSH plugin, 6-stop Low→Ultracode, 38/38 tests. DSH == Sonar (Plus) natively; the Zenix port is
parked until the operator un-parks it.

**D-26 · The archive.** All docs ever deleted are recovered once into the plan-record archive
(288 files / ~10.6 MB at snapshot time). `InNova.png` stays deleted by ruling. Copy-once,
never override. Live summaries of archive material live under `docs/` in this repository.

**D-27 · Goal hierarchy.** MAIN = the entire superproject; SIDE = maximum at exact 1.0 BPW; FP
and INT families both in scope; Loop Quantization never implemented anywhere — Track B will be
first. Every implement-facing document carries the reminder note.

**D-28 · Product-name normalisation.** `TransFormers-Fusion` → `Transformers-Fusion` (83 files
rewritten; byte-length preserving; the `.idx` magic moves with the legacy spelling kept as a
read-only alias).

**D-29 · Zenix-CC → Zenix.** The `CC` suffix removed from product, folder, registry and docs;
the alias registry lists each accepted spelling exactly once.

**D-30 · Wire-magic identity.** The engine `.idx` accepts `Transformers-FusionIDX` (22 B) +
legacy `TransCenderIDX` (15 B) only. `SolIDX` is model-manifest-only. Test 8: 28 tests,
0 failures.

**D-31 · Exact documentation targets.** The three READMEs at 2,048 / 4,096 / 6,144 LOC, the
512-page DOCX and PDF, OriginRouter visual style, telemetry manifests, and a verifier that
refuses off-by-one writes. The hand-authoring round of 2026-11-14 keeps the exact counts while
removing the repeated filler blocks.

## 🧮 The Mathematics

The engine's wire formats are specified by arithmetic, not adjectives. Every formula below is
checkable against `include/quant/types.h` and the ladder contract summarized in
`docs/formats-and-ladder/README.md`.

### BPW and the block budget

For a 256-weight block at `B.00` BPW, the total wire budget is `256·B` bits. Bytes per block:
`bytes = BPW × 256 / 8`. The ten base formats:

| Format | BPW | bytes/block | Layout |
|---|---|---|---|
| `Q_1` | 1.00 | 32 | FP16 scale + 240 sign/2-bit-slot-packed signs |
| `Q_2` | 2.00 | 64 | FP16 scale + lattice 2-bit |
| `Q_3` | 3.00 | 96 | FP16 scale + codebook 3-bit |
| `Q_4` | 4.00 | 128 | FP16 scale + lattice 4-bit |
| `Q_6` | 6.00 | 192 | FP16 scale + codebook 6-bit |
| `Q_8` | 8.00 | 256 | FP16 scale + comp8 8-bit |
| `Q_12` | 12.00 | 384 | FP16 scale + 12-bit |
| `Q_16` | 16.00 | 512 | FP16 scale + 16-bit |
| `Q_24` | 24.00 | 768 | FP16 scale + 24-bit |
| `Q_32` | 32.00 | 1024 | FP32 passthrough |

### Tier arithmetic

M tier: +1 refinement byte per 32 weights = 8 bytes per 256-weight block = exactly +0.25 BPW
(4 × 2-bit sub-block scale multipliers ×0.75/×1.0/×1.25/×1.5).

H tier: +16 bytes per block = exactly +0.50 BPW: doubled candidate search + wider residual term
per family.

GRP tiers: M = +8 B of per-16 4-bit group scale codes; H = +16 B of per-16 affine state
(4-bit scale + 4-bit offset).

### The 256-weight budget proof (D-22a)

**Statement.** A format whose name says `B` bits per weight has a total budget of `256·B` bits
for a 256-weight block. The level payload alone is `256·B` bits, so a grouped layout at exactly
`B.00` cannot carry per-group state at `B.00`.

**Proof.** The block budget is `256·B` bits. At name `B.00` the wire must be `256·B` bits total.
If levels consume all `256·B` bits, the remaining state budget is `0` bits; any per-group scale
requires > 0 bits — contradiction. So a GRP base at `B.00` is the plain base layout under a GRP
name. If levels drop to `B−1` bits, the freed state budget is `256` bits = 1.00 BPW of state,
which is worse than the plain format at every high-BPW family (`Q_G_16` at 15-bit levels is
strictly worse than `Q_16`). ∎

**Consequences.** The GRP base encoder is cut down to the plain-base layout; the genuine
grouping lives in the tiers (`Q_G_x_K_M` at `B.25`, `Q_G_x_K_H` at `B.50`). `Q_G_x` at `B.00`
is byte-identical in layout to `Q_x` — documented as a naming/API alias, never claimed as a
distinct codec.

### Scale fitting (D-12)

The shared scale-fitter `fit_scale_true_mse` (block_codec.cpp:632-695): LS seed → 9-point grid
→ 12-iteration golden-section refinement → FP16 snap ±6 neighborhood sweep. Golden-section on
a unimodal MSE curve finds the minimum in ~12 evaluations to FP16 resolution; the FP16 snap
sweep repairs the quantized-scale error after the continuous fit. Q_12's old 3-iteration LS
seed measured 46 dB while K_H's 24 iterations reach ~59 dB — the acceptance gate is `Q_12 ≥`
old K_H within margin and the `Q_G_12 < Q_G_8` inversion gone.

### Ternary packing (the counting argument)

`Q_1_K_H` at exact 1.50 BPW: 256 × 1.5 bits = 384 bits = 48 bytes per block. A ternary value
carries log₂3 ≈ 1.585 bits of information; 1.5 < 1.585, so a straight packing does not fit
information-theoretically. The layout closes the gap through the zero: the implicit zero class
consumes no wire bits, base-3 digit packing spends `⌈256·log₂3⌉ ≈ 406 bits`, and the remainder
lands in the FP16 scale + implicit-zero slots — 48 bytes exact, verified by
`format_wire_bpw(Q_1_K_H) == 1.50` (gate V22).

### The MX shared-exponent contract

MX formats: a per-block shared exponent `X` with narrow FP/INT element types (2310.10537).
The 14 MX formats keep ids but are quarantined (D-13): the 2-iteration-LS tier allocator
measures −21..−37 dB vs industrial references at the same BPW. The wire/persistence contracts
hold; the allocator rework is a later, separate effort.

### GPTQ on looped models (Track B mathematics)

One-step GPTQ builds its Hessian from step-0 activations only — calibration blindness: the
input directions used later in the recurrence are nearly unweighted in the Hessian, and
one-step GPTQ measures worse than RTN on 5 of 9 looped checkpoints (2609.30820). Accumulating
the Hessian across recurrence steps wins on 9/9 and recovers bf16-level accuracy on
Huginn-3.5B. Track B must therefore (a) protect the loop-entry adapter (feedback exposure) and
(b) accumulate calibration statistics across the recurrence.

## 🧪 Theorems and Proofs

Two theorem families anchor the project: the Cender attention theorems (design theorems for
the constant-memory attention line) and the TransCender wire-identity theorems (the checkpoint
identity contract). A design theorem is not a measured result; the distinction is kept.

### Theorem 1 — Constant memory (Cender)

**Statement.** For any sequence length `n`, Cender state memory `|state| = d²·sizeof(float)`
is constant. Transformers KV memory `|KV| = 2·n·d·sizeof(float)` is linear in `n`.

**Proof.** The Cender recurrence updates a fixed matrix in place:
`state_{t+1} = decay·state_t + k_t ⊗ err_t` where `k_t = W_k·x_t`,
`err_t = v_t − state_t·k_t`, `decay ∈ [0,1]`. No term depends on `n`; the allocation is one
`Tensor{d,d}`, never appended per token. The baseline appends `K_t, V_t` per token, so its
state grows as `Θ(n)`. At `d=4096, n=4M`: `|KV| ≈ 2·4M·4096·2 B ≈ 64 GB` (FP16) versus
`|state| = 4096²·4 B ≈ 64 MB` — a ratio of ≈1000×, constant in `n`. ∎

**Verification gate.** `bench_inference` tok/s vs `n` flat for Cender, decreasing for the
baseline; `max RSS` flat within 5% at `n ∈ {4K, 32K, 128K, 1M, 4M}`; no PSNR regression.

### Theorem 2 — No context rot by construction (Cender)

**Statement.** Under Cender, recall accuracy `Acc(pos)` is independent of total length `n` and
needle position `pos`, up to `decay` tuning. Under softmax attention, `Acc(pos)` is U-shaped
and degrades with `n`.

**Proof sketch.**
1. **Softmax dilution lemma.** `softmax(QK^T/√d)` distributes mass with `∑ p_i = 1`. As
   `n→∞`, expected `p_needle → 1/n → 0`; cross-entropy on the middle token scales as
   `−log p_needle ∝ log n`. Middle recall collapses — the context-rot family.
2. **Delta associative lemma.** `state` is an associative memory over key-value bindings via
   the delta rule, with recall error bound `O(1/d)` independent of `n` (DeltaNet Thm. 3.1,
   arXiv 2406.06484; Titans Lemma 2). Retrieval `y = state·q` is one matrix-vector product —
   no softmax over `n`. Orthogonal page writes add new bindings in an orthogonal subspace, so
   interference `⟨old, new⟩ ≈ 0`.
3. **Decay controls forgetting, not dilution.** `decay^t` fades stale state geometrically,
   preserving recent context without mass dilution. Lost-in-the-middle cannot occur because
   there is no positional softmax to starve the middle; `pos` is irrelevant to state lookup.
4. **Construction.** There exists a `decay` and `k_orth=true` such that for any `n` up to 1T
   tokens, `Acc_Cender(n, pos) ≥ Acc_Transformer(4K, pos) − ε` with `ε→0`. ∎

**Verification gates.** The needle test: 100-page PDF, secret on page 47, positions swept at
0%/25%/50%/75%/100%; Cender flat ≥95% at ~100K tokens with 95% garbage. The context-rot test:
full dump vs the RLM router filter; 70% cost cut, 10× latency drop target.

### Theorems 3 and 4 — Wire identity (TransCender)

**Theorem 3 (bounded reads, fail-closed parsing).** Every `.idx` reader bounds-checks the
header against the magic length (22 B for `Transformers-FusionIDX`, 15 B for `TransCenderIDX`)
before reading further; a truncated header fails closed. Proof: the reader gates are per-magic
(30/23) plus a header-bounds guard, fixed in security audit 1; the regression is
`test_sha256_corrupt` (23/0 pass). ∎

**Theorem 4 (three-source identity agreement).** The engine registry, the model manifest and
the decision log agree on one identity: the engine accepts `Transformers-FusionIDX` (22 B) +
legacy `TransCenderIDX` (15 B); `SolIDX` is model-manifest-only. Proof: D-30 states it, the
registry implements it, Test 8 (28 tests, 0 failures) verifies it. ∎

### Where the theorems came from

The Cender theorems are design theorems grounded in DeltaNet (2406.06484) and Titans
associative recall; the measured bar is the DeepSeek-V4 (MLA) + DeltaNet + Titans reference
set, hashed in the Gauntlet bar freeze. The wire theorems are implementation-verified: the
registry (`include/quant/types.h`), the manifest (`docs/MODEL_MANIFEST.md`) and the decision
log (D-30) are the three sources.

## 📄 The documentation programme (D-31)

D-31 sets exact targets: `fusion/README.md` at 2,048 lines, `code/README.md` at 4,096 lines and
`transformers/README.md` at 6,144 lines. The targets are exact because the operator asked for
exact, and because an approximate target is impossible to verify. The visual reference is the
OriginRouter README: centred header, SVG logo, one-line pitch, emoji navigation, shields.io
badges, rules, tables and short snippets. Code snippets stay average and minimal.

**The 2026-11-14 hand-authoring round.** The operator found that the generated READMEs repeated
the same filler lines up to 177 times (measured: the same line appears 177× in
`transformers/README.md`, 103× in `code/README.md`, 27× in fusion). The operator's round
instruction: rebuild all three from scratch, hand-written, zero repetition, professional journal
structure with a table of contents, keep the exact counts. That instruction is recorded here as
the trace for the new files; the generator pipeline remains available for verification but no
longer emits the README face.

Every count in these documents is checked against the live tree. The three READMEs are the front
door to the 512-page publication; they share the same facts and the same tone. The documentation
is part of the product, not a side quest: a capability that cannot be explained is not finished.

## 📦 The publication package

The `publication/` folder is the single home for the publishable artefacts. It carries the
512-page report in PDF and DOCX, the whitepaper, the theorem note, the arXiv submission package
and the publication architecture.

| Artefact class | Standing (2026-12-29 audit) |
|---|---|
| Long-form report (PDF/DOCX programme) | Programme goal in the plan record (R-17 / D-31 family). Build trees, logs and TeX sources are excluded from the documentation sets by operator ruling; page counts are quoted only from a live verification run, never carried over from dated prose |
| Whitepaper | Programme artefact; content state belongs to the plan record |
| Theorem note | Theorems are documented as mathematics in `docs/research-and-theorems/README.md`; typesetting artefacts are excluded |
| Submission package | Programme artefact of the plan record; not a documentation-set deliverable |

Historical note (era 2026-11-14, preserved as record): the dated
snapshot then described a 266-page PDF against a 512-page target
with DOCX not yet built. Those numbers describe that run only and
must not be quoted as current state. The current stance is in
`docs/publication/README.md`.

## 🔗 Git and submodule protocol

The submodules are registered in `.git/config` and their Git directories live under
`.git/modules/`. Both track `main`; `.gitmodules` is the source of truth for branch names.

A component commit is made in the component first, then pushed, then pinned in the superproject.
The superproject commit records the two new pins and the documentation change in the same commit
when they belong together. The pin is a full commit hash; a tag or a branch name is not a pin.
Backups are not tracked. Git already carries history; a `.bak-*` file is noise in the index.
The archive is tracked because it is evidence; scratch trees are ignored because they are
regenerable. The protocol is checked after a clone with `git submodule status`; a leading `-`
means the submodule is not initialized.

## 🛡️ The security audit programme

The project plans ten security audits, not one. An audit is not a vibe check: it produces a
finding, a severity, a fix and a regression test. A finding that cannot be reproduced is
recorded as unreproduced, not as fixed.

| Audit | Scope | State |
|---|---|---|
| 1/10 | quant wire path (memcmp, legacy alias parser, writer assert-validity) | **DONE** — 23/0 regression |
| 2/10 | MX quarantine enforcement (no MX id sneaks into the wire path) | open (T5.3) |
| 3/10 | generation paths (the V20 JIT-emitted C++ bounds class) | open (T6.4) |
| 4–10/10 | Inferno memory safety, dead code, bench honesty, import paths, install-test header, label reads | open (T8.2) |

Audit 1 (2026-11-13) fixed: truncated-header overread in `QuantIDXReader` (per-magic size gates
30/23 + header-bounds guard), writer assert-validity (`write_block` + `write_format_table`
throw on invalid/retired ids), and the MoE format-table label bug (`moe_model.cpp:414` wrote a
`Q_8` label over raw FP32 → now writes `Q_32`). The SolIDX 6-vs-7 memcmp was correct at the
time and was later retired by D-30 entirely.

A wire-format change is treated as a security change because old checkpoints must remain
readable or be explicitly rejected. A benchmark claim is treated as a security claim because a
false number can mislead a user into a bad deployment. Bench honesty (D-14) is a security
property, not a style preference.

## 🛣️ Phase-by-phase roadmap

The roadmap is the TODO-TREE in narrative form. The order is deliberate:

1. **T14 hygiene** — submodule registration, branch names, backup untracking, WIP commits, pins,
   documentation drift — done through T14.7 (2026-11-14).
2. **T10 READMEs** — live counts refreshed 2026-12-06 (see Current state below).
3. **T13 publication** — the 512-page PDF + DOCX book, next round.
4. **T1–T8 grind** — loop transformers, baseline, ladder, loop quant, mix quant, NCM/DSpine,
   EIN, Inferno — continues in parallel where it does not block.
5. **T11/T12** — archive mining and the PDF completeness audit, queued after the grind.
6. **T15** — verification and telemetry, runs throughout.

### The grind digest (T1..T15, state as verified 2026-11-14)

| Task | Scope | State |
|---|---|---|
| T1 · Loop Transformers | research close-out: G/S design note done (§5c.6, 8 G + 6 S statements) | T1.1 done; T1.2–T1.6 open |
| T2 · Traditional Transformers | §5d market-scan refresh + baseline bench spec | open |
| T3 · Track A ladder | quality floor rulings, wire-magic, GPU KAT entry, audits | T3.2/T3.3/T3.5 done; rest open |
| T4 · Loop Quantization | LoopQ/LoopQuant feasibility at 1.5 BPW → Track B spec | open (world-first target) |
| T5 · Mix Quantization | mixed-format literature + MX ruling (D-13) | open |
| T6 · DSpine × NCM | NCM full read (F.1.1 + I) + merger design | T6.3 (V20 fix) done; rest open |
| T7 · EIN | scope + stack choice + bench wiring | open |
| T8 · Inferno breakdown | file-by-file kernel + training-engine audit, audits 4–10 | open |
| T9 · Cross-cutting | dashboard every step, 7 verifiers green, ledger tags | runs throughout |
| T10 · READMEs | living counts re-read from live sources; every statement regenerated from current truth | refreshed in the 2026-12-29 audit (156 formats; registered set per CMake; plan-record references resolved via `docs/` summaries) |
| T11 · Archive mining | inventory + mine every deleted doc into the plan record (presence-checked) | open (D-26 pattern) |
| T12 · PDF completeness | every PDF ever in `transformers/` history | open |
| T13 · Long-form package | PDF + DOCX programme under the plan record | pending programme work; build material excluded from doc sets by ruling |
| T16 · VL-JEPA integration (new) | Embedding-space prediction programme, arXiv:2512.10942 | research recorded (`docs/research-and-theorems/vl-jepa-arxiv-2512-10942.md`); implementation later, gated Phase 0-6; zero JEPA code in engine sources at audit |
| T14 · Repo hygiene | submodules, branches, backups, pins, doc drift | T14.1–T14.7 done |
| T15 · Doc verification | wc/pdfinfo proofs, manifests, verifiers green | T15.1, T15.4 done; T15.2/T15.3 open |

### Completed-work evidence worth naming

- T1.1 — the G/S design note is written as master plan §5c.6: eight G-statements and six
  S-statements, every fork tagged to its ledger id, abstracts fetched live on 2026-11-13.
- T3.2 — the wire-magic ruling (D-30): accept/reject split proven by Test 8 (28 tests, 0
  failures).
- T3.5 — security audit 1/10 (quant wire path): three fixes, regression 23/0 pass.
- T6.3 — the V20 fix: `code_gen.cpp:236` heap buffer replaces a 2048-token stack overflow;
  loud boundary gate; 12 regression rows.
- T14.7 — the 2026-11-14 documentation drift sweep: nine docs fixed, every fix carrying
  command + output + file:line; gate 13/13 after the edits.

A roadmap item is a commitment to evidence, not a promise of a date. The roadmap is revised when
a decision changes the shape of the work; the revision is recorded, not silently applied. The
roadmap ends when the superproject is complete, not when a single component ships.

## 📊 Current state (2026-11-14)

| Fact | Command | Result |
|---|---|---|
| Consistency gate | `node code/scripts/rebrand/check-consistency.mjs` | Re-run per checkout; healthy output is all checks passing |
| Live format count | `grep FORMAT_COUNT transformers/include/quant/types.h` | 156 at the 2026-12-29 audit |
| Registered tests | `ctest --test-dir <build> -N` after configuring | Registered set counted on the configured tree |
| Submodule pins | `git submodule status` | Live pins (see `.gitmodules`) |
| Doc drift sweep | Plan-record log where present | Dated evidence recorded per sweep |
| README round | this file | Living counts re-read 2026-12-29; dated sections keep era labels |

### Verification instruments (current)

Verification today runs from checked-in commands, not from any
absent scratch tree: the engine build and registered tests
(`ctest` on a configured tree, set defined by
`transformers/tests/CMakeLists.txt`), the launcher consistency
gate (`node code/scripts/rebrand/check-consistency.mjs`, 13-check
family), and live header/listing reads for every count. Plan-record
verifiers from earlier eras are recorded history; where that record
is present in a checkout its dashboard reflects them, and a red
gate is visible, never averaged away. A test is never weakened to
make a gate green: if the test is wrong, the test is fixed with
evidence. Presence rules: `docs/telemetry-and-planning/README.md`.

### The ledger and gate digest

| Ledger row / gate | Meaning |
|---|---|
| 117-row source coverage map (§10X) | every plan claim maps to a source file:line |
| 13 audit gaps (GAP-1..GAP-13) | gaps between plan sections, each with a fix path |
| KAT inventory (§2.1b.1) | known-answer tests per subsystem, incl. the 5th attention site |
| 156 line-anchors | line-level anchors into the engine sources |
| 7-tree audit (§10Y) | gle, inferno, scripts, tests, codeix surface, benches, payload trees |
| OC-G-1..OC-G-6 | Operation Clean's quant rules (see the decision digest) |
| V20 / V22 / V28 / V29 | codegen bounds / ternary wire / telemetry loss / production sweep |
| GAP-11 | §9b.1's stale text — fixed in the 2026-11-10 re-base |
| OC-G-5 | zero BPW violations project-wide (27 gaps rewired, not renamed) |

### The defect register digest

DEFECTS.md is the master defect list ("not one item may be left without being fixed"):

| Cluster | Contents |
|---|---|
| A. Review findings | 57 findings (4 critical, 18 high, 28 medium, 7 low); verification resumed |
| code-vs-claim | format_bpw() = wire-truth — audit 0 violations — FIXED |
| H. CF plan R4-R6 | the new CodeFusion tree review rows |
| T3.5 audit 1 | quant wire path — FIXED (23/0 regression) |
| T6.3 V20 | code generator bounds — FIXED (12 regression rows) |
| B/C/E ranges | quant overhaul tasks S/L/T/Q/Z/V1 — the Operation Clean task DAG |

The register's discipline: every open item stays open until fixed with evidence; every fixed
item carries its regression; nothing silently closes. The publication reports the audit state
honestly — including the audits that are still open.

## 🗂️ Catalogs & Inventories

### The knowledge-base line inventory (historical snapshot, 2026-11-29)

Dated snapshot of that era's plan-record tree, preserved as a
record. Paths below name that era's plan-record homes; presence
in any current checkout is verified per `docs/telemetry-and-planning/`,
and summaries of this material live under `docs/` in this
repository.

| Document (era home) | Lines then |
|---|---|
| Blueprint record | 93 |
| Draft record | 677 |
| Plan record | 194 |
| Research index record | 241 |
| Decision log record | 749 |
| Ladder record | 240 |
| Operation-clean plan record | 184 |
| Working-tree record | 55 |
| Review master plan record | 267 |
| Defect register record | 167 |
| CF research record | 511 |
| Final report record | 315 |
| Review progress record | 104 |
| Qoder wiki RE record | 192 |
| Grind tree record | 458 |
| Dashboard record | 99 |
| Session plan record | 371 |
| Master plan record | 3,180 |
| Review retry queue record | 122 |
| Inferno spec record | 124 |

The archive carries the deleted-doc port (288 files, ~10.6 MB) — excluded from the inventory on
purpose: it is a frozen port, not a living document. The scratch trees are excluded because
they are regenerable. A count that changes without a log line is a defect: the decision log
records which round touched which document, and the dashboard diffs two states to expose silent
growth.

### The session plans catalog

| Record | What it recorded |
|---|---|
| `cuddly-yawning-lamport.md` | the quant session plan — superseded by `review-tracking/MASTER_PLAN.md` |
| `pasted-content-id-43ed-….md` | the architecture master plan (3,180 lines) — the long-form plan |
| `cuddly-yawning-lamport-agent-*.md` | six dated agent-session records of the quant plan loop |
| `fusion-full-review-retry-queue.md` | the review retry queue after provider 429s |
| `transformers-fusion-spec-inferno-….md` | the Inferno spec draft |
| `.draft/deep-research-report.md` | the deep-research draft |

Session records are never edited to look current; where a fact moved, a dated note is appended
(D-29/D-24 convention) — the record stays, the correction is dated.

### The publication artefacts inventory (historical snapshot, 2026-11-14)

The dated table below describes that era's build tree only. By
current ruling, PDF-build logs, TeX sources, sidecars, and
generated renders are excluded from the documentation sets; the
live stance is `docs/publication/README.md`.

| Path (historical) | What it was then |
|---|---|
| `publication/build/*.py` | Generator scripts of that era |
| `publication/build/Fusion-Report-512.pdf` | Report artefact of that run (266 pages then) |
| TeX sidecars and generated LaTeX source | Build outputs of that era |
| `publication/report/arxiv.json` | arXiv metadata of that era |
| Proof renders and build logs | Build outputs of that era |

Next-round statements from that era are superseded by the
current exclusion ruling and the plan-record programme state.

### The plan-record knowledge-base catalog (presence-checked)

These records live in the plan record named by `AGENTS.md`. In
checkouts where that tree is absent, the same record set is held
in the operator snapshot (`_archive/_draft/`); summaries in this
repository live under `docs/` (`docs/decisions-and-rules/`,
`docs/telemetry-and-planning/`, `docs/research-and-theorems/`).

| Document (plan-record home) | Job |
|---|---|
| Blueprint record | the architecture blueprint the master plan implements |
| Draft record | the working draft that led to the master plan |
| Plan record | the Fusion master-plan completion loop |
| Research index record | research items with audit protocol (R-01 onward; snapshot headings through R-18) |
| Decision log record | the constitution (snapshot headings D-01..D-65; living log extends beyond) |
| Ladder contract record | the ladder contract (live count in `types.h`: 156) |
| Operation Clean plan record | the task DAG |
| Working-tree record | the disposition audit |
| Review master plan record | G-rules, ladder, Track B |
| Defect register record | the defect register |
| CF research record | the launcher research document |
| Final report record | the review's final report with dated naming notes |
| Review progress record | the review progress log with D-24/D-29 path notes |
| Qoder wiki RE record | the Qoder RepoWiki RE record |
| Grind queue record | the ordered task queue (presence-checked; summarized in `docs/telemetry-and-planning/README.md`) |
| Dashboard record | the generated live instrument (presence-checked) |

## 🧩 Catalogs & Inventories (continued)

### The engine test suite catalog (registered set per `tests/CMakeLists.txt`; historical snapshot verified 2026-12-06)

| Test | What it guards |
|---|---|
| test_agi / agi_flywheel / agi_safety | the AGI layer: flywheel, safety interlocks |
| test_all | the aggregate runner |
| test_autograd | autodiff graph correctness |
| test_backends_realonly | real-hardware-only backend paths |
| test_bench | bench harness integrity (D-14 bench honesty) |
| test_block_codec | GEMM kernels (the mis-named test — D-20 trap, documented) |
| test_code_gen | the code generator incl. the V20 bounds regressions |
| test_continual_anticollapse | continual learning anti-collapse |
| test_cuda_backend | CUDA backend paths |
| test_data_trust | data trust scoring |
| test_debug | debug surface |
| test_expert_parallel / expert_prefetch | MoE expert parallelism and prefetch |
| test_fine_tuning | native fine-tuning in Quant format |
| test_format / format_audit | format parsing + audit |
| test_format_registry_complete | registry completeness (singles floor; D-20) |
| test_fp32_gather_quality | FP32 gather quality proofs |
| test_fuzz_codec | codec fuzzing (the claimed+1-byte allowance — D-20) |
| test_gle_telemetry | GLE telemetry |
| test_gpu / gpu_capability | GPU capability contract (G-2 fail-loud) |
| test_gradient_check | numerical gradient checks |
| test_grp_quality_proof | GRP quality proofs |
| test_grpo | GRPO training path |
| test_guard_probes | guard probes |
| test_hotswap_compact | hotswap + compaction |
| test_hybrid_* (4) | hybrid model/scheduler/moe/expert paths |
| test_inference_batch / inference_opt | batching + inference optimization |
| test_kernel / test_math / test_simd_math | kernel, math and SIMD parity |
| test_kv_cache_quant4 | the real tested Q4KV cache |
| test_mix_components / mixed_precision_proof | mix format components + proofs |
| test_model / test_transformer | model layer + transformer |
| test_moe_crash_repro / moe_training | MoE crash repro + training |
| test_multimodal / multimodal_encoders | multimodal encoders |
| test_native_quant / native_quant_moe / native_weight | the NativeFormat trainer id-space (D-20) |
| test_ops | ops surface |
| test_optimizer | optimizer |
| test_platform_packs | platform packs |
| test_production / server_contract | production + server contract |
| test_protected | the conformance surface (softmax parity etc.) |
| test_quant_convergence / quant_engines / quant_mix | quant engines + mix allocations |
| test_rll_e2e / rollout_worker | RLL end-to-end + rollouts |
| test_sampler | sampler |
| test_sha256_corrupt | the wire reader regressions (23/0 after audit 1) |
| test_ste_codebook | STE codebook training |
| test_tensor | tensor core |
| test_tokenizer | tokenizer |
| test_trainer / trainer_core / trainer_engine / trainer_moe_multimodal | trainer suite |
| test_training / training_features | training pipeline |
| test_unified_trainer | unified trainer |
| test_wave6_model_feats / wave7_missing | wave feature gates |

### The engine tools catalog (verified 2026-11-14, ls tools/)

| Tool | Job |
|---|---|
| bench.cpp / bench_speed.cpp | benchmark entry points (D-14: measured, never hardcoded) |
| convert.cpp | HuggingFace → Quant conversion |
| evaluate.cpp | evaluation harness |
| finetune.cpp | native fine-tuning in Quant format |
| format_list.cpp | format registry listing |
| generate_comparison_visuals.cpp | comparison visuals |
| gle_report.cpp | GLE reporting |
| infer.cpp | inference entry point |
| info.cpp | model/quant file inspector |
| probe_mi_extraction.cpp | MI extraction probe |
| quant_server.cpp / serve.cpp | serving |
| quantize.cpp | quantization entry point |
| train.cpp / train_64m.cpp | training entry points |
| *.ps1 (sign, wdac, run_tests) | Windows signing, WDAC policy, test runners |

### The engine source tree (verified 2026-11-14, ls src/)

| Dir | Contents |
|---|---|
| `src/adapters/` | import bridges, qwen35 engine, tools |
| `src/agi/` | the AGI layer |
| `src/backend/` | GPU compute (D3D12, OpenCL, igpu zero-copy) |
| `src/codec/` | block_codec, quant_format, codebook, scale fitting |
| `src/core/` | core plumbing (incl. telemetry.cpp — V28's site) |
| `src/gle/` | the GLE tree (2 files, 406 lines — audited clean) |
| `src/inference/` | generator, paging |
| `src/kernel/` | SIMD kernels (txn_delta, attention, matmul) |
| `src/math/` | math library |
| `src/model/` | transformer, kv_cache, attention, additive_delta_attention |
| `src/multimodal/` | multimodal encoders |
| `src/server/` | production_core serving |
| `src/tokenizer/` | tokenizer |
| `src/trainer/` | trainer core paths |

### The seats catalog (registry + BRAND.md facts)

| Seat | Alias | Folder | Status | Contents |
|---|---|---|---|---|
| Ingot | Max | `windows/ingot` | present | ZCode (Zhipu) source monorepo, package `code-fusion` 3.17.0; 160,239 files (3.9 GB) |
| Onyx | Studio | `windows/onyx` | present | VS Code OSS 1.147.0 source at SOURCE/vscode-main (21,224 files / 392 MB); RE'd Qoder build retired; exe = Onyx.exe |
| Codeix | Pro | `windows/codeix` | present | OpenAI Codex MSIX ui-old 26.707.3748.0 + ui-new 26.1021.3705.0; browser = Chromix |
| GSX-CLI | # (retired) | `windows/gsx-cli` | present | opencode workspace — package `opencode`; MiMoCode source (Xiaomi); 2,060 files |
| Zingma | Lite | `windows/zingma` | present | Qoder 1.18.0 native Quest/agents window (upstream codename Lingma); SOURCE/ raw + beautified, 66 files / 125 MB |
| Sonar | Plus | `windows/sonar` | empty | seat for the reverse-engineered DeepSeek Harness (DSH) |
| Zenix | Ultra | `windows/zenix` | present | native Claude Desktop 5.1231.2 — SOURCE/ with app.asar + ion-dist.asar + claude-vm VHDX; 11,874 files / 940 MB |

Roles are not assigned (BRAND.md): no part is labelled main/editor/browser; **Ingot is not the
main part**. Provenance is a fact, not a name. The launcher owns no logic — it reads
`arch/windows.json`; only Ingot (`pnpm dev:desktop`) and Onyx (`Onyx.exe`) have a startable
entry, and the script says so for the rest.

### The payloads summary

`payloads/skills` carries 79 skill directories (49 original + 29 `ds-*` + hallmark) with a
659-line per-file manifest (`manifest.jsonl`, full sha256 per file) and `ADDED-SKILLS.md` as
the provenance table. `payloads/extras` carries 4 source archives (ai-website-cloner-template,
anthropic-fonts, deepseek-stack, hallmark) with their own manifest. `payloads/agents`,
`payloads/bundled` and `payloads/plugins` are intentionally empty seats whose manifests say so,
so a checkout never looks broken. The full 79-skill table lives in `code/README.md`.

## 🪜 The ladder detail (the 138-format contract)

### The GRP rewire map

| Format | wire BPW (pre-overhaul) | target | Layout change |
|---|---|---|---|
| `Q_G_2` | 2.625 | **2.00** | cut pad + budget literal (`:2596`, `:3044`, `:865`) |
| `Q_G_3` | 3.500 | **3.00** | same pattern |
| `Q_G_4` | 4.500 | **4.00** | same pattern |
| `Q_G_6` | 6.5625 | **6.00** | the quant_6k path (`:1149`) |
| `Q_G_8` | 8.500 | **8.00** | same pattern incl. stale `8.0f` at `:2833` |
| `Q_G_12` | 12.500 | **12.00** | same, pad `:2865-2867` |
| `Q_G_16` | 16.500 | **16.00** | grp16 sizing table `:865` |
| `Q_G_24` | 24.500 | **24.00** | same pattern |

### The GRP tier table (takes M/H; K_L retires)

| Old ids (retired) | New meaning |
|---|---|
| `Q_G_B_K_L` (+0.4375 or +0.5625 wire) | **retired**, id hole |
| `Q_G_B_K_M` | M tier = B + 0.25 exact |
| `Q_G_B_K_H` | H tier = B + 0.50 exact (absorbs old half twins at the same BPW) |

### The retire list (36 id holes - format_is_valid() = false; decode maps via L4)

| Range | Old family | Reason |
|---|---|---|
| 10, 13, 16, 19, 22, 25, 28, 31, 34 | plain `Q_B_K_L` | L tier lives in the base id |
| 46, 49, 52, 55, 58, 61, 64, 67, 70 | `Q_G_B_K_L` | same |
| 73-81 | plain halves `Q_B_5` | folded into `Q_B_K_H` tiers |
| 82-90 | GRP halves `Q_G_B_5` | folded into `Q_G_B_K_H` tiers |

### Family notes

- **Q_1 family:** L = `Q_1` = binary slot-sign, exact 1.00; M = 1.25 exact; H = `Q_1_K_H` =
  pure ternary, exact 1.50 (the counting argument in the mathematics section).
- **GRP bases:** `Q_G_x` at `B.00` is the plain base layout under a GRP name (D-22a budget
  proof); genuine grouping lives in the M/H tiers.
- **MX:** all 14 MX ids keep, quarantine-marked; `Q_G_MX_3_5` rewires 3.78125 to 3.50.
- **Q_32:** float ceiling, no tiers - lossless is lossless.
- **ID strategy:** ids kept in place, 36 holes retire, no renumber (D-08 persistence rule).

## 🗣️ The decision traces (English renderings)

The traces below are English renderings of the operator's recorded
wording, so the intent survives in this document's language. The
distilled rules are in the decision digest.

- **D-01:** "Q_1 keeps the old standalone L duplicate retired; the base is L at exact 1.0 BPW,
  M at exact 1.25 BPW, H at 1.50 — the same rule in every family: L is the base (.0), M is
  +.25 and H is +.50, exact."
- **D-02:** "Q_1 stays binary, and Q_1_5, which we will call Q_1_K_H or similar, is pure
  ternary at exactly that BPW."
- **D-03:** "Rename QG2 to Q_G_2 and bring the BPW down to the name; a formerly-known-as
  comment in code is acceptable."
- **D-05:** "Apart from macros and environment variables, 'QUANT' in full upper case must not
  appear in any file; 'Quant' belongs in all code and everywhere else, documentation included."
- **D-07:** "Not one dead-code helper or stub may survive, except the few stubs unavoidably
  kept and excluded, such as the 18 backends that are not available for optimization."
- **D-15:** "You decide this yourself; set the priorities in your own order."
- **D-16:** "Take one item, complete it to 100 percent at its best level like the strictest
  worker in the world, then take the next — one by one until everything is 100 percent complete."
- **D-17:** "We implement the plan only after the workflow reaches 100 percent" / "When the
  plan is complete, wait for the workflow."
- **D-19:** "There must be no lapse" — the most-strict-worker standard, evidence not claims.
- **D-24:** "I have also renamed code-fusion/ to code/ and transformers-fusion/ to
  transformers/."
- **D-26:** "Idea: copy all of that archive source here. Keep InNova.png deleted. Bring every
  deleted file here; nothing may be overridden. It is all only for reference, so take it."
- **D-27:** "Anyone seeing this project thinks its main target is 1.5 BPW. The main goal is
  the whole Superproject. The side goal is maximum at exactly 1.0 BPW, not 1.5 BPW — everything."
  / "To this day nobody has implemented Loop Quantization for any model."
- **D-28:** "Everywhere in fusion/ that Trans'F'ormers-Fusion is written, make the 'f' lower
  case — everywhere, from docs to code, wherever it appears: all of it."
- **D-31:** "The CodeFusion README will be 4096 lines, the Transformers-Fusion README 6144
  lines, and the Fusion README 2048 lines, exact. When I say exact, I mean exact."

The traces are evidence, not style: a later reader can check the distilled rule against the
operator's own words. Where a trace is dated, the date anchors it; where a supersession exists,
the superseding decision names it.

## ✅ Verification & reproduction

Every number in this README is reproducible. The table maps each claim to its command:

| Claim | Command | Expected |
|---|---|---|
| Live format counts | `grep -E "FORMAT_COUNT|FORMAT_ID_SLOTS" transformers/include/quant/types.h` | Live header values (156 formats at the 2026-12-18 audit) |
| Registered tests | `ctest --test-dir <build> -N` after configuring | Registered set counted on the configured tree |
| Submodule pins | `git submodule status` | recorded pins (see `.gitmodules`) |
| Consistency gate | `node code/scripts/rebrand/check-consistency.mjs` | 13/13 passed |
| Ternary wire | gate V22 in the engine tests | 1.50 exact |
| Report PDF | Plan-record verification run (build artefacts excluded from doc sets) | Dated run values only; never carried in prose |
| DOCX | Plan-record programme state | Programme item; see `docs/publication/README.md` |
| Knowledge-base sizes | `wc -l` on the plan-record tree where present | Dated catalog snapshot above (2026-11-29 era) |
| Decision count | `grep -c "^## D-"` on the plan-record decision log where present | Snapshot headings D-01..D-65; living log extends beyond |
| Research count | `grep -c "^### R-"` on the plan-record research index where present | R-01 onward (snapshot through R-18) |
| Defect clusters | Head of the plan-record defect register where present | Cluster counts as recorded there |
| Dashboard | Plan-record generator where present (presence-checked) | Writes the dashboard record |
| Verifiers | Plan-record verifier family where present | Exit codes recorded; red stays visible |

Reproduction is the difference between a claim and a fact. A count that cannot be reproduced is
not printed; a gate that cannot be run is not cited; a pin that cannot be resolved is not a pin.
The colophon carries the round's authoring facts; the dashboard carries the live state.

## 🌱 The grind sub-item digest

T1-T8 carry the engineering grind. The sub-items below are the queue; the TODO-TREE carries the
live checkboxes.

| Sub | What it is |
|---|---|
| T1.1 | G/S design note as master plan 5c.6 — eight G + six S statements, forks tagged to ledger ids — DONE |
| T1.2 | loop-exit policy decision — evidence note, then operator ruling |
| T1.3 | S/G depth-axis variant pick |
| T1.4 | loop-muP x1/N scaling, T=2 fixed-depth baseline, exit-distribution assert, curriculum pick, inactive-token skip |
| T1.5 | U-curve on a weight-tied looped model — experiment design + run |
| T1.6 | stability above few-B params — literature + experiment design |
| T2.1 | 5d market-scan refresh (any 2026-11 papers missed) — browser pass |
| T2.2 | baseline bench spec: traditional vs looped head-to-head protocol |
| T3.1 | quality floor rulings: D-12 scale fitting, D-13 MX quarantine, D-14 bench honesty |
| T3.2 | wire-magic ruling (D-30) — DONE, Test 8: 28/0 |
| T3.3 | igpu_zero_copy 5th-attention-site KAT entry — DONE, verified 2026-11-13 |
| T3.4 | install_test duplicate header ruling (magic_size_=15 stale fixture vs fix) |
| T3.5 | security audit 1/10 quant wire path — DONE, 23/0 regression |
| T4.1 | LoopQ/LoopQuant at 1.5 BPW feasibility note (their numbers sit near 4 BPW) |
| T4.2 | loop-aware quant track spec (9b.2 Track B, written design) |
| T4.3 | shared-vs-separate weights ruling — sets the parameter count |
| T4.4 | KV-cache policy for T loops — naive vs shared-KV (15 to 4 sets) |
| T5.1 | mixed-format / bit-mixing quantization literature pass |
| T5.2 | MX family ruling (D-13 quarantine vs fix), informed by T5.1 |
| T5.3 | security audit 2/10 — MX quarantine enforcement |
| T6.1 | NCM full read — arXiv 2610.14162 Appendix F.1.1 + I |
| T6.2 | DSpine 3c spec x NCM 3b spec — merger design, one generation mechanism doc |
| T6.3 | V20 code-generator bounds — DONE 2026-11-13 (heap buffer, loud gate, 12 regressions) |
| T6.4 | security audit 3/10 — generation paths (V20 class: JIT-emitted C++ bounds) |
| T7.1 | EIN scope: per-unit importance/decay, thresholded activation, local plasticity |
| T7.2 | EIN stack choice ruling — which of the 3 parallel stacks |
| T7.3 | EIN bench wiring (CS-Bench / D&CC-Bench / MQC-Bench parity targets) |
| T8.1 | full Inferno kernel + training-engine breakdown (file-by-file, call graph) |
| T8.2 | security audits 4-10 across Inferno |
| T8.3 | gap review vs origin requirement — close every miss |

The grind method is the operator's own: "We will take one specific task, make its
sub-to-dos, and grind that one task so thoroughly that nothing is left behind". One item
to 100% before the next; dashboard after every step; every claim carries command + output +
file:line; never weaken a test.

## 🔍 The research audit protocol

The research index defines how an item becomes audit-ready. The protocol, per item:

1. **Scope** — what the item covers, one paragraph, no more.
2. **Source documents** — where the evidence lives (master plan sections, archive ports).
3. **Audit gates** — the checks a cold reader runs: coverage rows, anchors, arXiv re-resolve.
4. **Honest ceiling** — what the research does NOT prove; the boundary is written, not implied.
5. **Status** — audit-ready or open, with the date of the last live verification.

The six live-verified papers in the research foundation were verified through this protocol on
2026-11-14: abstract pages fetched in the in-app browser, claims transcribed to this README,
arXiv identifiers checked against the abstract page. The arxiv_recheck verifier re-resolves all
67 identifiers in the plan the same way.

### The research domains

| Domain | Items |
|---|---|
| Loop transformers | R-02, R-12 (Track B) |
| Traditional transformers | R-03 |
| Quantization (Track A) | R-04, R-11, R-13 |
| Generation mechanisms | R-01, R-14, R-15 |
| CodeFusion product research | R-05, R-06, R-07, R-08 |
| Repository recovery | R-09, R-10 |
| Engine deep-dive | R-16 |
| Publication | R-17, R-18 |


## 📖 Glossary

| Term | Meaning |
|---|---|
| BPW | bits per weight — the wire cost of storing one weight, name == wire (D-03) |
| Ladder | the 138-format quantization contract (LADDER.md) |
| L/M/H | base / +0.25 / +0.50 tier pattern inside every family (D-01) |
| GRP | grouped formats — group state lands in the M/H tiers (D-22a proof) |
| MX | microscaling formats — shared-exponent family, quarantined (D-13) |
| K-variant | the _K_M/_K_H tier ids that take the M/H tiers |
| Slot-sign | Q_1's binary packing: FP16 scale funds 16 slots, signs pack 2-to-a-byte |
| Ternary | -1/0/+1 values — Q_1_K_H at exact 1.50 BPW |
| Wire magic | the .idx header identity: Transformers-FusionIDX (22 B) + TransCenderIDX (15 B) |
| SolIDX | model-manifest-only magic — never an engine identity (D-30) |
| Seat | a component surface under windows/ with one registry entry |
| Alias | Lite/Plus/Pro/Studio/Max/Ultra — one alias per part |
| Chromix | the browser inside Codeix — not a separate part |
| DSH | the DeepSeek Harness — Sonar's payload lineage |
| Payloads | ten categories under `code/payloads/`; `skills/` listing past 120 entries (no total asserted); per-directory manifests |
| Grind tree | the ordered task queue in the plan record (presence-checked; summarized in `docs/telemetry-and-planning/README.md`) |
| Dashboard | the generated live instrument in the plan record (presence-checked) |
| Decision log | D-01..D-33, append-only, with operator traces |
| Research index | R-01..R-18 with the audit protocol |
| Defect register | DEFECTS.md — nothing silently open |
| Operation Clean | the quant overhaul effort (D-18) |
| Gauntlet | the bar-freeze verification programme for the Cender line |
| Ruler model | sol-4-flash — the 4B model the ladder is measured on |
| V20/V22/V28/V29 | named gates: codegen bounds, ternary wire, telemetry loss, production sweep |
| Gap | a GAP-n item in the plan's own audit — 13 gaps, each with a fix path |
| KAT | known-answer test — the per-subsystem inventory (2.1b.1) |
| LoopLM | a looped model: shared blocks applied T times |
| Feedback exposure | PTQ failure: the non-residual loop-entry adapter fails first (2609.30820) |
| Calibration blindness | PTQ failure: Hessian built from step-0 activations (2609.30820) |
| Context rot | accuracy collapse as n grows — solved by construction in Theorem 2 |
| Needle test | 100-page PDF, secret on page 47 — the Cender verification bar |
| FormatPlanner | the per-block format allocator (QUANT_MIX ~2.0 BPW band) |
| QUANT_MIX | the mixed format family — per-block format assignment |
| STE | straight-through estimator — the trainable codebook path |
| GLE | the gle/ tree — 2 files, 406 lines, audited clean |
| Inferno | the kernel + training engine under inferno/ |
| Archive | the plan-record archive — reference-only, never overridden (D-26) |
| Scratch trees | regenerable scratch areas — untracked by design |
| OC-G-n | Operation Clean's quant rules G-1..G-6 (decisions D-01..D-06) |
| pdfinfo | the page-count verifier for the publication artefacts |
| Word COM | the DOCX page-count verifier (python-docx build + COM count) |

## 🧠 Design philosophy

The project's philosophy is written in its rules, not its slogans. Six principles carry it:

1. **Exact or nothing.** A target that cannot be verified is not a target. Line counts, page
   counts, wire BPW, alias resolution — every quantity has an exact value and a checking
   command. "When I say exact, I mean exact."
2. **Evidence, not claims.** Every fix carries its command, its output and its file:line. What
   is hidden or faked is a defect by definition (D-19).
3. **The wire is sacred.** Checkpoints must decode forever or fail loudly — never silently
   reinterpret (D-08, D-30). A format rename never touches the wire without an operator ruling.
4. **One thing to 100%.** Serial grind, one task to completion before the next (D-16). The tree
   records where every item stands; nothing opens silently and nothing closes silently.
5. **The naming authority decides.** BRAND.md separates decided from not-decided. Roles are not
   assigned; aliases resolve to exactly one part; a repeated spelling is a documentation defect
   (D-29).
6. **Documentation is the product.** The three READMEs, the 512-page publication, the theorem
   note — deliverables with gates, not afterthoughts (D-31).

The philosophy explains the house style: why every section carries a table, why every count has
a command, why the operator's Hinglish quotes survive verbatim in the decision traces. A reader
who understands the philosophy can predict how the project will answer a new question: with a
definition, a measurement, and a dated record.

## 🚀 The launcher walkthrough

The launcher is the smallest honest surface of the product: it lists the nine folders, resolves
an alias to exactly one part, and starts the two that have an entry point. No product logic.
The walkthrough below follows `code/launcher/launch.ps1` line by line.

### The flow

```powershell
param([Parameter(Position = 0)][string]$Part)          # "onyx" or "studio"
$root = Split-Path -Parent $PSScriptRoot
$registry = Get-Content (Join-Path $root "arch\windows.json") -Raw | ConvertFrom-Json
```

1. **No argument → list.** The script prints the registry: codename, alias, folder, status,
   contents for all nine seats, then the ladder order and the retired seats.
2. **Codename path.** `launch.ps1 onyx` matches `$_.codename -ieq $Part` — case-insensitive.
3. **Alias path.** An unmatched argument resolves through `aliasResolve` in `windows.json`
   ("studio" → "Onyx"), and the script prints the resolution line.
4. **Start or report.** Ingot runs `pnpm dev:desktop` from its folder; Onyx starts `Onyx.exe`
   with its folder as working directory. Every other codename reports contents + status and
   exits 0.
5. **Fail loud.** An unknown part or alias prints the known list and exits 1; a missing exe
   prints the exact path that was not found and exits 1.

### The registry schema (arch/windows.json)

| Field | Meaning |
|---|---|
| `parts[].codename` | the part's identity — case-insensitive address |
| `parts[].alias` | one alias per part, or null for the retired seat |
| `parts[].folder` | windows/<codename> |
| `parts[].contents` | the verified contents string shown in the launcher list |
| `parts[].status` | present / empty |
| `naming.ladder` | Lite, Plus, Pro, Studio, Max, Ultra |
| `naming.retiredAliases` | Core (retired `#`) |
| `aliasResolve` | alias → codename, listed exactly once per spelling (D-29) |

`window.json` files are derived (one per seat, written by `scripts/rebrand/sync-window-json.mjs`);
hand-editing them is caught by the consistency gate. `layouts.json` maps each layout to its
codename; the merged window reads it to offer Lite..Ultra + GSX-CLI.

### The alias table (decided)

| Alias | Part | Why |
|---|---|---|
| **#** | GSX-CLI | terminal layer — the smallest surface; alias seat retired |
| **Lite** | Zingma | seat reserved below all, to be replaced by Qoder's native Quest window |
| **Plus** | Sonar | the reverse-engineered DeepSeek Harness (DSH) seat |
| **Pro** | Codeix | the Codex coding surface (its browser is Chromix) |
| **Studio** | Onyx | deep editor workspace |
| **Max** | Ingot | largest tree on disk (3.9 GB) — says size, not "main" |
| **Ultra** | Zenix | native Claude Desktop seat, outside the ladder |

Ladder order: Lite → Plus → Pro → Studio → Max → Ultra, lightest to heaviest. `Core` is
retired (`#`) and maps to no part. Chromix is not a part — it is the browser inside Codeix.

## ❓ FAQ

**Why 156 formats?**
Because the live enum says 156 today (`FORMAT_COUNT = 156`, `types.h`, progression
138 → 153 → 154 → 156 per the header comment) on the .0/.25/.50/.75 grid. The ladder grew
through recorded decisions (K-shift expansion, ladder-completeness spec, later additions),
appended after the existing id space with no renumbering; the §1.0 budget argument survives
as design note D-22a. Verify with
`grep FORMAT_COUNT transformers/include/quant/types.h` before quoting any total.

**Why is the GRP base "fake grouping"?**
It is not fake — it is honest: at `B.00` the budget proof (D-22a) shows zero bits remain for
group state, so `Q_G_x` at `B.00` IS the plain base layout. The name is true (name == wire ==
B.00); the documentation labels it a naming/API alias, never a distinct codec.

**Why quarantine MX instead of fixing?**
Because the measurement (−21..−37 dB vs industrial references) says the 2-iteration-LS tier
allocator is the problem, not the family. Fixing the allocator is a separate effort with its
own gate; the quarantine keeps the wire contracts intact while nothing claims dominance.

**Why is the archive read-only?**
Because it is evidence: a copy-once port of every deleted doc (D-26). An editable archive would
rewrite history; a read-only one lets a reader check what was claimed then.

**Why hand-author the READMEs?**
Because the generated ones repeated filler lines up to 177 times. The operator's instruction:
rebuild all three from scratch, zero repetition, journal structure. The counts stay exact.

**Why are the three READMEs different sizes?**
Because the three faces have different depth: fusion is the superproject map (2,048), code is
the launcher + nine seats (4,096), transformers is the engine (6,144). Same facts, different
depth per audience — the publication package is the long-form edition of the same facts.

**What exactly is Track B?**
The loop-aware quantization compute contract for the looped ruler model. Track A is the wire
contract for the dense model. The published looped-model PTQ numbers (LoopQ, LoopQuant) sit
near 4 BPW; the gap at 1.5 BPW on a looped model is the project's intersection thesis, and the
2609.30820 failure modes are the two obligations a Track-B design must satisfy.

**What is the ruler model?**
`sol-4-flash` — a 4B-parameter model trained by the project, at 1.5 BPW implemented / 1.0 BPW
goal, renamed through innova-x-1.1-4b → klawde-5-sol-4b → sol-5-flash-4b → sol-4-flash by
user ruling (2026-11-12).

**What happens to old checkpoints?**
They decode or fail loudly. Ids are kept in place; 36 retired holes become invalid ids remapped
by `legacy_format_id_remap()` with one log line per file; the reader accepts both engine
magics; a truncated header fails closed (Theorem 3).

**How do I run everything?**
```powershell
node code/scripts/rebrand/check-consistency.mjs    # launcher gate (all checks pass)
ctest --test-dir transformers/build-norm -C Release --output-on-failure
# Plan-record dashboard generation runs only in trees containing the plan record (presence-checked).
```

**What is the fastest way to get current?**
Read `docs/README.md`, then `docs/architecture/README.md`, then the owning component index
(context-recovery contract, regenerated). The dashboard record says what is live where present,
the grind record says what is next, the decision summary says what binds, and the research
summary says what is proven.

## 🔜 Publication programme (current stance)

The long-form publication remains plan-record programme work.
Current ruling, applied across all three documentation sets:
PDF-build logs, TeX sources, sidecars, and generated renders are
excluded from the documentation sets, and page counts are quoted
only from a live verification run in the quoting change. The
theorem content is documented as mathematics in
`docs/research-and-theorems/README.md`. Historical statements
about an exactly-512-page target describe that programme era;
the live stance is `docs/publication/README.md`.

## 📒 The fact ledger (regenerated 2026-12-29)

Every living row below is computed from the current tree or
resolved to an in-repository summary. Historical snapshot rows
from earlier eras are labeled with their date and are never
quoted as current state; plan-record documents are cited by
role with presence checked per checkout (see
`docs/telemetry-and-planning/README.md`).

### A. Document line counts (current method)

| Document | Lines (method) |
|---|---|
| This README (`README.md`) | Re-read live (`Get-Content` count) before quoting |
| Engine root README | Re-read live before quoting |
| Launcher root README | Re-read live before quoting |
| Plan-record documents | Dated snapshot preserved in the historical note below; re-count only in a tree containing them |

Historical snapshot (2026-11-14 era, preserved as record):
blueprint 93, draft 677, plan 194, research index 241, decision
log 749, ladder 240, operation-clean plan 184, working-tree 55,
review master plan 267, defects 167, CF research 511, final
report 315, review progress 104, wiki RE 192, grind tree 458,
dashboard 99, session plan 371, master plan 3,180, retry queue
122, Inferno spec 124. Those numbers describe that run only.

### B. Decision id index (parsed from DECISIONS.md)

| Id | Title |
|---|---|
| D-01 | Ladder pattern L/M/H (operator: 2026-10-22, "Info 5" + "Info 2") |
| D-02 | Q_1 = binary, Q_1_K_H = pure ternary (operator, 2026-10-22) |
| D-03 | Rewire direction (operator: "bring the BPW down") |
| D-04 | GRP naming normalization |
| D-05 | Casing: QUANT → Quant (operator, 2026-10-19) |
| D-06 | BPW granularity (operator) |
| D-07 | Zero dead code / zero stubs (operator, 2026-10-18) |
| D-08 | Persistence compatibility (design decision, agent-verified) |
| D-09 | M-tier encoder (design decision, pre-authorized) |
| D-10 | Ternary tail policy (design decision) |
| D-11 | K-variant honesty (design decision) |
| D-12 | Quality floor: scale fitting (design decision) |
| D-13 | MX quarantine (design decision, agent-verified) |
| D-14 | Bench honesty (design decision) |
| D-15 | Priorities (operator delegated) |
| D-16 | One task to 100% (operator) |
| D-17 | Execution gate (operator) |
| D-18 | Execution name (operator) |
| D-19 | Strictness (operator, general) |
| D-20 | Known-caught-at-test-time traps (from exploration) |
| D-21 | Operation Clean ≠ review findings only |
| D-22 | LADDER COUNT RESOLVED: **69 wins** (Fusion Smash, 2026-11-01) |
| D-23 | LIVE DEFECT found during D-22 verification (L4 is a data-corruption bug) |
| D-24 | Workspace rename: `code-fusion/` → `code/`, `transformers-fusion/` → `transforme |
| D-25 | Effort slider: DSH plugin belongs to Sonar; Zenix port parked (operator, 2026-11 |
| D-26 | _archive/ = reference-only port of every deleted doc (operator, 2026-11-12) |
| D-27 | Goal hierarchy + 1.0 BPW side goal + FP/INT research direction (operator, 2026-1 |
| D-28 | Product-name normalisation: `TransFormers-Fusion` -> `Transformers-Fusion` (oper |
| D-29 | Zenix-CC -> Zenix (CC suffix removed) + alias-registry duplicate cleanup (operat |
| D-30 | Wire-magic identity: engine `.idx` accepts `Transformers-FusionIDX` + `TransCend |
| D-31 | Exact documentation targets: 2048 / 4096 / 6144 LOC + a 512-page DOCX and PDF (o |

### C. Research id index (parsed from RESEARCH-INDEX.md)
| Id | Title |
|---|---|
| R-01 | Master plan loop, Steps 1-6 (Transformers-Fusion architecture plan) |
| R-02 | Loop Transformers research (§5d, §5e, §5c) |
| R-03 | Traditional Transformers baseline (§5d companion) |
| R-04 | Traditional Quantization / Track A - the 69-format ladder |
| R-05 | CodeFusion per-part research (64 sections - the product's research record) |
| R-06 | Reverse-engineering research (the 7 seats) |
| R-07 | Effort slider reverse-engineering (DSH plugin) |
| R-08 | Claude Code effort-slider archaeology |
| R-09 | Deleted-docs recovery (the 2026-10-07 purge) |
| R-10 | Workspace rename + superproject git recovery (2026-11-12) |
| R-11 | INT x FP programme (the operator's current research topic) - ACTIVE |
| R-12 | Loop Quantization (Track B) - never implemented anywhere |
| R-13 | Mix Quantization |
| R-14 | NCM - Next-Concept Modeling (arXiv 2610.14162) |
| R-15 | EIN (Enhanced Intelligence Neurons) |
| R-16 | Inferno (kernel + training engine) |
| R-17 | Publishable research report (PDF + DOCX, 512 pages) |
| R-18 | The three project READMEs (publishable depth) |

### D. Grind-tree checkbox index (parsed from TODO-TREE.md)
| Item | State |
|---|---|
| T1.1 | done |
| T1.2 | open |
| T1.3 | open |
| T1.4 | open |
| T1.5 | open |
| T1.6 | open |
| T2.1 | open |
| T2.2 | open |
| T3.1 | open |
| T3.2 | done |
| T3.3 | done |
| T3.4 | open |
| T3.5 | done |
| T4.1 | open |
| T4.2 | open |
| T4.3 | open |
| T4.4 | open |
| T5.1 | open |
| T5.2 | open |
| T5.3 | open |
| T6.1 | open |
| T6.2 | open |
| T6.3 | done |
| T6.4 | open |
| T7.1 | open |
| T7.2 | open |
| T7.3 | open |
| T8.1 | open |
| T8.2 | open |
| T8.3 | open |
| T9.1 | open |
| T9.2 | open |
| T9.3 | open |
| T9.4 | open |
| T10.1 | done |
| T10.2 | done |
| T10.3 | done |
| T10.4 | open |
| T10.5 | done |
| T10.6 | done |
| T10.7 | done |
| T11.1 | open |
| T11.2 | open |
| T11.3 | open |
| T12.1 | open |
| T12.2 | open |
| T12.3 | open |
| T12.4 | open |
| T13.1 | open |
| T13.2 | open |
| T14.1 | done |
| T14.2 | done |
| T14.3 | done |
| T14.4 | done |
| T14.5 | done |
| T14.6 | done |
| T14.7 | done |
| T15.1 | done |
| T15.2 | open |
| T15.3 | open |
| T15.4 | done |

### E. This README's section index (parsed from README.md)
| Section |
|---|
| 📋 Table of Contents |
| 🎯 Vision |
| 🔥 The Problem |
| 📦 What Fusion is |
| 🧭 The context-recovery contract |
| 🔬 Research foundation |
| 🏗️ Architecture |
| 📜 The Decision Log (D-01..D-33) |
| 🧮 The Mathematics |
| 🧪 Theorems and Proofs |
| 📄 The documentation programme (D-31) |
| 📦 The publication package |
| 🔗 Git and submodule protocol |
| 🛡️ The security audit programme |
| 🛣️ Phase-by-phase roadmap |
| 📊 Current state (2026-11-14) |
| 🗂️ Catalogs & Inventories |
| ⚠️ Honest flags |
| 🤝 Contributing |
| 📚 References |
| 📜 License |
| 📝 Changelog |
| 🧩 Catalogs & Inventories (continued) |
| 🪜 The ladder detail (the 138-format contract) |
| 🗣️ The decision traces (verbatim quotes) |
| ✅ Verification & reproduction |
| 🌱 The grind sub-item digest |
| 🔍 The research audit protocol |
| 📖 Glossary |
| 🧠 Design philosophy |
| 🚀 The launcher walkthrough |
| ❓ FAQ |
| 🔜 Next round (the publication) |
| 📝 Changelog (of this README) |

### F. Document integrity (current method)

Integrity for living documents is commit-addressed: every
file's current state is its pinned commit in this repository
(`git log`, `git submodule status`), not a pasted hash table.
Historical snapshot hashes from the 2026-11-14 era described
that tree only and are preserved in the plan record where
present; they are not quoted here as current identifiers.
Verify any document by resolving its commit in this repository
and reading the file at that commit.

### G. The component registry (parsed from arch/windows.json)
| Codename | Alias | Folder | Status |
|---|---|---|---|
| Ingot | Max | `windows/ingot` | present |
| Onyx | Studio | `windows/onyx` | present |
| Codeix | Pro | `windows/codeix` | present |
| GSX-CLI | (retired #) | `windows/gsx-cli` | present |
| Zingma | Lite | `windows/zingma` | present |
| Sonar | Plus | `windows/sonar` | empty |
| Zenix | Ultra | `windows/zenix` | present |

Registry notes (live): ladder = Lite, Plus, Pro, Studio, Max, Ultra; retired aliases = Core.

### H. Payloads live counts (computed from the tree)
| Fact | Value |
|---|---|
| skill directories | 954 |
| skill files (recursive) | 6,959 |
| extras zips | 7 |
| engine test files | 75 |
| engine src/ subdirectories | 14 (adapters, agi, backend, codec, core, gle, inference, kernel, math, model, multimodal, server, tokenizer, trainer) |

## 📒 The live fact ledger II (deep inventory)

Part II enumerates the trees the superproject owns, computed from the live filesystem on 2026-11-14.

### A. The publication tree (every file, live)
| Path | Bytes |
|---|---|
| `publication/build/Fusion-Report-512.aux` | 256,231 |
| `publication/build/Fusion-Report-512.log` | 664,498 |
| `publication/build/Fusion-Report-512.out` | 276,096 |
| `publication/build/Fusion-Report-512.pdf` | 2,377,621 |
| `publication/build/Fusion-Report-512.toc` | 167,821 |
| `publication/build/__pycache__/appendices.cpython-315.pyc` | 25,648 |
| `publication/build/__pycache__/book_appendix.cpython-315.pyc` | 28,006 |
| `publication/build/__pycache__/book_extra.cpython-315.pyc` | 43,925 |
| `publication/build/__pycache__/book_front.cpython-315.pyc` | 8,751 |
| `publication/build/__pycache__/book_sources.cpython-315.pyc` | 20,138 |
| `publication/build/__pycache__/booktex.cpython-315.pyc` | 32,755 |
| `publication/build/__pycache__/build_pdf.cpython-315.pyc` | 17,877 |
| `publication/build/__pycache__/corpus.cpython-315.pyc` | 17,821 |
| `publication/build/__pycache__/front.cpython-315.pyc` | 17,221 |
| `publication/build/__pycache__/md2tex.cpython-315.pyc` | 16,542 |
| `publication/build/__pycache__/method.cpython-315.pyc` | 14,101 |
| `publication/build/__pycache__/pubfacts.cpython-315.pyc` | 4,670 |
| `publication/build/__pycache__/theorem.cpython-315.pyc` | 14,406 |
| `publication/build/__pycache__/whitepaper.cpython-315.pyc` | 28,242 |
| `publication/build/appendices.py` | 22,944 |
| `publication/build/book.py` | 13,043 |
| `publication/build/book_appendix.py` | 21,529 |
| `publication/build/book_extra.py` | 39,329 |
| `publication/build/book_front.py` | 8,013 |
| `publication/build/book_sources.py` | 16,415 |
| `publication/build/booktex.py` | 18,749 |
| `publication/build/build_pdf.py` | 11,839 |
| `publication/build/corpus.py` | 8,850 |
| `publication/build/fetch_arxiv.py` | 5,590 |
| `publication/build/front.py` | 17,162 |
| `publication/build/md2tex.py` | 7,485 |
| `publication/build/method.py` | 13,643 |
| `publication/build/pubfacts.py` | 2,040 |
| `publication/build/theorem.py` | 15,670 |
| `publication/build/whitepaper.py` | 29,265 |
| `publication/report/Fusion-Report-512.tex` | 4,207,368 |
| `publication/report/arxiv.json` | 225,450 |
| `publication/report/build1.out` | 61,873 |
| `publication/report/p-17.png` | 19,588 |
| `publication/report/p-18.png` | 95,450 |
| `publication/report/p1-01.png` | 58,447 |
| `publication/report/q-18.png` | 106,923 |
| `publication/report/s-053.png` | 116,498 |
| `publication/report/s-054.png` | 28,007 |
| `publication/report/v100-100.png` | 64,447 |
| `publication/report/v250-250.png` | 83,545 |
| `publication/report/v405-405.png` | 88,020 |
| `publication/report/v434-434.png` | 79,629 |
| `publication/report/v473-473.png` | 40,345 |
| `publication/report/v507-507.png` | 39,112 |
| `publication/report/v53-053.png` | 85,760 |
| `publication/report/w100-100.png` | 58,536 |
| `publication/report/w473-473.png` | 43,558 |
| `publication/report/w507-507.png` | 42,728 |
| `publication/report/w53-053.png` | 86,368 |
| `publication/report/x507-507.png` | 32,896 |
| `publication/report/x510-510.png` | 30,136 |
| `publication/report/x53-053.png` | 85,566 |
| `publication/report/y434-434.png` | 53,997 |
| `publication/report/y449-449.png` | 44,432 |
| `publication/report/y462-462.png` | 51,365 |
| `publication/report/y507-507.png` | 33,958 |

### B. The engine's public headers (include/quant, live)
| Header | Lines |
|---|---|
| `transformers/include/quant/adapters.h` | 6 |
| `transformers/include/quant/agi.h` | 547 |
| `transformers/include/quant/agi_utils.h` | 75 |
| `transformers/include/quant/audio.h` | 107 |
| `transformers/include/quant/autograd.h` | 135 |
| `transformers/include/quant/autograd_functions.h` | 227 |
| `transformers/include/quant/backend.h` | 203 |
| `transformers/include/quant/block_codec.h` | 85 |
| `transformers/include/quant/bpe_tokenizer.h` | 231 |
| `transformers/include/quant/code_gen.h` | 188 |
| `transformers/include/quant/codebook.h` | 153 |
| `transformers/include/quant/constants.h` | 140 |
| `transformers/include/quant/continual_engine.h` | 315 |
| `transformers/include/quant/data_gen.h` | 131 |
| `transformers/include/quant/dataloader.h` | 146 |
| `transformers/include/quant/dataset.h` | 208 |
| `transformers/include/quant/ddp.h` | 95 |
| `transformers/include/quant/distributed.h` | 277 |
| `transformers/include/quant/embeddings.h` | 28 |
| `transformers/include/quant/eval.h` | 84 |
| `transformers/include/quant/expert_parallel.h` | 253 |
| `transformers/include/quant/expert_prefetch.h` | 153 |
| `transformers/include/quant/fine_tuning.h` | 296 |
| `transformers/include/quant/finetune.h` | 60 |
| `transformers/include/quant/flash_attention.h` | 29 |
| `transformers/include/quant/format_compat.h` | 70 |
| `transformers/include/quant/format_planner.h` | 80 |
| `transformers/include/quant/format_registry.h` | 246 |
| `transformers/include/quant/fsdp.h` | 278 |
| `transformers/include/quant/generator.h` | 120 |
| `transformers/include/quant/gpu_compute.h` | 189 |
| `transformers/include/quant/gpu_compute_cann.h` | 71 |
| `transformers/include/quant/gpu_compute_cuda.h` | 69 |
| `transformers/include/quant/gpu_compute_full.h` | 116 |
| `transformers/include/quant/gpu_compute_hexagon.h` | 49 |
| `transformers/include/quant/gpu_compute_hip.h` | 79 |
| `transformers/include/quant/gpu_compute_metal.h` | 52 |
| `transformers/include/quant/gpu_compute_musa.h` | 51 |
| `transformers/include/quant/gpu_compute_opencl.h` | 80 |
| `transformers/include/quant/gpu_compute_openvino.h` | 57 |
| `transformers/include/quant/gpu_compute_rpc.h` | 39 |
| `transformers/include/quant/gpu_compute_sycl.h` | 52 |
| `transformers/include/quant/gpu_compute_virtgpu.h` | 57 |
| `transformers/include/quant/gpu_compute_webgpu.h` | 57 |
| `transformers/include/quant/gpu_compute_zdnn.h` | 50 |
| `transformers/include/quant/gpu_compute_zendnn.h` | 38 |
| `transformers/include/quant/gpu_extras.h` | 93 |
| `transformers/include/quant/hf_streamer.h` | 81 |
| `transformers/include/quant/hpo_nas.h` | 241 |
| `transformers/include/quant/http_parse.h` | 71 |
| `transformers/include/quant/http_server.h` | 213 |
| `transformers/include/quant/hybrid_block.h` | 45 |
| `transformers/include/quant/hybrid_expert.h` | 32 |
| `transformers/include/quant/hybrid_moe_model.h` | 59 |
| `transformers/include/quant/hybrid_scheduler.h` | 20 |
| `transformers/include/quant/igpu_zero_copy.h` | 68 |
| `transformers/include/quant/image.h` | 41 |
| `transformers/include/quant/inference_opt.h` | 361 |
| `transformers/include/quant/inferno.h` | 226 |
| `transformers/include/quant/inferno_integration.h` | 300 |
| `transformers/include/quant/inferno_kernel.h` | 52 |
| `transformers/include/quant/int8_quant.h` | 30 |
| `transformers/include/quant/json_parser.h` | 101 |
| `transformers/include/quant/kernel.h` | 81 |
| `transformers/include/quant/kernel_production.h` | 86 |
| `transformers/include/quant/kv_cache.h` | 334 |
| `transformers/include/quant/kv_cache_quant4.h` | 85 |
| `transformers/include/quant/log_writer.h` | 38 |
| `transformers/include/quant/math.h` | 111 |
| `transformers/include/quant/math_avx512.h` | 50 |
| `transformers/include/quant/math_tiled.h` | 93 |
| `transformers/include/quant/memory.h` | 389 |
| `transformers/include/quant/meta_cognition.h` | 158 |
| `transformers/include/quant/metrics.h` | 129 |
| `transformers/include/quant/mmap_dataloader.h` | 165 |
| `transformers/include/quant/model.h` | 67 |
| `transformers/include/quant/moe_enhance.h` | 102 |
| `transformers/include/quant/moe_model.h` | 122 |
| `transformers/include/quant/moe_trainer.h` | 190 |
| `transformers/include/quant/moe_variants.h` | 730 |
| `transformers/include/quant/mommoe_block.h` | 306 |
| `transformers/include/quant/multi_agent.h` | 201 |
| `transformers/include/quant/multimodal.h` | 297 |
| `transformers/include/quant/multimodal_cross_attn.h` | 333 |
| `transformers/include/quant/native_quant_moe.h` | 78 |
| `transformers/include/quant/native_trainer.h` | 138 |
| `transformers/include/quant/native_weight.h` | 156 |
| `transformers/include/quant/ocr.h` | 51 |
| `transformers/include/quant/optimizer.h` | 261 |
| `transformers/include/quant/parquet_streamer.h` | 65 |
| `transformers/include/quant/pipeline.h` | 103 |
| `transformers/include/quant/production.h` | 364 |
| `transformers/include/quant/production_internal.h` | 6 |
| `transformers/include/quant/production_socket.h` | 58 |
| `transformers/include/quant/qat.h` | 215 |
| `transformers/include/quant/quant_engines.h` | 223 |
| `transformers/include/quant/quant_format.h` | 212 |
| `transformers/include/quant/qwen35_engine.h` | 92 |
| `transformers/include/quant/qwen35_tokenizer.h` | 56 |
| `transformers/include/quant/random.h` | 78 |
| `transformers/include/quant/reward.h` | 76 |
| `transformers/include/quant/rollout_worker.h` | 95 |
| `transformers/include/quant/sampler.h` | 76 |
| `transformers/include/quant/scheduler.h` | 216 |
| `transformers/include/quant/self_eval.h` | 144 |
| `transformers/include/quant/sha1.h` | 111 |
| `transformers/include/quant/simd_math.h` | 234 |
| `transformers/include/quant/socket_common.h` | 52 |
| `transformers/include/quant/speculative_decoder.h` | 188 |
| `transformers/include/quant/ste_quantizer.h` | 55 |
| `transformers/include/quant/telemetry.h` | 281 |
| `transformers/include/quant/tensor.h` | 114 |
| `transformers/include/quant/tensor_parallelism.h` | 195 |
| `transformers/include/quant/tensor_view.h` | 195 |
| `transformers/include/quant/test.h` | 72 |
| `transformers/include/quant/text.h` | 53 |
| `transformers/include/quant/thread_safety.h` | 280 |
| `transformers/include/quant/tokenizer.h` | 59 |
| `transformers/include/quant/trainer.h` | 597 |
| `transformers/include/quant/training_utils.h` | 223 |
| `transformers/include/quant/transformer.h` | 149 |
| `transformers/include/quant/types.h` | 467 |
| `transformers/include/quant/vector_quantizer.h` | 190 |
| `transformers/include/quant/version.h` | 8 |
| `transformers/include/quant/video.h` | 67 |
| `transformers/include/quant/vision.h` | 62 |
| `transformers/include/quant/vulkan_types.h` | 269 |
| `transformers/include/quant/world_model.h` | 177 |
| `transformers/include/quant/zero_offload.h` | 182 |
| `transformers/include/quant/zero_optimizer.h` | 440 |

### C. The engine src/ per-directory file counts (live)
| Directory | Files |
|---|---|
| `src/adapters` | 33 |
| `src/agi` | 9 |
| `src/backend` | 20 |
| `src/codec` | 15 |
| `src/core` | 13 |
| `src/gle` | 2 |
| `src/inference` | 9 |
| `src/kernel` | 11 |
| `src/math` | 6 |
| `src/model` | 22 |
| `src/multimodal` | 3 |
| `src/server` | 6 |
| `src/tokenizer` | 4 |
| `src/trainer` | 27 |

### D. The rebrand tooling catalog (live)
| Script | Bytes |
|---|---|
| `code/scripts/rebrand/check-consistency.mjs` | 4,337 |
| `code/scripts/rebrand/fix-sonar-dsh.mjs` | 994 |
| `code/scripts/rebrand/fix-zenix.mjs` | 1,674 |
| `code/scripts/rebrand/migrate-arch.mjs` | 2,718 |
| `code/scripts/rebrand/rename-parts-2.mjs` | 1,535 |
| `code/scripts/rebrand/rename-parts-3.mjs` | 1,461 |
| `code/scripts/rebrand/rename-parts.mjs` | 1,467 |
| `code/scripts/rebrand/sync-window-json.mjs` | 1,458 |

### E. The launcher cards (parsed from launcher/index.html)
| Title | Alias | Status |
|---|---|---|
| always available | windows/onyx/SOURCE/vscode-main | ready |
| layout picker inside | merge | ready |

### F. The archive top-level inventory (live)
| Entry | Type |
|---|---|
| CHANGELOG.md | file |
| MANIFEST.tsv | file |
| README.md | file |
| TRANSCRIPT.md | file |
| TransCender.png | file |
| bench | dir |
| bench_format_comparison.csv | file |
| docs | dir |
| engines | dir |
| include | dir |
| preprocessed.cpp | file |
| repo | dir |
| research | dir |
| scripts | dir |
| src | dir |
| tests | dir |
| tools | dir |

### G. The grind sub-item checkbox index (live)
| Sub-item | State |
|---|---|
| T1.1 | done |
| T1.2 | open |
| T1.3 | open |
| T1.4 | open |
| T1.5 | open |
| T1.6 | open |
| T2.1 | open |
| T2.2 | open |
| T3.1 | open |
| T3.2 | done |
| T3.3 | done |
| T3.4 | open |
| T3.5 | done |
| T4.1 | open |
| T4.2 | open |
| T4.3 | open |
| T4.4 | open |
| T5.1 | open |
| T5.2 | open |
| T5.3 | open |
| T6.1 | open |
| T6.2 | open |
| T6.3 | done |
| T6.4 | open |
| T7.1 | open |
| T7.2 | open |
| T7.3 | open |
| T8.1 | open |
| T8.2 | open |
| T8.3 | open |
| T9.1 | open |
| T9.2 | open |
| T9.3 | open |
| T9.4 | open |
| T10.1 | done |
| T10.2 | done |
| T10.3 | done |
| T10.4 | open |
| T10.5 | done |
| T10.6 | done |
| T10.7 | done |
| T11.1 | open |
| T11.2 | open |
| T11.3 | open |
| T12.1 | open |
| T12.2 | open |
| T12.3 | open |
| T12.4 | open |
| T13.1 | open |
| T13.2 | open |
| T14.1 | done |
| T14.2 | done |
| T14.3 | done |
| T14.4 | done |
| T14.5 | done |
| T14.6 | done |
| T14.7 | done |
| T15.1 | done |
| T15.2 | open |
| T15.3 | open |
| T15.4 | done |

## ⚠️ Honest flags

Honesty is a feature. These are the things this project refuses to hide:

- The long-form publication programme is **open programme work** under the plan record.
  Historical snapshots quoted 266 pages against a 512 target; those numbers describe their
  run only. Current documentation excludes publication build material by ruling, and page
  counts are quoted only from live verification runs.
- The ladder is **specified, not fully implemented** — Operation Clean tasks L1–L7 carry the
  state; the MX family is quarantined, not fixed (D-13).
- **17 valid formats silently decoded as Q_32** until D-23's fix — the defect is recorded, not
  buried.
- **One of ten security audits is complete.** Audits 2–10 are open, each with a scope and a
  queue position.
- Loop Quantization (Track B) **has never been implemented anywhere** — including here. The
  published numbers sit near 4 BPW; the 1.5-BPW intersection is unsolved.
- The generated READMEs repeated filler lines up to **177×** — the defect that triggered this
  hand-authoring round. The fix is measured, not claimed.
- The archive is a **frozen port**: reference-only, never overridden, and it does not relicense
  anything.
- The launcher's Onyx seat carries a **retired RE'd Qoder build**; the executable is `Onyx.exe`
  and the present content is VS Code OSS source. The historical documents say otherwise until
  their dated notes say they are superseded.

## 🤝 Contributing

A contribution should stay within project-authored launcher, registry and documentation files
until provenance is reviewed. The rules that protect a contributor:

1. Read the context-recovery contract first (dashboard → todo tree → decision log).
2. One task to 100% before starting another (D-16); every task's DoD includes evidence.
3. Never weaken a test to make a gate green; fix the test with evidence if it is wrong.
4. A claim in a document is a gate too: counts are checked before the document is written.
5. Every edit carries command + output + file:line — the D-19 strictness standard.

The `code` repository contains imported source trees, installers and payloads whose licences
are not automatically granted by the repository; `THIRD_PARTY_NOTICES.md` catalogs them and
names the issue URL for takedown requests (`origin-corps/code/issues`). The engine carries
its own licence file; read it before redistributing.

## 📚 References

### External (live-verified 2026-11-14)

1. **NCM: Next-Concept Modeling** — Kumbong, Khare, Mlauzi, Woen, Ding, Buchanan, Arora,
   Mirhoseini, Ré. arXiv 2610.14162 (submitted 9 Oct 2026). Coarse-to-fine text generation
   through a multiscale residual VQ-VAE and level-parallel generation.
2. **LoopQ: Quantization for Looped Language Models** — arXiv 2605.16343. Loop-aware PTQ:
   activation scaling, cross-loop state alignment, trajectory-aware calibration.
3. **LoopQuant** — arXiv 2610.16368. CLDC + ILPA + LCTC; W4A4 beats W4A8 on Ouro-2.6B.
4. **Quantizing Looped Transformers: Feedback Exposure and Calibration Blindness** — arXiv
   2609.30820. The two failure modes every Track-B design must answer.
5. **Microscaling Data Formats for Deep Learning** — arXiv 2310.10537. The MX family the
   project quarantined after measurement.
6. **Parallelizing Linear Transformers with the Delta Rule over Sequence Length (DeltaNet)** —
   arXiv 2406.06484. The delta-rule algorithm and the associative-recall result behind
   Theorem 2.

### Internal

7. Plan-record decision log — the constitution (snapshot headings D-01..D-65; living log
   extends beyond), summarized in `docs/decisions-and-rules/README.md`.
8. Plan-record ladder contract — live count in `types.h` (156), summarized in
   `docs/formats-and-ladder/README.md`.
9. Plan-record review master plan — G-rules and Track B (presence-checked).
10. Plan-record architecture master plan — the long-form plan (presence-checked).
11. Archived theorem record — the Cender theorems, summarized in
    `docs/research-and-theorems/README.md`.
12. Plan-record grind queue — ordered tasks (presence-checked; summarized in
    `docs/telemetry-and-planning/README.md`).
13. Plan-record research index — research items with audit protocol (R-01 onward).
14. `transformers/docs/codec-and-model/MODEL_MANIFEST.md` — the model manifest (SolIDX's home).
15. `code/BRAND.md` — the naming authority (decided vs not decided).

## 📜 License

The superproject has no separate top-level licence declaration. The component repositories and
the third-party material inside them may carry different terms. The archive is reference-only;
it preserves documents for audit and does not relicense them. A publication artefact does not
change the licence of the code it describes. A quotation from an operator transcript is
evidence, not a transfer of rights. When in doubt, ask the maintainer before redistributing.

## 📝 Changelog

**2026-12-06 · Documentation refresh (historical).** Headline counts across the three READMEs
were re-verified against the live tree at that time (138 formats, 85 registered tests then);
authoring-process notes were removed so the documents read as product documentation for users
and contributors. Superseded by the 2026-12-29 source-of-truth audit and the gauntlet
regeneration (156 formats; registered set per CMake counted via `ctest -N`).
---

## Complete feature and research map (2026-12-18)

This section records, in one place, what the superproject can do,
what is still work in progress, and where the evidence lives.
Detail was taken from the operator reference library
(`_archive/_draft/`: blueprint, master plan, research index,
operation-clean records, telemetry, review tracking, and the
recovered archive documents) and re-checked against live code
listings. Where a claim is a design goal rather than a measured
result, it is labeled as such.

### Inference, anywhere: any model, any backend (design goal, verified per backend)

The engine is architected so that, by design, literally any model
can be loaded and run anywhere, on any backend, through two
abstractions:

- **Any model, through adapters.** `.quant` (QUA1) is the canonical
  hub format. GGUF loads through the bridge adapter, HF checkpoints
  through quant adapters, and both GGUF and `.quant` inputs execute
  through a single runtime path. Converter output defaults to
  native `.quant`. The universal loader contract
  (`classify_quant_file`, `load_quant_universal`, factory front
  door) routes text-architecture, multimodal-projector, and audio
  classes by name and fails loudly on bare, unknown, or invalid
  files instead of guessing.
- **Any backend, through one backend interface.** Fifteen GPU
  target families ship as `gpu_compute_<target>.cpp` files: CUDA,
  HIP, Metal, OpenCL, Vulkan, SYCL, WebGPU, OpenVINO, CANN,
  Hexagon, MUSA, ZDNN, ZendNN, VirtGPU, and RPC, plus CPU SIMD
  kernels (quantized per-tier kernels, GEMM, flash attention) and
  the iGPU zero-copy path.

Honesty boundary, stated plainly: backend *presence* is not
backend *verification*. The backend verification matrix records
per-backend evidence by host and toolchain, including backends
that are compile-only or unverified on a given host. Capability
reporting fails loud. The design goal is universal reach; the
verification matrix is the per-backend truth table, and this
README does not upgrade unverified backends to verified ones.

**Provenance, stated plainly:** these backends are not empty stubs
written for a label. The tensor-core tree
(`transformers/third_party/tensor-core/`) is the vendored
quant-tensor tree pinned to the llama.cpp-lineage upstream
(`4b326040f9303c302abf1ab9703261be2286b167`): the verification
matrix re-confirmed exact parity of the original 19 backend
directories (blas, cann, cpu, cuda, et, hexagon, hip, hrx, metal,
musa, opencl, openvino, rpc, sycl, virtgpu, vulkan, webgpu, zdnn,
zendnn) and the later expansion grew the tree to 32 backend
directories (adding cerebras, gaudi, ipu, sambanova, tenstorrent,
tpu, trainium, graviton, nitro, groq, and the Fusion thin
registrations below). That lineage carries years of upstream
optimization in the vendored code — upstream issue and pull-request
references remain visible throughout the vendored sources — and
Fusion then renamed the tree to its own `quant-tensor-*` targets
(new shipped files verified at zero upstream token occurrences in
the matrix audit) and added native work on top: an engine-only
native DirectX 12 backend, a native Vulkan iGPU zero-copy shared
memory path registered thinly in tensor-core, a native RAM-swap
tiling strategy, local-sharding distributed strategy, quant-first
backend ordering, checked-width bugfixes in the native CUDA path,
and format-aware per-tier kernels in `src/kernel/`. Upstream
heritage plus those Fusion additions are the implementation; the
verification matrix above remains the per-host truth table for
which backends are verified, host-blocked, or incomplete here.

### Training: what exists, what is work in progress

Training exists today in three engine families with registered
tests: dense, MoE, and multimodal trainers (`engines/trainer/`,
29 shared sources in `src/trainer/`), covering the core loop,
fine-tuning, GRPO/reinforcement paths, distributed training
(DDP, FSDP, pipeline, tensor parallelism), ZeRO-style memory
offload, native low-bit weights with `.qckpt` persistence, and
continual-learning hooks. The following are explicitly work in
progress and will be fixed forward, in the open, as their own
 programme items:

| Work-in-progress area | Honest state |
|---|---|
| Sunforge native low-bit pre-training (D-62) | Recorded programme with measured gates; sub-2-BPW delivery is claimed only from model-level measurements, never from post-training quantization |
| Loop Quantization (Track B) | Never implemented anywhere; the project's flagship open gap (see Loop Quant below) |
| NCM integration | Research adopted incrementally by default; full fused generation head is a downstream sweep, not a finished feature |
| DSpine integration | Speculative-decoding machinery exists; DSpine drafters and exact checkpoint ids must be verified at landing time |
| EIN neuron unit | Literature-grounded design recorded; the full unit (liquid time constants, two compartments, neuromodulated plasticity) is research-phase work |
| MX overhaul (Gate-Lift) | Quarantined family being overhauled in place under recorded lifecycle; dominance claims stay excluded until measured |
| Quality iteration wave (D-61) | Floor/ceiling/monotonicity programme with measured acceptance; honest caps stated until measured |
| G-SHIFT and MX-SHIFT waves (D-60) | Declared future waves with operator-defined scope at wave start |
| Continual-learning unification | Three parallel stacks exist; consolidation was explicitly rejected, so choosing the EIN base stack remains an open design decision |
| Flagship Sunforge models (D-65) | Scope declared as a planning target (Haiku/Luna-class project names, large sparse MoE target); not trained artifacts |

### NCM × DSpine: the two generation mechanisms

**NCM (Next-Concept Modeling, arXiv 2610.14162)** replaces
left-to-right token prediction with a coarse-to-fine, level-by-level
discrete-code generation: the model first sketches the whole answer
at a coarse level, then fills detail level by level, predicting all
codes within a level in parallel. Recorded evidence includes
LM1B and OpenWebText generative improvements and the XSum result
whose 31x speedup is versus a diffusion baseline, not versus
autoregressive models generally — the record states that caveat
explicitly and this README repeats it. Published checkpoints are
task-specific (XSUM, WMT14 De-En, Sudoku, TinyStories, LM1B;
OpenWebText pending); there is no general-purpose NCM chat
assistant to download, so integration into this engine is the
project's own work, by the incremental path by default.

**DSpine (Adjacent Causal Injection, arXiv 2609.36173)** accelerates
the autoregressive token loop losslessly: adjacent-token causal
information is injected into drafting so a small drafter can predict
the next chunk while the backbone verifies it. Published drafters
exist for Qwen3-8B-class and Qwen3.8-27B-class targets (exact HF ids
to be verified at landing). DSpine composes with NCM and with loop
routing without touching output quality: NCM changes generation
shape, DSpine changes the token loop, loop routing changes depth.

**Composition order recorded in the plan:** engine first, then NCM
for generation shape, then DSpine for the remaining autoregressive
and loop steps (DSpine needs a stable target to draft for). The
CodeFusion harness keeps owning variable-length, tool-using,
open-ended behaviour; neither mechanism replaces the agent loop.

### EIN: Enhanced Artificial Intelligence Neurons

EIN is the hybrid neuron programme: one digital unit that holds a
fast working state and a persistent state, updates continuously,
and consolidates permanently important experience. The literature
basis recorded in the master plan is specific:

| Capability | Literature basis (recorded) |
|---|---|
| Liquid time constant inside the neuron | Liquid Time-constant Networks (1811.00321; AAAI-21 state-coupled variant 2006.04439; LTC-SE unification 2304.08691) |
| Neuromodulated plasticity | Backpropamine (2002.10585): networks with neuromodulated plasticity trained by gradient descent, beating standard LSTMs on language modelling |
| Two compartments (soma + dendrite) | TC-LIF line (2307.07231, 2308.13250, adaptive variant 2402.15969) and brain-state compartment work (2311.06074) |
| Spiking with backprop | Surrogate-gradient SNN line including SLTT (2302.14311) and surrogate-free online training (2602.01978) |
| Permanent consolidation | Already in-tree: ECC/Fisher importance (see Catastrophic Forgetting below) |
| Local credit assignment | Three-factor local-plasticity rules with eligibility traces (2605.00402) |

Honest ceiling, recorded in the plan and repeated here: temporal
computation in naive recurrent training can be largely
gradient-irrelevant, so EIN's benefit is not expected from adding
spikes for their own sake. The recorded bet is on liquid time
constants (expressivity) and neuromodulated plasticity (what
learns when), where measured gains are reported. The concrete
unit shape the literature supports: state `h` with liquid time
constant, eligibility trace, soma/dendrite compartments,
reward-prediction-error-modulated plasticity, Fisher-importance
consolidation — all differentiable.

### Context Rot and Lost-in-the-Middle

Two named failure modes of long-context attention are design
targets here, with code-level insertion points recorded in the
master plan (`transformer.cpp` attention forward: scale site,
score-build sites, and the position-dependent causal mask
identified as exactly the lost-in-the-middle term):

- **Context rot** is the degradation of recall as total length
  grows: softmax mass dilution (`p -> 1/n` for a needle token)
  makes middle-of-context retrieval collapse with length.
- **Lost-in-the-middle** is its positional form: beginnings and
  ends are recalled better than the middle at long lengths.

Recorded counter-designs: the `G` gate (selects a small subset of
keys from the `S` index with length-invariant normalization,
O(n) in sequence length) and `S` structure (a compact, indexable,
never-discarded representation backed by `.idx`, so history is
indexed rather than evicted, with window doubling 4M to 8M to
16M because history cost lives in `S`, not the attention matrix).
The constant-memory attention line (Cender) is the measured-size
sibling: fixed recurrent state per layer, with design theorems
and needle/RSS verification gates recorded in
`docs/research-and-theorems/README.md`. Design theorems are
labeled design theorems everywhere; none is quoted as a measured
result.

### Catastrophic forgetting and continual learning

Permanence against catastrophic forgetting already has an in-tree
primitive: ECC (elastic weight consolidation) with per-parameter
Fisher importance, anchor weights, and importance decay in
`continual_engine.h`, guarded by `test_continual_anticollapse`.
The honest complication, recorded in the master plan section
4.8a: there are **three parallel continual-learning stacks** —
the full Fisher/anchor engine, a hand-rolled stability-plasticity
rule in the adapters tree that the plan recorded as never
instantiated, and a third trainer entry point — and consolidation
of them was **explicitly rejected by operator ruling**. They stay
parallel; deciding which stack EIN sits on is an open design
decision, not a cleanup to perform unasked. The plan also records
a stability-plasticity hook found declared-but-dead (zero call
sites workspace-wide at audit time); re-verify against live code
before citing either way.

### Loop Quantization (Track B) and looped transformers

Loop transformers and loop quantization are different things and
are never conflated in project records. Loop shapes taxonomy:
model-loop (whole stack repeats), block-loop (middle segment
repeats with injection), layer-loop (each layer recurs before the
next). Looping buys depth at fixed parameter count; attention
itself is unchanged by looping.

Loop Quantization — quantizing looped models — has never been
implemented for any model anywhere (master-plan fact, 2026-11-12
audit). The verified evidence base:

| Paper | Finding used |
|---|---|
| LoopQ (2605.16343) | Looped LMs are PTQ-sensitive via distribution shift, state reuse, and recursive error; fix is loop-aware scaling/alignment/calibration touching a tiny parameter fraction; large W4A4 gains versus static PTQ |
| LoopQuant (2610.16368) | Adds cross-loop canonicalization, loop-wise precision allocation, and trajectory calibration; W4A4 result beats W4A8 baselines on its benchmark model |
| Feedback Exposure (2609.30820) | INT4 fails first at the non-residual loop-entry adapter (no identity path, error fed back); fix accumulates calibration Hessians over all recurrence steps |

Recorded consequences for this project: 1.5 BPW wire target is
not blocked by looping if designed for; the loop-entry path needs
an identity path; calibration must accumulate across all loop
steps; the attention gate `G` is inside the quantization test set
from the start; and adaptive-path quantization remains honestly
UNKNOWN versus fixed-path published results.

### Other programmes, briefly but completely

| Programme | State |
|---|---|
| Track A ladder | 156 live formats in `types.h`; name equals wire BPW on the `.0/.25/.50/.75` grid |
| K-shift expansion (D-34 onward) | ExoSpan 5-bit family, MX full grid, native FP8, staircase and dominance contracts, allocator work recorded in decisions |
| Sunforge (D-62/D-65) | Native low-bit pre-training direction plus declared flagship scope; measurement-gated, artifact surrogates are hypotheses only |
| `.qckpt` checkpoints (D-63) | Implemented format preserving native low-bit state with SHA trailer |
| Inferno | Kernel-and-training engine (scheduler, format info, training simulator, bench), categorized under backends/kernels |
| QuantumFusion naming layer | QuantumFusion / RCM / Grill / Mixture of Extensives (ARCH-MoE-V2) naming recorded in decisions |
| Benchmarks/guards | CS-Bench, D&CC-Bench, MQC-Bench named in the plan registry; ruler model `sol-4-flash`; reference model `deepseek-v4.1-flash` |
| Astra reporting | Recurrent-depth reporting recorded as reported-but-unconfirmed by its vendor; no plan element depends on it |

### Every component, decision, and document (reference library map)

The operator reference library at `_archive/_draft/` holds the
full detail behind the summaries above. Its inventory, verified
by directory reads during this update, is:

| Snapshot area | Contents |
|---|---|
| Root files | `BLUEPRINT.md`, `DRAFT.md`, `PLAN.md` (completion loop Steps 1–6), `RESEARCH-INDEX.md` (R-01 to R-18), master plan (3180-line pasted record), governance plan, session plans |
| `docs/operation-clean/` | `DECISIONS.md` (D-01..D-65 in snapshot; live log extends beyond), `LADDER.md`, `PLAN.md`, `DESIGN-KSHIFT.md`, quality/sunforge/flagship records |
| `telemetry/` | Dashboard, TODO-TREE grind record, censuses, generator scripts |
| `review-tracking/` | `DEFECTS.md`, `MASTER_PLAN.md`, final report, fix queues and verdict JSON |
| `_archive/docs/` | Recovered archive documents: architecture, build, API reference, theorem/monograph drafts, strategy, production scorecard |
| `.draft/` | Deep-research report draft |

Live code always wins over snapshot prose. Where they disagree
(format counts are the standing example), this README states the
live value and labels the snapshot value as its era's record.

### Logo assets

README logos now come from the operator asset library
`D:\_archive\assets\pics\ORIGIN_REF/` (Fusion `F_00.png`,
Transformers `TF.png`, CodeFusion `CF_C.jpg`, plus ORIGIN and
variant artwork). Copies live at `docs/assets/fusion-logo.png`
here, `transformers/docs/assets/logo.png`, and
`code/docs/assets/logo.jpg`.

## Latest-commit audit (2026-12-18)

Read from the three repositories' recent commit subjects and
re-checked against live listings. This audit supersedes older
status sentences above where they conflict; dated historical
sections keep their era labels.

**Implemented recently (engine, beyond the documentation commits):**

| Area | Evidence (commit subjects) |
|---|---|
| Grammar safety series | Live-stack frontier bound (2048), hard stack bounds (advance 8192 / reject-retained 16384), bounds 4096/4096 with per-case wall-time, retained-size bounds (8192 rules / 256k elements), per-string wall-clock test budgets, grammar integration running in CI under those bounds |
| Chat routing | Per-invocation model/tokenizer configuration; non-qwen35 architectures routed through the universal shim runtime (strengthens the any-model path) |
| Quantized weights | Folded-basis native `.quant` with engine un-rotation; blk-path un-rotation fix; primal-basis quality measurement mode for Bonsai-class models |
| KV and server | Lazy KV growth on append with arch dense cap; signed manifest kind for int32 metadata arrays |
| CI/gates | No-cancel per-run concurrency; runner-memory headroom adjustments; explicit not-applicable gate result when the local-only plan record is absent (validates the presence caveat in `docs/telemetry-and-planning/`); Apple/MSVC/Android/iOS gate fixes |
| Notices | Third-party notices and license details revised |

**Implemented recently (launcher, already reflected in the docs set):**

| Area | Evidence |
|---|---|
| Ingot seat | Launch-contract validator merged (issue-37 line of work); contract check script in `scripts/rebrand/` |
| Onyx seat | Editor-seat smoke check script and unit tests merged (issue-38 line of work) |
| Dependencies | Dependabot grouped bumps merged |
| Link hygiene | Stale remote links corrected in own docs only; vendored payload contents untouched |

**Remaining, honestly inventoried (VL-JEPA included):**

| Item | State at audit |
|---|---|
| VL-JEPA (arXiv:2512.10942) | **Not implemented**: zero JEPA matches in `transformers/src/` and `transformers/include/` at audit time; deep research plus gated Phase 0-6 plan recorded in `docs/research-and-theorems/vl-jepa-arxiv-2512-10942.md` |
| Loop Quantization (Track B) | Never implemented anywhere; flagship open gap |
| Sunforge native low-bit training waves | Programme recorded and measurement-gated; flagship scope declared, not trained |
| MX Gate-Lift overhaul | Lifecycle recorded; dominance eligibility still gated on benches (quarantine honesty retained) |
| NCM/DSpine integration | Generation-side programmes recorded; incremental adoption path defined, fused implementation pending |
| EIN unit | Literature-grounded design recorded; unit implementation is research-phase work |
| Continual stacks | Three parallel stacks remain by explicit no-consolidation ruling; base-stack choice open |
| Backend verification | Host-blocked and incomplete-source rows remain in the matrix until host/SDK evidence exists |
| Publishable long-form programme | Excluded from documentation sets by ruling; programme state lives in the plan record, not here |

Live counts re-read at audit: `FORMAT_COUNT = 156`; headers 164
files (165 entries with the detail directory); `tests/` 152
entries with the registered set defined by CMake; seat top-level
counts unchanged (ingot 48, onyx 26, gsx-cli 19, codeix 2, zingma 2,
sonar 2, zenix 2, merger 1, vs-ext 1).

## Source-of-truth audit (2026-12-29)

Every living statement in this file was re-checked against the
current source of truth. Rule applied throughout: live code and
live listings win; dated historical sections keep their era
labels and are never quoted as current state.

| Topic | Source of truth | Value at audit |
|---|---|---|
| Live formats | `transformers/include/quant/types.h` (`FORMAT_COUNT`) | 156 |
| Public headers | Live `transformers/include/quant/` listing | 164 files (165 entries incl. detail dir) |
| Test surface | `transformers/tests/CMakeLists.txt` plus live listing | 152 entries; registered set counted via `ctest -N` on a configured tree |
| Engine folders | Live listings | codec 22, kernel 11, backend 21 files + shaders, math 6, model 33 files, inference 14, trainer 29, tools 28 files, inferno 5 |
| Launcher registry | `code/arch/windows.json` plus gate | 13-check gate; nine seats live-listed in `code/docs/` |
| Plan record | Presence-checked per checkout | Absent in the audit tree; snapshot mirror `_archive/_draft/` used as provenance only |
| Decisions | Plan-record log (snapshot D-01..D-65; living log beyond) | Summarized in `docs/decisions-and-rules/README.md` |
| Licences | Root `LICENSE` files (MIT) | Mirrored at `licenses/LICENSE` in each repository |

Broken-reference repair applied in this audit: every plan-record
link or path claim in living sections now resolves to a
presence-checked plan-record statement or to the in-repository
`docs/` summary that carries the content. Historical catalog
tables keep their era labels and no longer present dead paths as
current navigation.

Remaining work, honestly inventoried (detail in the
Latest-commit audit section above): VL-JEPA implementation
(research recorded, gated plan written, zero JEPA code in engine
sources at audit), Loop Quantization Track B, Sunforge training
waves, MX Gate-Lift overhaul, NCM/DSpine integration, EIN unit,
continual-stack base choice, host-blocked backend verification
rows, and the long-form publication programme.

## 🧾 Colophon

| Fact | Value |
|---|---|
| Document | fusion/README.md |
| Audience | users and contributors |
| Counts verified | 2026-12-18 audit against the live tree (see the Latest-commit audit section) |

Verify the headline counts yourself: `grep -E "FORMAT_COUNT|FORMAT_ID_SLOTS" transformers/include/quant/types.h`
(live header values; 156 formats at the 2026-12-18 audit), `ctest --test-dir <build> -N` (registered set on a configured tree) after configuring
the engine, and `node code/scripts/rebrand/check-consistency.mjs` (13/13). Decision history
lives in the plan-record decision log (presence-checked), summarized in
`docs/decisions-and-rules/README.md`; this README is the user/contributor guide, not the log.

---

## Documentation programme status (2026-12-17)

The three-set documentation programme is complete on `main` and
pinned (see the update note at the top of this file). Structural
facts a reader can rely on without opening the sets:

| Fact | Value |
|---|---|
| Superproject docs | `docs/` — 17 folders, index at `docs/README.md` (260 lines) |
| Engine docs | `transformers/docs/` — eight categories; root keeps only `README.md` and `PROGRESS.md` |
| Launcher docs | `code/docs/` — nine categories, nine seat pages under `registry-and-seats/seats/` |
| Page floor | Every markdown documentation page is at least 128 lines |
| Index floor | All three set indexes exceed 256 lines |
| Inferno placement | `backend-and-kernels/inferno/` in the superproject and engine sets; never under training |
| Publication material | No PDF-build logs, TeX sources, sidecars, or generated renders in any documentation set |
| Pins | `transformers @ c13a9f52`, `code @ c73c86b7a` on `main` |

Historical numbers inside this file (for example 138 formats or
85 tests in dated sections) describe their writing eras. Live
counts are re-read from `types.h`, the engine test CMake file,
and the launcher gate before quoting. The plan-record presence
caveat documented in `docs/telemetry-and-planning/README.md`
applies wherever this file references plan-record paths.
