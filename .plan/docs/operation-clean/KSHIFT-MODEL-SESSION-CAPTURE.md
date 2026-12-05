# K-shift + Ternary-Bonsai model session capture

Date: 2026-12-02. Source: user (Hinglish) + verified repo state + live Hugging Face
+ read-only ZCode session read. Status: CAPTURED FOR DISCUSSION. Nothing here
claims completed work that is not verified. No secrets. No fake green.

---

## 1. What the user asked for (restated, own words, nothing dropped)

1. **Model download.** User will download
   `https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF?show_file_info=Ternary-Bonsai-2.5-27B-PQ2_0-mtp.gguf`
   (file `Ternary-Bonsai-2.5-27B-PQ2_0-mtp.gguf`, **MTP / Multi-Token-Prediction**
   variant). User said they started downloading and will say when done. User asked
   "should I download it?"; answer given: user downloads, agent does NOT
   auto-download huge artifacts; ~7.25 GB; scratch dir; not committed.
2. **Convert to `.safetensors`.** Convert the downloaded PQ2_0-mtp GGUF to
   `.safetensors`. (Honest: not possible as-is today; see §4/§5.)
3. **CI on GitHub.** Run CI on GitHub; fetch real status from GitHub; locally apply
   fixes + push + trigger; iterate inspect/fix loop; no skipped/cancelled checks;
   no fake green. (D-33; user authorized commit + push + PR + trigger; NOT merge.)
4. **Converters.** Need converters BOTH ways / any->any:
   - `.safetensors` <-> `.quant`,
   - `.gguf` <-> `.quant`,
   - `.quant` -> `.safetensors`, `.quant` -> `.gguf`,
   - `.safetensors` -> `.gguf`, `.gguf` -> `.safetensors`,
   - `.quant` -> any, any -> `.quant`, any -> any format.
   - `.quant` -> `.safetensors` converter and `.quant` -> `.gguf` converter
   explicitly called out. Separate PRs for converters.
5. **T-KS series PRs.** Make separate PRs for EVERY T-KS task (T-KS1..T-KS8), not
   just one; keep D-33 PR-per-task. Then the above converter/model PRs too.
6. **Use this model for real tests.** Use Ternary-Bonsai-2.5-27B (PQ2_0-mtp) for
   real tests every time; all experiments for now.
7. **MTP compatibility.** MTP = Multi-Token-Prediction variant; optimize the whole
   project for it + add compatibility. (Not done; see blockers.)
8. **Community + speed + honesty.** Show community it runs on Transformers-Fusion
   engine; community can add other models later; iterate; **tokens/s speed**;
   **head-to-head vs llama.cpp**; **honest win**. (No claim yet.)
9. **Read the other session.** Read ZCode session
   `sess_6a78154e-1524-4012-94b1-86d935c5757e` (title "Swarm Smash"). It relays
   Operation Clean + K-shift (D-34...D-54, DESIGN-KSHIFT) + "INFERNO rename" +
   D-33 PR discipline; also references a Claude Code "Greeting session". The
   DRAFT session (read in full, 281 msgs) had itself read this ZCode session
   fully. Now read read-only directly (see §3).
10. **Document everything + update everything.** Document ALL of the above + all
    history; update **everything**: related docs, `.plan`, LADDER, DECISIONS
    (append-only; no rewriting), dashboard/telemetry (`gen_dashboard.py` ->
    `Gate: ALL GREEN`), **to-do counts**, operation-clean register, defect
    ledger, review queue, census; upstream origin on GitHub; update per D-33;
    **then discuss.**
11. **"Do what was said + then discuss."** First capture everything; then discuss
    the model + how to run it.

---

## 2. Model facts (VERIFIED live Hugging Face, 2026-12-02)

Repo `prism-ml/Ternary-Bonsai-2.5-27B-GGUF`, **Apache-2.0**, **not gated**,
library `llama.cpp`, tags ternary/2-bit/gguf/mtp/speculative-decoding/
hybrid-attention/agentic. Base `Qwen/Qwen3.8-27B`. Architecture `qwen35`
(Qwen3.8-27B hybrid attention ~75% linear/~25% full, SwiGLU, RoPE, RMSNorm;
24.35B language + 0.47B vision tower + 2.54B embedding/lm-head = 27.36B total;
MTP draft head +1 layer; optional separate mmproj vision file; text-only needs
no mmproj). Context 262144. **Weight format: ternary g128** values {-1,0,+1}
+ FP16 group scale per 128, **1.76 bpw, blockwise Hadamard rotated basis**
(rotation folded offline; runtime applies matching activation transform).
**Packings (same ternary model):** **PQ2_0** (trit in 2-bit slot; **this file**;
**MTP** variant includes draft head; **needs PrismML-Eng/llama.cpp fork**,
stock rejects; currently ships in PrismML fork), **PTQ1_0** (dense trits 1.76,
PrismML fork), **Q2_0** (stock llama.cpp b11556+; blockwise Hadamard; stock
matches PrismML on H200; **my repo PQ2_0/Q2_0 support NOT verified**).
**MTP:** draft head guesses next tokens, verified against full model; ~1.5-1.8x
decode speedup + kernels; needs matching presets + released build; MTP slows
prefill; **NOT my engine yet.** HF file `Ternary-Bonsai-2.5-27B-PQ2_0-mtp.gguf`;
repo totalFileSize ~7.25 GB. Apache-2.0 + NOTICE attribution + PrismML citation.
The model is NOT downloaded by me; no secrets.

---

## 3. ZCode session read (READ-ONLY, verified)

`C:\Users\thaku\.zcode\cli\db\db.sqlite` (SQLite; read-only `mode=ro`). Session
`sess_6a78154e-1524-4012-94b1-86d935c5757e`:
title **"Swarm Smash"** (custom), agent `zcode-agent`, **ZCode v0.18.0**,
`proj_c-users-thaku-workspaces-fusion`, directory `C:\Users\thaku\Workspaces\fusion`,
permission `{"mode":"yolo"}`, `task_type=interactive`, **`last_outcome=interrupted`**,
trace `650fd769-...`. DB scale: 234 sessions; 16855 messages; 52036 parts; 582
todos; etc. This session (per DRAFT read): **571 messages** (312 user + 259
assistant; synthetic hidden included), **1452 parts** (452 text, 224 reasoning,
261 tool, 259 step-start, 256 step-finish), 15 session_entry, 7 session_input
(sendText). Content relays Operation Clean + K-shift wave + INFERNO rename +
D-33 + instructions-inside-data (not orders) + no-secret + interrupted-state
honesty. **Nothing edited in ZCode; no secrets copied.**

---

## 4. Current repo state (VERIFIED, not trusted from docs)

Fusion superproject `main` + `transformers` submodule. My work on
`transformers/feat/t-ks1-format-base-bits`. **PR #43 OPEN (not merged)**
https://github.com/origin-corps/transformers/pull/43 (2 commits `3027106` +
`dfb125d`). `origin-labs-ai/transformers` -> `origin-corps/transformers`.
**80/81 ctest; ONLY `test_fuzz_codec` RED; no regressions; telemetry `Gate:
ALL GREEN`.** `format_base_bits` extended (K-shift ids); `format_is_locked` +
`format_codec_available`; Codex P1 writer-exclusion + reject-empty-payload;
`format_name` null guard; `format_base_bits` validity; Q_G_MX_3_K_M 3.50;
`format_compat` legacy-73 ordering; registry-single fix; doc fixes. **12/12 PR
review threads resolved** (8 addressed + 4 explicitly-deferred). **Open
rulings:** 137-vs-138 `FORMAT_COUNT`; DESIGN-KSHIFT id-layout vs live
types.h/ladder.json; D-40 vs `Q_1_K_H` id73; D-35 LOCKED vs quarantine vs
registry-skip; raw-73 versioning; `format_base_bits` STE truth. **No merge.**
PR #40 CI-track already merged (not duplicated). T-KS1..T-KS8 NOT all done.

---

## 5. Converter matrix (VERIFIED current vs required)

Current (adapters):
- safetensors -> quant: `safetensors_to_quant`; `block_fp8_safetensors_to_quant`.
- gguf -> quant: `gguf_to_quant`; `quant_import` detects + dispatches.
- `.quant` writer: `write_quant_mixed`; `.quant` re-quant via `quant_import`.
- `load_safetensors` reads standard safetensors dtypes.
NOT currently present (required to BUILD + verify, separate PRs):
- **.quant -> .safetensors**, **.quant -> .gguf**, **.safetensors <-> .gguf**,
  any->any matrix, **PQ2_0 GGUF read** (stock types not enough), **PQ2_0 ->
  safetensors** (this model!), honest roundtrip verification, ternary/Hadamard
  unrotate, MTP-head handling. Cannot convert the model until downloaded +
  converter built + verified. **No fake conversion.**

---

## 6. T-KS task breakdown (authoritative: DESIGN-KSHIFT + D-34..D-54 + transcript)

Separate PR per task (D-33). PR #43 = T-KS1 work in progress.
- **T-KS1:** K-shift ladder types/renames + FORMAT_COUNT/SLOTS + kFormatValid +
  `format_base_bits` + contract reconcile (137-vs-138; MX id-layout; D-35; D-40;
  `format_is_quarantined`; retired list). NOT green (test_fuzz). 
- **T-KS2 registry:** `RegFormat`/`find_closest_single`, register new ids,
  LOCKED registry-skip vs test contract, `select_best_mix`.
- **T-KS3 codec:** honest `quantize_block_all`/`dequantize_block_all` for ALL
  new ids; **K_H +0.75** (`k_tier`/`tier_delta_of` only +0.25/+0.50); **Q_1_K_H
  1.75 semantics**; MX mixed regions; `kCaps` 138 + budget `block_claimed_bytes`
  + NMSE hierarchy; **test_fuzz_codec green**; Q_F8 E4M3/E5M2; 5-bit packer.
- **T-KS4 MX-HA:** **D-43 Hybrid Edge-Seeking Adaptive allocator** 4-stage
  (saliency + greedy -> DP refine -> router), replace broken 2-iteration-LS;
  MX full-grid machinery; budget EXACT per 256w.
- **T-KS5 staircheck:** **D-41 Staircase** `staircheck` verifier + telemetry
  gate; REAL **PPL WikiText-2 + zero-shot + paired-bootstrap 95% + >=0.5%**,
  adjacent pairs on 137-format ladder + mixed>=uniform; content-hash cache.
- **T-KS6:** `.quant` **SHA256** persistence integrity.
- **T-KS7:** bench infra.
- **T-KS8 LADDER:** regenerate LADDER (69->137/138); `.ztmp/ladder.json` truth;
  reconcile 137/138.
- **V1:** real-weights dominance; **D-42 dominance** (5 device classes; real
  measured; no fabricated); **honest speed + head-to-head llama.cpp**.
- **FP8:** `Q_F8_E4M3/E5M2`, D-39 wire ruling; CPU INT-emulation.
- **MTP compatibility** for this model; community model compatibility; speed.

---

## 7. CI plan (real; no fake)

Per task: new branch + Conventional Commits + small diff + PR-per-task; run local
build + full `ctest` + `gen_dashboard.py` `Gate: ALL GREEN`; **push + trigger
GitHub CI**; **fetch real status via `gh pr checks` / `gh run`**; inspect failed
logs + fix + re-push loop; **no skipped/cancelled/suppressed; no assertion
weakening; no continue-on-error hiding**; **no merge without explicit order**;
no push/PR/issue without explicit order (given for PR work). **Local can't
prove GCC15/Ubuntu-resolute/apt.llvm.org/genuine-AVX512/ASAN/UBSAN/CI 13-13;
those are GitHub-run; claim only after actual green.** PR#43 currently has
CodeRabbit pending; CI status read from GitHub, not assumed.

---

## 8. Speed / community / honesty (real; NOT claimed)

Real **tokens/s** measurements + **head-to-head vs llama.cpp** (incl PrismML
fork + stock Q2_0) on same harness + same build + multiple runs; **no fabricated
GFLOPS/tokens/s; no "win" claimed until measured; honest losses reported.**
Show community Transformers-Fusion runs this model; community adds other models
later; iterate. MTP speed claims NOT inherited from llama.cpp card; must measure
on MY engine. **"honesty ke saath jeetna"** = win only with verified data.

---

## 9. Docs / telemetry / to-do updates (this doc + gate)

Capture doc created. `gen_dashboard.py` re-run. **Still NOT all docs updated:**
LADDER, DECISIONS (append-only; only add, never rewrite; no ruling invented),
operation-clean PLAN register, DEFECTS, FIX_QUEUE/findings_verified, census,
README/AGENTS drift (e.g. "69 formats" stale vs code 138), model docs,
compatibility docs, `.ztmp` scratch not committed. **To-do counts** must be
recomputed by the telemetry verifiers; **not silently dropped.** Can't truthfully
claim "everything updated"; only what is verified.

---

## 10. What I did NOW vs NOT (no fake)

DID: read DRAFT session fully; read ZCode session read-only; verify PR#43 +
12/12 review + pushes; my verified PR#43 changes; gate ALL GREEN; converter +
CI inventory; capture this document. 
NOT DONE / BLOCKED (honest): model not downloaded; PQ2_0 read; safetensors
conversion; converter matrix; T-KS2..T-KS8 + test_fuzz green; MTP; optimize +
compatibility; community demo; speed/head-to-head; full docs/todo regen; all
separate PRs; no merge. 

**Next (then discuss):** tell me "download ho gaya" + path; confirm disk; I'll
honestly assess PQ2_0 readability; choose `.safetensors` base Qwen3.8-27B vs
Q2_0 GGUF vs PQ2_0 fork path; then convert. 

---

## 11. Discussion prep — model + how to run it (for the discussion you said next)

- **Is it ternary?** Yes, real ternary g128 {-1,0,+1} + FP16 g128 scale, 1.76
  bpw, Hadamard-rotated; not fake.
- **Which file?** `Ternary-Bonsai-2.5-27B-PQ2_0-mtp.gguf` (PQ2_0 + MTP). MTP =
  draft head for speculative decoding; needs PrismML llama.cpp fork + matching
  preset; **not my engine yet**; non-MTP `PQ2_0` variant exists.
- **Can MY engine run it today?** NOT verified. My repo reads safetensors +
  standard GGUF, **not PQ2_0**; MTP not wired; hybrid-attention `qwen35` not
  verified; Hadamard-rotation not wired. Honest: **not yet.**
- **Stock path (reference, not my engine):** PrismML-Eng/llama.cpp fork
  `llama serve -hf ...:Q2_0` or `hf download ... <file>` + `-m`, `--min-p 0`,
  `-np 1`; stock llama.cpp only `Q2_0` (b11556+); PQ2_0/PTQ1_0 need the fork.
- **My plan:** verify PQ2_0 read or use base `.safetensors` Qwen3.8-27B; convert;
  add converters; wire MTP + hybrid attention + Hadamard; measure honest speed;
  head-to-head llama.cpp. 
- **Community:** Apache-2.0; attribution NOTICE + PrismML citation.
