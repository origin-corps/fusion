# Operation Clean — Decisions Log

> Every binding rule, decision, and trade-off, with provenance (operator quote →
> distilled rule → implementation path). Companion files: [PLAN.md](PLAN.md) (task
> DAG + DoD), [LADDER.md](LADDER.md) (69-format contract).
> Append-only. One line per decision: date | ID | decision | why | trace.

---

## D-01 · Ladder pattern L/M/H (operator: 2026-10-22, "Info 5" + "Info 2")

**Rule:** in EVERY family, L = base at exact `.0` BPW, M = base + `.25` exact, H = base
+ `.50` exact. Three genuinely different codecs. The old standalone "L" duplicate is
retired; the base id IS the L tier.

**Trace:**
- "jo Q_1 hai wo formerly known as L/M/H me se L yaani Low waala variant and L waala jo
  separate hi unko khallas aur ye exact 1.0 BPW use karenge, fir M waala, ye 1.25 BPW
  exact use karenge, H waale 1.50…"
- "har ek family me yahi rule hai aur jo L hai wahi base hai yaani .0 fir M matlab .25
  and H matlab .50 exact."
- Implementation: LADDER.md rules 1–2; tasks L1/L2.

## D-02 · Q_1 = binary, Q_1_K_H = pure ternary (operator, 2026-10-22)

**Rule:** `Q_1` keeps binary (slot-sign) at exact 1.00. `Q_1_K_H` becomes pure ternary
(−1/0/+1) at exact 1.50. The proposed standalone formats Q-10/Q-11 are **CANCELLED**
(operator said so explicitly; recorded as F-0 in DEFECTS.md).

**Trace:** "jo Q_1 hai wo hi binary rahega aur jo Q_1_5 rahega jise Q_1_K_H bolenge ya
isi type kuch, ye pure ternary and exact itna BPW hi."
- Wire: 48 B/256 w = 1.5000 exact (trits base-3 packed + FP16 scale + implicit-zero
  slots) — see LADDER.md §Q_1_K_H.

## D-03 · Rewire direction (operator: "BPW ko kam karo")

**Rule:** name says X ⇒ wire costs exactly X. The LAYOUT comes DOWN to the name; never
rename a format up to its wire. (BOW was the operator's typo for BPW.)

**Trace:** "QG2 hai to Q_G_2 rename, BPW ko kam karo … exact G bolenge, formerly known
as karke code me likh sakte ho."
- Implementation: 8 GRP rewire targets + K/half literals — LADDER.md table; L2.
- Negative-gap formats (`Q_2_5` etc., name x.5 > wire x.4375) retire rather than
  inflate the layout: folding keeps the grid clean and avoids inventing new engines.

## D-04 · GRP naming normalization

**Rule:** `QG2` → `Q_G_2` style everywhere; canonical pattern `Q_/Q_G_/Q_MX_/Q_G_MX_`
+ ` _K_M/_K_H` tiers. Renames carry "formerly known as <old>" comments in code.
Macros/env excluded from casing rules.

**Trace:** "QG2 hai to Q_G_2 rename … formerly known as karke code me likh sakte ho."

## D-05 · Casing: QUANT → Quant (operator, 2026-10-19)

**Rule:** the ALL-CAPS token `QUANT` exists only where structurally mandatory:
C/C++ macros (`QUANT_CHECK`, `QUANT_AVX`, …, defined via #define) and environment
variables (`QUANT_SEED`, `QUANT_PAGED_KV_DEBUG`, `QUANT_SKIP_FULL`, `QUANT_SKIP_GLA`).
Everything else — type names, comments, docs, printf strings — is `Quant`.
Lowercase namespace `quant` stays (distinct token).

**Trace:** "macros, env's jaisi jagaho ko chhod ke kisi bhi file me 'QUANT' poora upper
case me naa ho dhyaan rakhna, 'Quant' hona chahiye har code me aur har jagah, docs me
bhi."

## D-06 · BPW granularity (operator)

**Rule:** every format lands on exact `.0 / .25 / .50` BPW steps. No other wire values
survive anywhere in the ladder (this is what kills 3.78125, 3.4375, 6.5625, 2.625 …).

## D-07 · Zero dead code / zero stubs (operator, 2026-10-18)

**Rule:** after Operation Clean, no dead helper and no stub remains — every dead symbol
is wired up correctly or deleted.

**Documented exception:** the ~18 GPU/compute backends that exist but are unavailable
(unoptimized, incomplete by design until the backend-completion effort) are kept,
documented accurately, and excluded from the zero-stub rule. They are NOT deleted and
NOT half-fixed here.
**Trace:** "ek bhi dead code and stub nahi bachna chahiye, bas kuchh-kuchh stub chhode
gay hai majboori me unko exclude karke jaise ki 18 backends hai but wo available nahi
hai optimizations ke liye."
Implementation: task Z1 with the exception list.

## D-08 · Persistence compatibility (design decision, agent-verified)

**Rule:** old `.quant` files must survive the ladder change. Therefore:
- IDs are KEPT in place (no renumber) — a renumber silently reinterprets checkpoints
  because format is stored as raw `uint8_t` per block and no version field is read.
- 36 retired holes become invalid ids; readers remap via `legacy_format_id_remap()`
  (K_L→base, halves→same-BPW `_K_H`), one log line per file, never silent.
- All 4 clamp sites replace the ad-hoc `wire_fmt < FORMAT_COUNT && wire_fmt != 19`
  predicate with `wire_format_valid()` from a single truth (`format_compat.h`).
- Writers assert validity before write — this catches the MoE `format = 5 with FP32
  payload` label bug at write time, not on some future read.

## D-09 · M-tier encoder (SUPERSEDED by D-32 on 2026-11-13)

**Original rule (historical, no longer the shipped layout):** M tier = base layout +
1 refinement byte per 32 weights, carrying 4 × 2-bit sub-block scale multipliers
{×0.75, ×1.0, ×1.25, ×1.5} — engine-agnostic, provably +0.25 BPW exact.

**Shipped rule (`DECISIONS.md` D-32, `block_codec.cpp:2649 tier_refine_layout`):** the
refinement region carries **signed additive per-span DC corrections**, not multiplicative
gains. Plain spans are 8 weights with a 2-bit q; GRP spans are 32 weights with an 8-bit
q. A multiplicative gain cannot express a DC offset at all, and the dominant residual of
a global-scale codec is exactly that offset; additive corrections dominate at identical
byte cost and make `q = 0` bit-identical to the base decode, which turns
`NMSE(L) ≥ NMSE(M) ≥ NMSE(H)` into a construction guarantee.

The D-09 acceptance gate was kept and strengthened: the shipped test measures **NMSE**
(not PSNR) with strict `M < L` everywhere, strict `H < M` for `b < 24`, and aggregate
strictness at every rung/family on 4 fuzz distributions + trained real weights
(`tests/test_tier_order.cpp`, 433 lines). The only allowance is per-case `H == M` ties
at `b = 24`, a proven FP32-output floor (D-32).

## D-10 · Ternary tail policy (design decision; shipped form noted 2026-11-14)

**Rule:** for block sizes where the exact-1.50 ternary layout doesn't decompose
(cleanly), the encoder NEVER inflates: it drops to the largest tier that fits the
name's wire budget exactly (ternary → M → L, per-size). Same policy for every
rewired format: budget guard pattern of `quant_grp16:879-884` (a real budget test,
never the `has_d = (n >= 8)` non-test that caused the quant_6k overrun).

**Shipped form (`Q_1_K_H`, D-32 / `LADDER.md` §ternary tail):** the tail rule is
`budget = ⌈1.5·n⌉ - 16`, `k = ⌊budget / log2(3)⌋` trits, `z = n - k` implicit-zero
slots, with `log2(3)` rounded slightly **up** so `3^k ≤ 2^budget` holds by
construction. No M-tier fallback is ever needed: the wire is exactly
`⌈1.5·n/8⌉` bytes for every `n = 1..512` (pinned by `tests/test_ternary_tail.cpp`).
Below `n = 12` a 16-bit scale plus a trit cannot fit, so the encoder writes the
`Q_1` binary payload (prefix-identical) zero-padded to the same wire; the decoder
returns ±1. That is the L tier of this ladder, i.e. the same never-inflate policy.

## D-11 · K-variant honesty (design decision)

**Rule:** tier logic keys off format ID/enumeration, never the NAME string
(today `k_tier()` parses `_L/_M/_H` out of the name at `block_codec.cpp:2464-2470` —
a rename would silently change encoder effort). `Q_16_K/Q_24_K` trios split from
their shared body (`:2740-2743`) into real tiers.

## D-12 · Quality floor: scale fitting (design decision)

**Rule:** shared scale-fitter (`fit_scale_true_mse`, currently dead at
`block_codec.cpp:632-695`) lands in Q3/Q6/Q12 + Q2/Q4 with golden-section refinement
where it wins (today only `comp8_fit_scale_fp16:306-358` has golden-section; Q_12's
3-iteration LS seed is why it measures 46 dB while K_H's 24 iterations reach ~59 dB).
Acceptance: `Q_12 ≥` old K_H within documented margin; `Q_G_12 < Q_G_8` inversion gone.

## D-13 · MX quarantine (design decision, agent-verified)

**Rule:** the 14 MX formats are quarantined: kept, registry-marked, documented as
catastrophic (2-iteration-LS tier allocator, −21..−37 dB vs industrial refs at same
BPW), excluded from dominance claims, NOT deleted (their wire/persistence contracts
hold). `Q_G_MX_3_5` rewires 3.78125 → 3.50 so the name==wire grid includes them.
An adaptive rework of the tier allocator is a LATER, separate effort — not Operation
Clean scope.

## D-14 · Bench honesty (design decision)

**Rule:** every printed bench number must be measured, not hardcoded, and every
comparison must use one byte basis. Concretely: `write_quant_mixed` honors
`target_bpw` (today it ignores the knob — every "QUANT Mixed 1.50" row actually wrote
2.625); the `pick(rs, q_ids, 7)` OOB read (`bench_industry_real.cpp:904`) gets real
bounds; "negligible"/"95% scheduling" prose is regenerated from measured output;
Q-10's bitnet-victory bench stays CANCELLED as a task but the hardcoded victory
strings are covered by Q2's umbrella for the OTHER benches (bench_poc "No external
schemes" false claim dies too).

## D-15 · Priorities (operator delegated)

**Rule:** DAG order is my judgment: P0 → S (memory-safety, independent of the ladder)
→ L (ladder, tree-swallowing) → T (tests against a frozen ladder) → Q (quality on top
of final tests) → Z (hygiene sweeps last so they touch final code once) → V1 (prove
dominance) → R (review findings, code-fusion last because pausable).

**Trace:** "Ye tum khud decide karo, priority tum apne hisaab se do sabko."

## D-16 · One task to 100% (operator)

**Rule:** serial execution, one worker session per task, DoD gate green before the
next starts. Task register and gates live in PLAN.md.

**Trace:** "ek ko pleetooge fir use 100% complete karoge uske best level pe, most strict
worker in the world ki tarah … fir baari baari se sab ke sab 100% complete naa ho jaayenge
tab tak baari-baari se sabko ek ek karke karoge."

## D-17 · Execution gate (operator)

**Rule:** implementation starts ONLY after review workflow `wf_ce1d51d7-91d` reaches
100%. Documented fallback if the synthesize stage keeps dying on infra: compose the
final report + completeness pass from the journal + `findings_verified.json`, mark the
workflow *complete-by-reconstruction* in this file, and proceed.

**Trace:** "Workflow 100% complete hone ke baad ham plan ko implement karenge" /
"Plan complete ho jaayega to workflow ke wait ke liye rukna."

## D-18 · Execution name (operator)

**Rule:** this effort is called **Operation Clean** (all user-facing references and the
docs directory name).

## D-19 · Strictness (operator, general)

**Rule:** "koi chook nahi honi chahiye" — the most-strict-worker standard. Every task's
DoD includes evidence (grep-zero counts, test names, measured numbers), not claims.
Honest bench regressions after rewire are documented, not hidden; what is hidden or
faked is a defect by definition.

## D-20 · Known-caught-at-test-time traps (from exploration)

These field-tested facts feed the task DoDs directly:
- `test_fuzz_codec.cpp:278` allows claimed+1 byte — this is EXACTLY why the quant_6k
  +1-byte overrun passes today (S3 kills the allowance, strict ≤ after).
- `test_block_codec.cpp` does NOT test `block_codec.cpp` (it tests GEMM kernels) —
  `block_codec.h:65`'s claim otherwise is false (corrected everywhere in L1/Z3).
- `test_format_audit.cpp` checks `actual <= format_bpw + 1e-3` only at N=256 and never
  fails on PSNR — `test_wire_budgets.cpp` (T1) replaces all three gaps.
- `test_format_registry_complete.cpp` `singles>=19` is a floor, not the 69-set — its
  replacement pins `singles >= 55` + retired names fail parse (registry
  silent-default-on-miss becomes loud).
- GGUF bridge silently zero-fills unsupported types (`gguf_bridge.cpp:336-342`,
  verbose-gated) — raises to loud-fail during L5 (documented as part of import
  honesty, since silent zero weights are silent corruption).
- `NativeFormat` (trainer) is a separate, untouched format id-space; documented, not
  merged into the quant ladder except by alias check (L4 records this explicitly).

## D-21 · Operation Clean ≠ review findings only

**Rule:** the review workflow findings (A-ranges) and quant overhaul (B/C/E ranges)
both execute through the same greatest-strictness process; quant tasks S1–V1 run
before R-series (review) because they need a stable build/test gate. DEFECTS.md stays
the ledger for both.

---

## Workflow reconstruction record (D-17 fallback — filled only if triggered)

*(empty — the review workflow is still running; this section fills with evidence if
the synthesize stage cannot complete and complete-by-reconstruction is invoked.)*

---

### How to use this file during execution

1. Before each task: check the register in PLAN.md + relevant decisions here.
2. During each task: if a decision is contradicted by a live fact, STOP, record the
   conflict here as a new decision (append, never rewrite), then continue.
3. After each task: append one line to PLAN.md §Progress log.

---

## D-22 · LADDER COUNT RESOLVED: **69 wins** (Fusion Smash, 2026-11-01)

**Conflict raised by Prime Orchestrator:** `review-tracking/MASTER_PLAN.md` says 60 formats;
`docs/operation-clean/LADDER.md` + the live enum say 69.

**Verdict: 69 is authoritative.** Evidence (all commands run, outputs below):

| # | Evidence | Source |
|---|---|---|
| 1 | `MASTER_PLAN.md:29` §1 heading says "Target format ladder (60 formats)" — but `MASTER_PLAN.md:223` its OWN L1 task row says "`types.h`: **69 live formats**, validity table, retired-id map, new `format_compat.h`" | MASTER_PLAN internal contradiction |
| 2 | `MASTER_PLAN.md:94` §1.4 retires "GRP base `Q_G_x` (9)" — but `MASTER_PLAN.md:126-133` §2 "Rewire map" REWIRES that same family: "`Q_G_2` 2.625 → **2.00**", "`Q_G_x_K_*` (×9) → exact base", "same as their GRP base" | MASTER_PLAN internal contradiction |
| 3 | `MASTER_PLAN.md:18` G-4 verbatim: "GRP families (`Q_G_*`) **follow the identical L/M/H rule**" — L is the base; retirement contradicts the rule it cites | operator rule |
| 4 | Live enum `include/quant/types.h:146-147`: `FORMAT_ID_SLOTS = 105`, `FORMAT_COUNT = 69`; `kFormatValid[105]` marks exactly 69 ids live, and ids 37–45 (`Q_G_1`..`Q_G_24`) are LIVE | live code |
| 5 | Live `format_bpw` already carries `Q_G_2 → 2.0f` … `Q_G_24 → 24.0f` (`types.h:312-320`), matching LADDER's 69-ladder | live code |
| 6 | 69 = 10 base + 18 plain M/H + 9 GRP base + 18 GRP M/H + 14 MX, and MASTER_PLAN's own §1.1/1.2/1.3 arithmetic (28 + 18 + 14) = 60 comes from retiring the 9 GRP bases | arithmetic |

**Resolution that satisfies both documents:** keep the 9 GRP bases (LADDER.md's 69). The
§1.0 budget proof in MASTER_PLAN is still TRUE and is retained as a **design note**, not a
retirement:

> ### Design note D-22a (the real content of MASTER_PLAN §1.0)
> At `B.00` a 256-weight block has exactly `256·B` bits of budget and `B`-bit levels alone
> consume all of it — so a GRP base at `B.00` **cannot carry any per-group state**. Its
> layout is therefore the *plain base layout under a GRP name* (exactly as `Q_G_1` already
> is: `types.h:284` `Q_1 → 1.0f` and `:312` `Q_G_1 → 1.0f`, both using the same slot-sign
> codec at `block_codec.cpp`). The genuine grouping lives in the tiers: `Q_G_x_K_M` at
> `B.25` and `Q_G_x_K_H` at `B.50`.
> Consequence for L2: **the GRP base encoder must be cut down to the plain-base layout**
> (today it still calls the grouped-affine path at 2.625 BPW — see D-23).

**Trade-off accepted:** `Q_G_x` at `B.00` is byte-identical in *layout* to `Q_x` for every x.
That is not a lie (name == wire == `B.00`), but it must be **documented as a naming/API alias**
in Z3's docs pass so no one claims the GRP base is a distinct codec. If a distinct GRP base
codec is ever wanted, it requires a sub-`.00` grid, which the operator's `.0/.25/.50` rule
forbids.

**Ladder count is now frozen: 69. `FORMAT_COUNT = 69`. Any future claim of 60 is stale — this
line supersedes it.**

---

## D-23 · LIVE DEFECT found during D-22 verification (L4 is a data-corruption bug)

**Found:** 2026-11-01, Fusion Smash. **Severity: critical (silent data corruption on read).**

L1 landed (`FORMAT_COUNT` 105 → 69) but L4 did not. All four `.quant` clamp sites still use the
old predicate `wire_fmt < FORMAT_COUNT && wire_fmt != 19`:

| Site | Line |
|---|---|
| `src/codec/quant_format.cpp` | `:456` `bd.format = (wire_fmt < FORMAT_COUNT && wire_fmt != 19) ? (Format)wire_fmt : Format::Q_32;` |
| `src/codec/quant_format.cpp` | `:611` `fmts.push_back((wire_fmt < FORMAT_COUNT && wire_fmt != 19) ? (Format)wire_fmt : Format::Q_32);` |
| `src/adapters/tools/qwen35_engine.cpp` | `:32` `const Format fmt = (wire_fmt < FORMAT_COUNT && wire_fmt != 19) …` |
| `src/adapters/tools/qwen35_engine.cpp` | `:145` `t.fmt = (wire_fmt < FORMAT_COUNT && wire_fmt != 19) …` |

Because `FORMAT_COUNT` is now 69 while the id space is 105, **every valid format with id ≥ 69
silently decodes as `Format::Q_32`**. Parsed from the live `kFormatValid` table, that is
**17 valid formats**: ids `69, 71, 72` (`Q_G_16_K_M`, `Q_G_24_K_M`, `Q_G_24_K_H`) and
`91..104` (all 14 MX formats).

**Fix (L4, next task):** introduce `include/quant/format_compat.h` with `kFormatValid` as the
single truth plus `wire_format_valid()`, and replace all four predicates with it. Writer must
assert validity before write. Recorded as the first L4 sub-step.


## D-24 · Workspace rename: `code-fusion/` → `code/`, `transformers-fusion/` → `transformers/` (operator, 2026-11-12)

**Rule:** both repos were renamed because both already live inside `fusion/` ("fusion to hai hi").
The GitHub remotes follow: `origin-labs-ai/code.git` and `origin-labs-ai/transformers.git`
(old `*-fusion.git` URLs redirect; everything else unchanged). **The product/alias vocabulary is
NOT renamed** — CodeFusion, TransFormers-Fusion and TransCender stay as names (§1 of the master
plan governs). What changed is only *path-shaped* references: `transformers-fusion/…`,
`code-fusion/…`, `*-fusion.git` URLs — 93 live files swept (plan + PLAN.md + review-tracking +
operation-clean docs + all `.rea-tmp` scripts + `transformers/PROGRESS.md` + `code/arch` +
`code/payloads`). **Verbatim operator quotes, the alias-vocabulary table and historical evidence
dumps were deliberately left untouched** — rewriting a quote would falsify evidence. Full backup:
`.plan/.rea-tmp/rename-sweep-backup-20261112-182006/`.

> **Spelling update (2026-11-13, D-28):** the current product spelling is
> **`Transformers-Fusion`**; this 2026-11-12 entry preserves its dated spelling as history.

**Trace:**
- *"Saath me maine code-fusion/ ko code/ me rename kar diya hai and transformers-fusion/ ko
  transformers/ me kyuki dono fusion/ folder ke andar me hai yaani fusion to hai hi! Usi ke
  hisaab se thora-bahut origin bhi change hoga, transformers-fusion.git se transformers.git
  ho jaayega, baaki ka adress same hi hai, aise hi code-fusion.git se code.git ho jaayega!
  Keep in mind!"*
- Implementation: path sweep (`rename_sweep.py` + `surgical.py`), then **all 7 plan verifiers
  re-run exit 0** (step1 117/117·13/13 · step2 PASSED · step3 156/156 anchors 0 problems ·
  subanchors 85/85 · step5 65 checks · step6 PASSED · arxiv 67/67).

## D-25 · Effort slider: DSH plugin belongs to Sonar; Zenix port parked (operator, 2026-11-12)

**Rule:** `code/slider/effort` = `dsh-claude-effort-slider` v0.9.4 (MIT) — a **DeepSeek Harness
(DSH) plugin** (cordis.patch.yml + `dsh.client` bundle, 6-stop Low→Ultracode, 38/38 tests). DSH
== **Sonar (Plus)** natively. **Zenix (Claude Desktop)** has no cordis/slots (plain Electron +
React renderer) but *does* carry the hooks (`effortLevel`/`reasoningEffort` in main,
`thinkingBudget`/`extendedThinking` in renderer) — so a port is possible later, in one of two
shapes: **A** DOM-inject into the composer (fast, reversible, needs `ion-dist.asar` repack) or
**B** native rebuild wired into Fusion's layout system. **Operator ruling: park BOTH for now**
— *"look waisa implement karenge, Sonar me bhi implement karenge!"* then *"Dono baad me
karenge!"* → Sonar integration + Zenix port are context-only until unparked.

**Trace:** thread *Current Strike* runs 11–12 (host-mismatch quote + comment). Implementation:
none yet — parked. Next when un-parked: Sonar = plugin wire (profile bundle + registry) and
Zenix = choose A or B.

## D-26 · _archive/ = reference-only port of every deleted doc (operator, 2026-11-12)

**Rule:** all docs ever deleted from **both** repos (the 2026-11-01 `code-fusion` purge of
README/`docs/` and the earlier `transformers` history) are recovered ONCE into
`.plan/_archive/` — 288 files / ~10.6 MB: README (5,925 lines), `docs/` (38), `repo/memory/`
(15, the iron rules), `TransCender.png`. **`InNova.png` stays deleted** (operator ruling). The
archive is **reference only** — future docs get redesigned fresh ("sab bas reference ke liye
uthaa raha hu"), so this port defines the pattern for how deleted docs get archived: copy-once,
never override, keep the deletion history intact. Engine-repo identity recorded alongside:
TransFormers-Fusion, **formerly known as TransCender** (Inferno = kernel + training engine).

> **Spelling update (2026-11-13, D-28):** current spelling is **`Transformers-Fusion`**; D-30 also
> fixes the wire identity — `Transformers-FusionIDX` + legacy `TransCenderIDX` only.

**Trace:**
- *"IDEA! Bhai, .plan/_archive wo waala saara ka saara source yahaa copy kar! … InNova.png ko
  deleted hi rehne de! Jitna jo bhi files the — delete hue, sab ko yahaa uthaa ke le aa,
  kuchh bhi override bhi naa ho! … sab bas reference ke liye uthaa raha hu to uthaa le!"*
- Implementation: `.plan/_archive/` populated (Code Crash thread run 12 — archive + remotes
  completed before the run died on a provider 429; the path-sweep remainder was finished here).


## D-27 · Goal hierarchy + 1.0 BPW side goal + FP/INT research direction (operator, 2026-11-12)

**Rule:** the reading public (and any agent) misreads this project as "main target 1.5 BPW".
Operator ruling: **MAIN GOAL = the entire Fusion Superproject** (every domain, seat, track —
complete). **SIDE GOAL = MAXIMUM at EXACT 1.0 BPW** — *not* 1.5; the implemented 1.5 BPW path
is the *stepping stone*, and existing "1.5 BPW" statements stay true as *implemented-state
facts* while the goal line moves to 1.0. **New research direction (operator's same-day
research):** FP (floating-point) and INT (integer) quantization format families BOTH have
actionable work — research both. **Fact recorded:** Loop Quantization has never been
implemented for any model anywhere (2026-11-12 audit) — Track B will be the first.
Every implement-facing document carries the reminder note in the operator's own words.

**Trace:**
- *"Jo bhi ye project dekhta hai to use lagta hai ki is project ka main target 1.5 BPW hai… ye
  poora sabka doubt clear karne ke liye… Is project ka main goal to poora Superproject hai!
  Side goal me 1.5 BPW par nahi, exact 1.0 BPW par maximum achieve karna hai, sab kuchh!"*
- *"Aaj ke mere research ke hisaab se FP waale jo bhi quantization formats hai and INT yaani
  Floating Point and Integers waale unka bhi kuchh kara jaa sakta hai, ye sab note kar lo!
  Har document me! … apne words me jisse ki koi bhi agent plan waale file ko dekh karke
  implement kar raha ho to beech me ye padhe to mujhe yaad dilaaye!"*
- *"Aaj tak kisi ne Loop Quantization implement bhi nahi kiya hai, koi bhi model ka!"*
- Implementation: reminder inserted in master plan, PLAN.md, LADDER.md, PROGRESS.md,
  TODO-TREE, BLUEPRINT; telemetry DASHBOARD carries it top-of-file.


## D-28 · Product-name normalisation: `TransFormers-Fusion` -> `Transformers-Fusion` (operator, 2026-11-13)

**Rule:** the capital `F` in "Formers" is dropped everywhere in the Fusion Superproject -
`TransFormers-Fusion` becomes **`Transformers-Fusion`** - across documentation, code, build
scripts, CI workflows, benchmarks, tests, telemetry strings and archived documents.
`CodeFusion` and `TransCender` keep their names (D-24 left the product vocabulary alone;
this ruling narrows it for the engine name only). The spelling is **byte-length preserving**
(`TransFormers` and `Transformers` are both 12 characters), so file sizes, the archive
manifest's byte column and every size-derived fact stay valid.

**Wire-format safety:** the `.idx` magic moves from `TransFormers-FusionIDX` to
`Transformers-FusionIDX`. Both are 22 bytes (21 compared + NUL), so the layout does not
change, and the reader now accepts **both** spellings so that files written by earlier
builds keep decoding. The writer emits the new spelling only. The magic that would have
been broken is therefore not broken - this honours the standing ruling that the wire format
is not touched without an operator decision.

**Trace:**
- *"poore fusion/ me jahaa bhi and kahi bhi Trans'F'ormers-Fusion likha hua hai, 'F'ormers
  me to usko 'f' kardo, lower case kar do! Har ek jagah, docs se lekar code tak, jahaa jo
  bhi hai - sab!"*
- Implementation: project-wide sweep with backups (`.plan/.rea-tmp/rename-lowerf-backup-*`),
  dual-magic reader, test updated to assert the new magic and the legacy alias.

**Executed (2026-11-13):**
- 83 text files rewritten - 9 under `.plan/`, 74 under `transformers/`; `code/` needed none.
- The first sweep died with `WinError 206` (path too long) after 33,284 mirrored backups. It was
  completed with a flat, hash-named backup: `.plan/.rea-tmp/rlb-20261113-113652/` (83 entries,
  `index.jsonl` maps every rewritten file to its backup). Re-running the sweep changes 0 files.
- **Cleanup (2026-11-18):** the failed mirrored-backup tree
  `.plan/.rea-tmp/rename-lowerf-backup-20261113-105000` (628 nested levels / 33,284 files /
  6.0 GB) was removed after verifying the flat backup `rlb-20261113-113652` (83 `.bak` files +
  `index.jsonl`, 6.4 MB). Originals under `.plan/` verified intact; `.plan/.rea-tmp` is now 48 MB.
- Excluded on purpose: `.git`, `.mimosa`, build trees, `__pycache__`, `.rea-tmp` snapshots, every
  `*.bak*` / backup copy, and this file (the decision log keeps the historical spelling).
- Wire format: the writer magic is lowered; the reader keeps the pre-D-28 spelling as a fourth
  accepted magic. `tests/test_sha256_corrupt.cpp` gained `Test 6` (legacy magic still readable) -
  16/16 tests pass on a fresh Ninja + clang++ build (`build-norm/`), and `test_math` /
  `test_kernel` still pass.
- Residual scan: zero `TransFormers` occurrences outside this decision log.
- Commit status: `.plan` committed with this record. `transformers/` already carried ~69 unrelated
  in-flight changes from earlier sessions, so the rename is applied in its working tree but is
  deliberately **not** committed there - committing it would mix unrelated work into a naming
  commit. `code/` was likewise left untouched.

> **Superseded in part by D-30 (2026-11-13):** the engine `.idx` reader accepts exactly two
> engine identities - `Transformers-FusionIDX` (current, 22 B) and `TransCenderIDX` (legacy
> "formerly known as", 15 B) - plus the pre-D-28 capital-F spelling of the current magic
> (same 22 B, read-only). `SolIDX` is **not** an engine magic; it is reserved for model
> manifests. D-28's byte-length argument and the writer change remain valid.


## D-29 · Zenix-CC -> Zenix (CC suffix removed) + alias-registry duplicate cleanup (operator, 2026-11-13)

**Rule:** the native Claude Desktop seat is **Zenix** - the `CC` suffix is removed from the
product name, the folder (`windows/zenix`), the registry entries and every current-state doc.
The component folders and GitHub repos carry no `-fusion` suffix (`code/`,
`origin-labs-ai/code`; `transformers/`, `origin-labs-ai/transformers`) - reaffirming D-24 -
while the product names **CodeFusion** and **Transformers-Fusion** are unchanged (D-28).
The alias registry lists each accepted spelling exactly once; a repeated variant is a
documentation defect and is removed.

**Trace:**
- *"Zenix-CC ab 'Zenix' only reh chuka hai, CC hat gaya hai, ab dono repos me se *-fusion hat
  gaya hai ... is file me ... 2 baar 'Transformers-Fusion' repeated hai to ek hataa dena,
  aise-aise jitne bhi jhol hai sab fix kar dena!"*

**Executed (2026-11-13):**
- Master plan §1: duplicate `Transformers-Fusion` alias removed from the accepted-variants
  table and the §1.1 alias registry; a path/repo note now states that folders and GitHub
  repos carry no `-fusion` suffix while product names stay unchanged.
- Master-plan §16: the D-28 entry's "before" spellings were restored (`TransFormers-Fusion`,
  `TransFormers-FusionIDX`) after the sweep had rewritten both sides of the arrow.
- `code/scripts/rebrand/fix-zenix-cc.mjs` -> `fix-zenix.mjs`; `migrate-arch.mjs` reference
  updated; all `Zenix CC` strings removed from the tooling.
- `code/BRAND.md`, `code/arch/windows.json`, `code/arch/brand.ts`, `code/launcher/index.html`
  and `code/windows/zenix/window.json` already use **Zenix** / `windows/zenix`; the new
  `window.json` is tracked and `windows/zenix/SOURCE/` stays local-only.
- `.plan/review-tracking/FINAL_REPORT.md` and `PROGRESS.md` carry dated correction notes for
  their historical `Zenix CC` rows.
- `.plan/telemetry/gen_dashboard.py` deletion note updated to `zenix-cc -> zenix`; the
  dashboard is regenerated after the sweep.
- Historical documents keep historical spellings where they are explicitly history:
  `.plan/_archive/`, this decision log's older entries, and verbatim operator quotes.


## D-30 · Wire-magic identity: engine `.idx` accepts `Transformers-FusionIDX` + `TransCenderIDX` only; `SolIDX` is model-manifest-only (operator, 2026-11-13)

**Rule:** a model name is not an engine wire identity. The `.idx` format belongs to the engine,
so its magic is the engine's own identity:

| Namespace | Accepted | Rejected |
|---|---|---|
| Engine `.idx` | `Transformers-FusionIDX` (22 B, current); pre-D-28 capital-F spelling (same 22 B, read-only); `TransCenderIDX` (15 B, the engine's former name - "formerly known as") | `SolIDX` (7 B), `InNovaIDX` (10 B) |
| Model manifest | `SolIDX` (7 B incl. NUL), reserved and specified - no engine consumer | - |

`SolIDX` is documented as a **model-manifest magic** in `transformers/docs/MODEL_MANIFEST.md`.
`tracesol` stays as the cosmetic Plotly series name. `Sol` remains the trained model family
(`sol-4-flash`).

**Legacy names.** `InNova` (the pre-rename model family, now `Sol` / `sol-4-flash`) and
`InNovaIDX` (the pre-rename wire magic, now retired) are historical names only. They are never
current identifiers, and `InNovaIDX` stays rejected by the engine `.idx` reader.

**Trace:**
- *"ye TransCenderIDX kyu SolIDX banaa? Bhai, Seedha matlab ye tha ki Transformers-FusionIDX /
  TransCenderIDX same cheej the yaani TF = TC tha, Sol to wo model ka naam socha gaya jo ki train
  kara jaayega ya fine tune karaa jaayega, ye kya jhol ho gaya!"*
- *"InNovaIDX bhi nahi rakhna hai naa! Hame TransCenderIDX / Transformers-FusionIDX dono is also
  known as ya formerly known as bhi daal sakte hai!"*

**The defect.** The 2026-11-12 rename wave (`D-27`, "Sab rename hoyega!") treated `SolIDX` as the
new name of the `.idx` legacy magic and shipped a 7-byte reader branch. That conflated the engine
wire namespace with the model namespace, and it made old 10-byte `InNovaIDX` files unreadable.
The correct equivalence is `Transformers-FusionIDX` = current engine identity and
`TransCenderIDX` = the same engine's former name; `Sol` names the model, not the file format.

**Executed (2026-11-13):**
- `transformers/src/codec/quant_format.cpp`: removed the `SolIDX` branch; `TransCenderIDX` is the
  only legacy engine branch. Writer still emits `Transformers-FusionIDX` (22 B).
- The pre-D-28 capital-F magic is compared byte-wise (`"Trans"` + `'F'` + `"ormers-FusionIDX"`) so
  the source tree never carries the old spelling; the reader still accepts it for read compatibility.
- Reader minimum size raised to **23 B** (15 B legacy magic + 8 B header); the 15 B guard was sized
  for the retired 7 B magic.
- Every early return after ownership transfer nulls `data_` as well as `mapped_file_`; the
  22-byte-magic-only probe exposed a dangling `data_` that made `valid()` return true.
- `transformers/include/quant/quant_format.h` and
  `transformers/install_test/include/quant/quant_format.h` comments corrected.
- `transformers/tests/test_sha256_corrupt.cpp`: **Test 8** asserts `TransCenderIDX` decodes and
  `SolIDX`/`InNovaIDX` are rejected.
- Proof: `build-norm/tests/test_sha256_corrupt.exe` -> **28 tests, 0 failures, exit 0**;
  `transformers/SHA256_TEST_LOG.md` regenerated.
- Docs: `transformers/README.md` §9 and §12; `transformers/PROGRESS.md` (dated correction bullet,
  historical entries marked superseded); new `transformers/docs/MODEL_MANIFEST.md`; this entry;
  master-plan §6.1 note, §10X coverage row and §16 D-30 entry; `.plan/telemetry/TODO-TREE.md`
  T3.2 closed and T3.5 annotated.

**Why `SolIDX` has a spec but no implementation.** No model-manifest consumer exists in the tree
today - the only manifest artefacts are `tools/dataset_manifest.schema.json` and the `PackManifest`
test struct. The project rule is zero dead code and zero stubs, so `SolIDX` is documented as
**reserved**, not implemented. The first consumer must add a writer, a reader and a regression test
before the status changes to **implemented**.

---

## D-31 · Exact documentation targets: 2048 / 4096 / 6144 LOC + a 512-page DOCX and PDF (operator, 2026-11-13)

**Rule:** the three project READMEs are built to **exact** line counts, and the publishable
research package is a **512-page** document in both `.docx` and `.pdf`:

| Repository | README target | Exactness |
|---|---|---|
| `fusion/` (superproject) | **2,048 LOC** | `wc -l` must equal 2,048 |
| `code/` (CodeFusion) | **4,096 LOC** | `wc -l` must equal 4,096 |
| `transformers/` (Transformers-Fusion) | **6,144 LOC** | `wc -l` must equal 6,144 |

This supersedes the T10 mapping recorded on 2026-11-12 (which had `fusion` at 4,096 and `code` at
2,048). The operator's words on 2026-11-13: *"CodeFusion repo me 4096 LOCs ka README banega,
Transfoemers-Fusion repo me 6144 LOCs ka and Fusion me 2048 LOCs ka, exact! Bhai, mera exact matlab
exact hi hota hai."*

**Format rule.** The visual reference is
`C:\Users\thaku\Workspaces\side-projects\origin-router\README.md`: centred header with an SVG logo,
one-line pitch, emoji navigation links, `shields.io` badges (`style=flat-square`), horizontal rules,
emoji-headed sections, tables, short command snippets and a licence/credits footer. Code snippets
stay **average/minimal** - a command, a call shape or a small type, never a wall of source.

**Page rule.** The 512-page package ships as **one document, two formats**: `PDF` typeset with TeX
Live 2026 (cover page, part dividers, running headers, page numbers, tables, callouts) and `DOCX`
generated with `python-docx` from the same page-block model. Each format **must** contain exactly
512 pages; 512 is not a target range.

**Telemetry rule.** Every generator writes a machine-readable manifest (target count, actual count,
sha256, timestamp, source commit) and the dashboard gains a documentation status section. The
generators live in `.plan/telemetry/docgen/`, are deterministic, read facts from the live tree, and
refuse to write a file whose count is off by even one line or one page.

**Trace:**
- *"Jo karna hai fix wo kar de, uske baad 512 page ka .docx and .pdf banayenge isi knowledge ke
  base par!"*
- *"Code snippets average hi rahenge, minimal level!"*
- *"Mast se cover page / main page / first page ke saath banana, TeX bhi installed hai .pdf banane
  ke liye! Python bhi hai! Look wisse bhi jagah hona chahiye!"*
- Implementation: `.plan/telemetry/TODO-TREE.md` T10 (READMEs), T13.2 (512-page package), T14
  (hygiene) and T15 (verification).

---

## D-32 · L2 tier codec: additive per-span DC refinement, adaptive H width, b=24 floor (implementation ruling, 2026-11-13)

**Rule (wire).** A K-tier payload is `[L-tier payload][refinement region]`, where
`region = ceil((base_bpw + delta)·n/8) - ceil(base_bpw·n/8)` — exactly 8 B for M and
16 B for H at n=256. The region carries signed per-span DC corrections; the unit is
`span_max/div` derived from the base decode, so no scale is stored and no payload can
exceed its name. Layout is resolved from `(n, base_bpw, region_bytes)` alone
(`block_codec.cpp:2649 tier_refine_layout`), so encoder and decoder agree from the wire.

**Why additive, not the planned multiplicative gain.** The LADDER draft specified 2-bit
sub-block scale multipliers `{×0.75, ×1.0, ×1.25, ×1.5}`. A global-scale codec's
dominant residual is a per-span DC offset; a multiplicative gain cannot express an
offset at all. Additive corrections dominate at identical byte cost, and they make
`q = 0` a bit-identical fallback to the base decode — which is what turns tier ordering
into a construction guarantee instead of a measurement.

**Correction quanta** (`block_codec.cpp:2616 tier_corr_div_m`):

| Family | M | H |
|---|---|---|
| plain | `2^(B+1)`, q ∈ [-2,1] | `2^(B+2)`, q ∈ [-8,7] (or adaptive narrower) |
| GRP | `2^(B+3)`, q ∈ [-128,127] | `2^(B+4)` = `2·div_M` when adaptive width > 8 |

GRP needed one bit finer than the first cut: at span 32, `2^(B+2)` rounded every q to 0
on a Q_8 uniform block (`nz = 0/8`, gain 0.000%); `2^(B+3)` gives 0.689%. Evidence:
`.plan/.rea-tmp/probe_grp8.cpp` → `span=32 shift=10 nz=0/8 ... gain 0.000%`,
`shift=11 nz=5/8 ... gain 0.689%`.

**Adaptive H width (n=48 coverage bug).** With a fixed 16-bit GRP H field, a 3-byte H
region at n=48 funds only ONE span while M's 2-byte region funds two 8-bit spans. H
therefore skipped a span M refined and lost 17.785% on a real trained bias
(`chunk@0 n=48 M=0.22645648 H=0.266731497`, span `[32,48)` worse). Fix: H picks the
largest width in `[9,16]` (GRP) / `[3,4]` (plain) that still funds `spans_m`; if even
`bits_min` cannot, it uses the exact M layout and ties instead of losing. The H seed is
the M winner scaled by `kdiv = div_H/div_M = 2`, which is exactly representable in
float, so `MSE(H) ≤ MSE(M)` holds span by span. After the fix: `bad(H>M)=0` over all
chunks of the trained model, and `test_tier_order` reports 0 strict failures.

**b=24 float floor.** `Q_24` is the top 24 bits of an FP32 (16-bit mantissa). The
M-vs-H correction difference is ~0.03 float ULP at the span max, so the decoder's
float32 add rounds both to the same values (`corrM == corrH` bit-for-bit on all 8 spans
of the tied block; probe `.plan/.rea-tmp/probe_grp24.cpp`). Contract: strict `M < L`
everywhere, strict `H < M` for `b < 24`, per-case tie allowed at `b = 24` (4/66
measured), and AGGREGATE `H < M` strictly at every rung in both families. This is a
float-output limit, not a wire shortfall: the H payload is still 8 bytes wider.

**D-22a cap raise (contract change, not a relaxed test).** `Q_G_3` is now a
byte-identical alias of `Q_3`, so its fuzz cap must cover the plain codec's worst
measured NMSE (0.9522 on the deterministic outlier corpus). Cap raised 0.80 → 1.00 in
`tests/test_fuzz_codec.cpp:146` with the provenance comment at `:140-145`. The old 0.80
belonged to the pre-D-22a grouped encoder, which is no longer the layout under that id.

**L2d invariants pinned** (`tests/test_format.cpp`): exactly 36 invalid ids out of
`FORMAT_ID_SLOTS = 105`, invalid + `FORMAT_COUNT` == slots, the exact retired set is
invalid with `format_bpw == 0`, and `format_is_half` is false for every id.

**Evidence (commands + results):**
- `test_tier_order.exe` → exit 0; `aggregate NMSE strictly decreases at every rung and
  family`; `min relative gain b<24: M<L 0.0465%, H<M 0.0001%`; `b=24 ... 4/66 H==M ties`.
- `test_ternary_tail.exe` → exit 0; `n=1..512 store exactly ceil(1.5n/8) bytes`;
  `n=256: 48 B, 16 b scale + 368 b base-3 trits + 24 slots`.
- `test_format_audit.exe` → exit 0; 69 rows `ok`, `BPW violations: 0`.
- `test_fuzz_codec.exe` → exit 0; `69 formats, 10052 generated tensors, 693588
  roundtrips, 0 crashes`.
- `grp_proof_test.exe` → exit 0; `QG3 real-weights PSNR: 29.8756 dB (Q3 plain:
  29.8756 dB)`.
- `test_block_codec.exe` → exit 0; `ALL BLOCK CODEC TESTS PASSED!`.
- **Full gate:** `ctest --test-dir build-gate --output-on-failure -j 4` → `100% tests passed,
  0 tests failed out of 78`, `Total Test time (real) = 97.00 sec` (78 = 76 before
  `test_tier_order` + `test_ternary_tail`).
- **Full technical record:** [L2-CLOSEOUT.md](L2-CLOSEOUT.md) — scope, wire contract, both
  bugs with before/after evidence, every test assertion, files touched, and the explicit
  pending queue.

---

## D-33 · Fusion Discipline v1: PR-required professional work, comments, global docs, collaborations, colored labels (operator, 2026-11-29)

**Rule.** Every task in every repo and every collaboration follows **Fusion Discipline v1**. No
work is “done” unless it is documented, checked, and submitted through a PR; no silent drops,
fake evidence, hidden failures, secret leaks, dead code, stubs, `.git` tampering, history rewrite,
or bypassing review.

**PRs required.** No direct commit to `main`, no untracked hidden work, and no “just do it”
bypass. Every change, including docs, labels, generated files, governance changes, issue-template
changes, and collaboration-repo changes, starts on a new branch from clean `main`, links an issue
or explicit task record, lands via PR, and merges only after checks + review. Conventional Commits.
No commit, push, PR, merge, label change, issue change, remote change, destructive cleanup, or
external write without explicit user authority.

**Professional standard.** Clear scope + non-goals, evidence, exact commands + real output, no
secrets, no fabricated metrics, no silent skipped checks, no test weakening to go green, no
stale/generated drift, no silently failing checks, no dead code, no stubs, append-only
`DECISIONS.md`, honest reporting of run vs not-run / passed / failed / skipped / leftovers, and
small verified diffs. One task to 100% before the next; DoD + evidence. If blocked, say which
limit, leave checks honestly failing, and name what is left.

**Comments required.**
- **PR conversation comments:** summary, motivation, scope, tests, evidence, risk, rollback,
  unresolved questions; every reviewer comment is fixed, answered, or explicitly deferred with a
  linked issue; no silent resolve/dismiss.
- **Code comments:** required for non-obvious invariants, safety constraints, wire/persistence
  contracts, measured-quality tradeoffs, or public API constraints; no noise comments.
- **Issue comments:** required for status changes, evidence updates, blockers, scope changes,
  duplicate/stale reconciliation, operator rulings, and closure evidence; no silent state changes.

**Global documentation.** This rule is global for Fusion, `transformers`, `code`, `origin-site`,
`origin-router`, `pandacode`, `_colab`, and named collaborations. Reference once; do not fork
divergent policy. `DECISIONS.md` remains append-only. `origin-site` canonical repo:
`https://github.com/origin-labs-ai/origin-site.git`. `origin-router` external visual reference:
`origin-router/README.md`, currently stale on this machine. `pandacode` canonical repo/provenance
is not verified; `PandaCode` is also only observed as a supported harness name in vendored
third-party docs. `_colab` was not found; do not invent `_colab` contents. No secrets in docs,
labels, issues, PRs, comments, commits, logs, or generated artifacts.

**Collaboration names.** `pandacode`, `origin-site`, `origin-router`, `PandaCode`, `OriginRouter`,
`origin-labs-ai/origin-site`, `origin-labs-ai/origin-labs-ai.github.io`, `origin-labs-ai/transformers`,
`origin-labs-ai/fusion`, `origin-labs-ai/code`, `origin-labs-ai/transformers-fusion`,
`origin-labs-ai/code-fusion`, `transformers-fusion`, `code-fusion`, `Transformers-Fusion`,
`CodeFusion`, `Origin`, `origin-labs-ai`, `TransCenderIDX`, `Transformers-FusionIDX`, `SolIDX`
handling follows existing provenance/naming rules. Carry collaboration names through docs, issues,
PRs, `collaboration:*` labels, and notices; only canonical repo/pin after verification; never
invent roles; never normalize unknown provenance silently. Do not touch `.git`.

**Labels.** Every label has explicit non-default hex color; no `#BFD4F2`, no `BFD4F2`, no empty
color, no missing template label. Defaults have professional colors; custom `area:*`, `kind:*`,
`severity:*`, `source:*`, `verdict:*`, `repo:*`, `collaboration:*`, `merged-from-*`, `triage`,
`critical`, `hard`, `medium`, `light`, `research`, `tests`, etc. match templates. `triage` exists.
Stale `origin-labs-ai/transformers-fusion` issue-template URLs are invalid; use
`origin-labs-ai/transformers`. Label source-of-truth is documented; `gh label edit` /
`gh label create` changes live labels only with explicit authority; no silent skip.

**Templates.** PR + issue templates are professional and reference this rule. PR template includes
comments/addressed-review, tests, evidence, docs, risk, rollback, no-secret, discipline. Inbuilt
templates keep valid labels; `triage` is valid. Existing `origin-site` templates are preserved /
extended, not overwritten blindly. No template label may reference a nonexistent label.

**To-dos.** `.plan/telemetry/TODO-TREE.md`, `DEFECTS.md`, `FIX_QUEUE.json`, `findings_verified.json`,
`FULL-TODO-CENSUS.md`, `CATEGORIZED-TODOS.md`, `_colab`, and GitHub issues are reconciled;
no silent drop; stale/closed/already-fixed/duplicate/operator-ruling rows are explicit; generated
and vendored trees excluded unless regenerating correctly; source to-dos are not auto-closed by
issue creation. Issues are created manually, not by a hidden script, with source, evidence,
acceptance, labels, owner, PR-required, comments-required, discipline.

**Transformers-Fusion issue batch.** First issue batch targets `origin-labs-ai/transformers`,
sourced from `.plan/telemetry/TODO-TREE.md`; do **not** create issues on `origin-labs-ai/code`
or `origin-labs-ai/fusion`, do not include Code repo or Fusion repo work in that batch, no
duplicate already-open issue, no auto-close, no auto-merge. Label colors are fixed separately in
**all** in-scope repos including `origin-labs-ai/transformers`, `origin-labs-ai/fusion`,
`origin-labs-ai/code`, `origin-labs-ai/origin-site`, and verified collaboration repos.

**Trace.** User request in current thread (2026-11-29): global rule, PRs for every task,
professional work, comments required, full discipline, document globally, `pandacode`,
`origin-site`, `origin-router`, `_colab`, `triage`, `origin-site.git`, manual issues from
TODO-TREE, no Code/Fusion issue repo, label colors fixed everywhere. Plan:
`.plan/PLAN-FUSION-GOVERNANCE.md`; amendment D-33.

---

## D-34 · ExoSpanFormats: 5-bit completion family (operator, 2026-11-29)

**Rule:** base 5 joins the ladder as the ExoSpanFormats family: `Q_5`/`Q_G_5` bases (5.00)
+ tier formats — 6 formats, ids 105–110, `FORMAT_ID_SLOTS` 112. Pack: 8 weights × 5 bits
= 5 bytes exact (G-5; odd-bits g_min=8 matches the plain 8-weight span). 5-bit is the only
demand-backed missing base (llama.cpp Q5_K zone); bases 7/9/10/11/13+ are demand-less and
stay out. Full tier set per D-36 below.

**Trace:** "bas 5 bit waala family hi jaroori hai?" / "5 GB waala to kahi nahi hota" (RAM-size
analogy: industry sizes are conventional; 5-bit is the deliberate exo move) / "ExoSpanFormats
banaye and uske neeche ye waala daale".

## D-35 · Gate-Lift lifecycle: MX overhaul in-place (operator, 2026-11-29)

**Rule:** the 14 MX ids (91–104) are KEPT valid (no retire) — semantics overhauled in place
per D-43/D-38. Per-format lifecycle: **LOCKED** (valid id, writer-refuse, registry-skip in
`find_closest_single`) → **GATED** (new implementation lands, benches run) → **LIVE** (benches
pass, quarantine clears per-format, dominance eligible). Old-semantics MX payloads: orphaned
(accepted, operator-ordered); broken 2-iteration-LS allocator + old codec paths deleted
(Git preserves history). `format_is_quarantined` (91–104 only, existing) is the gate flag.
FORMAT_COUNT counts valid ids throughout (gate controls emission, not validity).

**Trace:** "MX waale ko poora change kar denge, change kya hai dono ke beech ye to bataa" /
"orphan hota hai to hone do, clear to hoyega hi" / "dead code to ham delete hi karenge, Git me
to chala hi jaayega".

## D-36 · K-shift naming: suffix alphabet {_0, K_L, K_M, K_H} (operator, 2026-11-29)

**Rule:** tier letters shift up one grid step, K_ prefix kept: base = `_0` tier (a.k.a.
`Q_B_0`; the "formerly L" designation is dropped — base is "formerly _0"), `K_L` = +0.25
(renamed from K_M), `K_M` = +0.50 (renamed from K_H), **`K_H` = +0.75 (new tier, grid
amendment)**. NO numeric decimal suffixes anywhere (`_5/_25/_50/_75` banned) in any family
(plain/GRP/MX/ExoSpan). Renames keep ids/wire (name-only): 20 K_M→K_L, 20 K_H→K_M,
14 MX `_5`→`_K_M` = 54 renames; old names become "formerly known as" aliases (non-parseable).
Applied to plain/GRP/ExoSpan/MX uniformly.

**Trace:** "L waala ab +0.25 par rahega, M waala tier ab +0.50 and H waala +0.75" /
"*_75 / *_50 / *_5 / *_25 nahi likha hona chahiye, GRP, MX; sab me bas 0 / K-Quant ke L/M/H
tiers hi chahiye" / "Q_3 ko Q_3_0 bhi bolenge as formerly known as".

## D-37 · Grid amendment: .75 joins the grid (operator, 2026-11-29)

**Rule:** D-06 grid `.0/.25/.50` extends to **`.0/.25/.50/.75`**. The mixed family occupies
all four points; uniform families occupy `.0/.25/.50` (K_H is the new uniform top tier).
Amends D-06; every wire value stays on-grid.

**Trace:** "H waala +0.75 rahega" / "har bit badhna quality me matter karega chahe wo +0.25
ho, +0.50 ho ya fir +0.75 ho".

## D-38 · MX full grid: Mixture of Extensives targets (operator, 2026-11-29)

**Rule:** MX = full-grid mixed targets per base ∈ {3,4,6,8,12,16,24} × plain/GRP = 56 total:
14 existing (renamed per D-36) + 42 new ids (111–152: `_0` ×14, `_K_L` ×14, `_K_H` ×14).
Budget per 256w block = target BPW × 32 bytes, writer-enforced (G-5; kills the old
3.78125-drift class). Region datatype menu: INT tiers + E2M1+E8M0(UE8M0)/32 + E2M1+E4M3/16 +
ternary+scale (phase-2: E4M3 values, FP16 outliers). Plus `Q_MX_1_K_H` (1.75 mixed target,
ternary/INT2 mix, 56 B/256w) per D-40. FORMAT_COUNT → 137, SLOTS → 180.

**Trace:** "8 formats merged waale MX and 16 formats waale MX bhi banaa sakte hai, 24 formats
merged waale bhi, time decide karega" / "kuchh INT values honge, kuchh E2M1, kuchh E4M3/E8M0
yaar! Chahe OCP ho ya IEEE ho".

## D-39 · Q_F8: FP8 native, both variants, ExoSpan (operator, 2026-11-29)

**Rule:** FP8 enters the ladder natively: `Q_F8_E4M3` + `Q_F8_E5M2` (ids 173–174), both
@ 8.00 BPW exact (1w = 1B), housed in ExoSpanFormats. Per-tensor FP32 scale = header-accounting
exempt (G-5 holds). Three-way head-to-head at 8.0: `Q_8_0` (INT8) vs E4M3 vs E5M2.
E5M2 native (operator override of the adapter-only ray) — extreme-range layers + Inferno
training research. CPU har-device path = software INT-emulation (native CPU FP8 only from
Diamond Rapids 2027; GB300 15 PF FP4 / 5 PF FP8). Research-open: BitNet.cpp added.

**Trace:** "Dono ExoSpan me!" / "hamaare to sab ke sab INT hai jabki mujhe sab merged and sab
kuchh me sab adaptive exact chahiye tha".

## D-40 · 1.75 = Q_MX_1_K_H mixed target (operator, 2026-11-29)

**Rule:** the 1.75 bridge is an MX mixed target (`Q_MX_1_K_H`, ternary/INT2 regions mixed to
average 1.75, 56 B/256w), NOT a uniform tier. Uniform base-1 ladder ends at `Q_1_K_M`
(1.50, pure ternary per G-2 — G-2 text updates its home name). Gate-Lift applies: LOCKED
until the mixed machinery (D-35/D-43) is proven, then benches.

**Trace:** "Option 2: 1.75 MX mixed target ... is par shift kar raha hu mai Option 1 ko".

## D-41 · Staircase Contract (operator, 2026-11-29)

**Rule:** every adjacent BPW pair in the 137-format ladder shows a measurable quality delta
(within base `_0 < K_L < K_M < K_H`, across bases, and mixed ≥ uniform at the same point).
Metrics: PPL (WikiText-2) primary + zero-shot average secondary; threshold = paired-bootstrap
95% significance AND ≥ 0.5% relative PPL improvement; scope = adjacent pairs only;
runtime = content-hash cached incremental staircheck (dirty nodes + adjacent neighbors at gate,
full sweep before contract commits; stale/unverifiable = rerun, never claimed without data).
A `staircheck` verifier joins the telemetry gate. Fail = honest gate block, never weakened
(D-19).

**Trace:** "0.25 bits ka fark bhi quality me matter karna chahiye!" / "Kar lo option C lock".

## D-42 · Dominance bar: device classes + zone baselines (operator, 2026-11-29)

**Rule:** quality claims require parity/beat vs zone baselines on 5 device classes (CPU scalar
bit-exact, AVX2, AVX-512, NEON, CUDA; Metal/Vulkan phase-later). Zone baselines: sub-2-bit →
LittleBit/STBLLM/BitNet b1.58; 2–3.75 → GGUF IQ-K/QuIP#/AQLM; 4–5.75 → NVFP4/MXFP4/GPTQ/AWQ;
6–8.75 → FP8 E4M3/INT8; FP16 anchor everywhere. Same-harness methodology enforced (2048-ctx
vs native-ctx harnesses are not comparable — codebooks research finding). Metrics per D-41;
speed/memory reported secondary. Industrial points are off-grid — nearest-point comparison
methodology documented in the bench protocol.

**Trace:** "kam cost me maximum raw power, max quality kaise aayegi" / "head to head industrial
liye to bhi dekha jaayega naa!"

## D-43 · Hybrid Edge-Seeking Adaptive Allocator (MX-HA) (operator, 2026-11-29)

**Rule:** replaces the 2-iteration-LS allocator (D-13 root cause). 4-stage parity-gated
pipeline: **Stage 1** activation-aware saliency (calibration, AWQ lineage) + greedy
budget-fill; **Stage 2** DP refinement — refine-until-no-gain on high-saliency regions
(measured quality is the yardstick, compute-capped); **Stage 3** learned router / EAIN hooks
(Grill stack). 4-level adaptivity: region / tensor / model / input (phase-3). Menus are
versioned and frozen per spec; exact byte budget writer-enforced; region maps are
self-describing → allocator evolution is wire-compatible (old files stay valid; re-encode
optional). Every stage upgrade passes parity benches (D-13 lesson: no unproven complexity).

**Trace:** "Sabka hybrid!" / "quality me on the edge chahiye, quality badhaane ke liye adaptive,
jaise ho quality badhaayega and poora adaptive bhi!"

## D-44 · Sparse-outlier channel: design note now, phase-2 implement (operator, 2026-11-29)

**Rule:** an FP16 sparse-outlier region-type is spec'd in the design notes now (wire sketch +
region-type definition) and implemented in phase-2, after mixed parity + stable staircase.
`Q_1`-family + outlier channel = the 1.0-BPW combo roadmap (SpQR/SqueezeLLM lineage;
BitNet-hybrid trend).

**Trace:** "Option 1 🔒" (design note now, implement phase-2).

## D-45 · .quant SHA256 tag (operator, 2026-11-29)

**Rule:** the `.quant` header gains a SHA256 tag computed over (format-contract generation +
payload bytes). Legacy tag-less files auto-detect → compat layer (clean reject/remap; the
D-35 orphaning rides this boundary). Integrity check is free (payload corruption = hash
mismatch). Supersedes silent id-raw-only orphaning for future semantic changes.

**Trace:** "SHA256 Tags use kar lo".

## D-46 · Q_X prefix reserved-unused (operator, 2026-11-29)

**Rule:** the `Q_X_*` prefix is reserved and unused — the Extensives architecture is delivered
by the in-place MX overhaul (D-35/D-38/D-43), not a new family. Future use: factored containers
(A5 tensor-network track) if/when wire-ized.

**Trace:** "Ham naya X waala banayenge hi nahi, MX waale ko poora change kar denge".

## D-47 · Research-open ledger is permanent (operator, 2026-11-29)

**Rule:** research never closes: LittleBit/LittleBit-2/NanoQuant, BitNet.cpp, INT+FP dual
(D-27 note), tensor-network MPS/TT (A5), codebooks (AQLM/QuIP#/VPTQ), GGUF IQ-K, AWQ/GPTQ,
MoR/routing, self-adapt cluster, NCM — all permanently open tracks with notes under `research/`
(littlebit.md, bitnetcpp.md, codebooks.md, mor.md, selfadapt.md, tensornet.md, datatypes.md,
ncm-appendix.md). Implementation follows notes; notes cite primary sources.

**Trace:** "LittleBit, BitNet.cpp, INT + FP; sabka research open rakhna hai ... Jitne bhi
researches hai wo continue karenge".

## D-48 · Mixture of Extensives = ARCH-MoE-V2 (naming) (operator, 2026-11-29)

**Rule:** the MoE-alternative paradigm is named **Mixture of Extensives**; paper tag
**ARCH-MoE-V2** with published rationale (why Extensives; MoE-family/V2 relation). The MX
family label is a NAME (mixed formats' wire label), not a brand. Concept-level names
(QuantumFusion initiative, Recursive Cognition Models category, Grill transformer type) are
separate layers from the MX wire label.

**Trace:** "Mixture of Extensives kaisa hai? Maine lock kara!" / "MX yaani mixed but ye matlab
bhi theek hai but ye brand nahi hai be, naam hai!" / "ARCH-MoE-V2 ke naam se publish karenge
paper me".

## D-49 · OPEN-RESEARCH resolved: NCM Appendix F read complete (agent-verified, 2026-11-29)

**Rule:** arXiv 2610.14162 (Next-Concept Modeling, Stanford) Appendix F read in full:
F.1.1 levels (more levels = better Gen PPL, diminishing returns), F.1.2 schedules,
F.2.1 block-diagonal attention best (1.21–1.40× alternatives), F.2.2 VQ-VAE encoder over T5,
F.2.3 loss weighting α ≤ 1, F.3 conditioning corruption (moderate improves, error-based =
future work), F.4 MBR/CFG inference boosts. Notes: `research/ncm-appendix.md`. The DSpine×NCM
merger spec (§3b.6) inherits: block-diagonal attention evidence, corruption-style training for
Inferno, MBR/CFG inference, K-from-cost-curve.

**Trace:** blueprint OPEN-RESEARCH item "NCM Appendix F.1.1/I read" — completed this session.

## D-50 · Grill Design Track opens (operator, 2026-11-29)

**Rule:** Grill transformer architecture design starts in parallel with documentation
(Option B): attention formula, delta-trigger architecture (hybrid A+B+C candidates open),
recursive KV strategy (MoR-informed: expert-choice routing + recursion-wise caching evidence),
Extensives routing (expert-choice style, Q-exit sweep = unpublished-gap differentiator),
drafts → tests → theorems (budget-exactness, staircase monotonicity, delta-patch
bit-exactness, gate-lift convergence) → ARCH-MoE-V2 paper. MoP is NOT the paradigm name —
the paradigm is Mixture of Extensives (D-48).

**Trace:** "Grill Transformers ka attention formula kya hoyega ... THESIS and THEOREMS bhi
likhenge, arXiv waala kaam bhi baaki hai!" / "maine to MoP architecture select hi nahi kiya
tha, maine Extensives waala MoE banaya tha" / "Option B: Abhi design".

## D-51 · Hybrid-by-default principle (operator, 2026-11-29)

**Rule:** wherever multiple viable approaches exist, the default is the HYBRID of all of them;
single-option selection only where benches prove a single option is best. Applies to:
delta-trigger (loss-driven TTT + importance-driven EAIN + router-driven Extensives — all
three in one pipeline, stages parity-gated per D-43), attention precision (per-head mixed),
KV-cache strategy (recursion-wise + sharing + quantised-latent — hybrid), self-cooking
trigger, cost-budget accounting, har-device kernels, the MoE/MoP/MoR space itself, AND the
research methodology (dispatched subagents + direct reads + PDF extraction + web — hybrid
research for max quality gain).

**Trace:** "MoE, MoP, MoR bhi hybrid kar de" / "un sabka hybrid rakhenge to sabse best
hoyega" / "maximum jagah hybrid se quality achieve hoti hai and us jagah par ham wahi hybrid
way hi use kara karenge and jahaa single option selection best hota hai wahaa single" /
"apne saare ke saare research ke hybrid banaa sakte hai for max quality gain".

## D-52 · F-prefix datatype naming pattern (operator, 2026-11-29)

**Rule:** Fusion's datatype labels use the F#M# pattern — industrial E#M# names get E→F:
E2M1→F2M1, E4M3→F4M3, UE8M0→F8M0; future datatypes follow the same pattern (E2M9→F2M9,
E3M8→F3M8 style). Every F-named format carries a **formerly known as E#M#** chip (docs,
wire comments, papers) so industry searchability is preserved. The bit encodings are
UNCHANGED (alphabet is public); only the label layer is ours. Applies to DESIGN-KSHIFT,
LADDER (at implementation), code labels, and papers.

**Trace:** "jaise numbering hai har format ka industrials me, jaise ki E2M9, E3M8, aur bhi
jitne hai, ham E ko F se replace kar denge and har ek ka formerly known as har format par
chipka denge! Isse hamaara bhi ek new pattern banega format naming ka".

## D-53 · Universal dominance mandate (operator, 2026-11-29)

**Rule:** EVERY Fusion format must beat EVERY industrial competitor at its BPW point —
regardless of who built it, what type/format it is, or where it sits. D-42's zone-baseline
list is the MINIMUM set, not the ceiling: any known industrial format at any point joins the
comparison set. And the mandate is exact implementation of everything decided — har ek BPW
par, koi decision chhoot nahi.

**Trace:** "maximum quality har ek format me achieve karna hi hai and har ek format me har ek
industril ko haraana hi hai, kisi ne banaaya ho, kisi bhi BPW par ho, koi bhi type ya format
ho ya kuchh bhi ho" / "mujhe maine jo bola wo hi exact implemented chahiye, har ek BPW par".

## D-54 · F#T# naming (amends D-52) (operator, 2026-11-29)

**Rule:** D-52's pattern is **F#T#**, not F#M#: industrial E#M# names map E→F and M→T —
E2M1→F2T1, E4M3→F4T3, UE8M0→F8T0; future datatypes follow (E2M9→F2T9, E3M8→F3T8 style).
Every F-name carries a **formerly known as E#M#** chip. Bit encodings unchanged; label layer
only. Applies retroactively to all Fusion labels going forward (DESIGN-KSHIFT menus, LADDER
at implementation, code labels, papers). Everything documented with this pattern — har ek
cheej.

**Amendment (same day):** the M→T part of this rule was REVERTED by the operator ("M hi
rehne de, revert kar bas utna part, doosra koi kuchh revert mat karna") — the shipped naming
is D-52's **F#M#** (E2M1→F2M1, E4M3→F4M3, UE8M0→F8M0). The rest of D-54 (formerly-known-as
chips, retroactive documentation, D-52 amendment structure) stands.

---

## D-55 · Session full-report rule in /report/ + numbered rule registry (operator, 2026-12-02)

**Rule:** From 2026-12-02, if any session (agent) does ANY work OR a set of
to-dos OR anything, it MUST produce a FULL report in `/report/` as a SEPARATE
file per session: `report/<sessionID>-<UTC-timestamp>.md`. The report records
session ID, start/end time, repo, branch, user, agent/harness, language, and
contains EVERYTHING: every input, every action/command/tool, every output/
result, every change/file, what ran + passed + failed + skipped, verified vs
inferred, honesty/limits, blockers, what is left undone, next steps, no secrets,
no silent miss. The agent must FULLY DECLARE every answer in that file (append
per turn) and give the same full report after completing. Active UNTIL
`/skip-rule` is said (e.g. `/skip-rule R-REPORT-001`); a skip itself is
recorded. No test weakening; no fake done. 

**Rule timing + indexing:** rules are recorded when created, timestamped,
appended (append-only); a complete NUMBERED registry + indexing system is
maintained (`AGENTS-RULES-INDEX.md` + `AGENTS.md`); every rule gets a stable
number; nothing silently dropped; `/skip-rule <number>` skips that rule; hard
safety lines cannot be skipped. Whole project scanned; UNVERIFIED marked.

---

## D-56 · T-KS2/T-KS3 reconciliation: D-35 LOCKED registry-skip vs registered-14 vs select_best_mix safe-default (agent, 2026-12-04)

**No test weakening; no fake. NOT my PR#43; separate; not silently conflicting.**

**Axes (keep separate, single truth each):**
1. `format_is_valid` (kFormatValid; FORMAT_COUNT=138 live, FORMAT_ID_SLOTS=180; D-34..D-40 new ids valid).
2. `format_is_locked` (D-35 LOCKED set: K_H 73-90, MX 91-153, Q_5/Q_G_5 105-110, Q_MX_1_K_H 153, Q_F8 173-174; valid id + writer-refuse + registry-skip in `find_closest_single`; LOCKED -> GATED -> LIVE; GATED->LIVE needs T-KS3 codec + T-KS4 benches + staircheck T-KS5; `format_is_locked` stays true until then; NOT cleared by this work).
3. `format_is_quarantined` (D-13; EXACTLY the 14 MX ids 91-104; unchanged; test_mx_quarantine "registered-14" intact; `get_all_mixes`==14; Q_MX_1_K_H=153 + MX full grid NOT added; Q_MX_1_K_H NOT one of the 14).
4. `format_is_mx` (91-104) / `format_is_mixed`; `format_is_grp`; `format_base_bits` (D-34/D-38 ladder truth; K_H keeps base width, wire +0.75; `format_base_bits(Q_1_K_H)=1`, `Q_MX_1_K_H=1`, `Q_5_K_H=5`, `Q_G_5_K_L=5`, `Q_F8=8`).
5. `format_codec_available` (T-KS3; honest wired `quantize_block_all`/`dequantize_block_all`; separate from LOCKED + quarantined; NOT a dominance claim).

**T-KS2 (registry):** new K-shift ids registered in `RegFormat` (appended; existing ids stable; `RegFormat::Q_MX_*_K_M` 14 MX names kept; NOT colliding with Format ids): K_H plain 9 + K_H GRP 9 (+0.75); Q_5/Q_5_K_L/Q_5_K_M/Q_5_K_H/Q_G_5/Q_G_5_K_L (D-34; NOT Q_G_5_K_M/K_H); Q_MX_1_K_H (D-40); Q_F8_E4M3/Q_F8_E5M2 (D-39). `format_to_regformat` no longer silently maps new ids to Q_32; `regformat_to_format` inverse; `format_is_locked` not widened; `format_is_quarantined` not widened.
**D-35 LOCKED registry-skip vs test_mx_quarantine(registered-14):** `find_closest_single` now SKIPS `!format_is_valid` + `format_is_locked`; `format_is_quarantined` NOT consulted there (D-13 separate); test_mx_quarantine (exactly-14, ids 91-104, non-MX not quarantined, retired not quarantined, registry-14) still passes. **Honest safe-default:** if no registered non-locked single matches, fall back to Q_32 (lossless), never a locked/writer-refused/codec-less format; registration != eligibility.
**select_best_mix safe-default:** `select_best_mix` operates on the MX tables only (`get_all_twi_mixes`+`get_all_four_mixes`==14; twi empty); data-driven pick under hard claimed-BPW budget, else nearest effective-BPW `get_four_mix`; currently returns a quarantined MX14 mix; test_quant_mix pins Q_MX_3_K_M/Q_G_MX_3_K_M; NOT changed to skip quarantined (would break pinned contract + safe-default); new K-shift singles are NOT added to `get_all_singles`/mix tables; `format_is_locked` not consulted there; D-35 registry-skip is `find_closest_single`-only. D-41 mixed>=uniform / dominance NOT claimed (T-KS4/T-KS5).

**T-KS3 (codec; separate; NOT Inferno; no commit/push/merge; no test-weakening):**
- **K_H +0.75** `k_tier` K_H=tier3 + `tier_delta_of`=+0.75; was tier2 +0.50; `k_tier`/`tier_delta_of` now {+0.25 K_L,+0.50 K_M,+0.75 K_H} (+0.75, not only +0.25/+0.50). `tier_refine_*` K_H>=2 paths unchanged; ordering `MSE(K_H)<=MSE(K_M)<=MSE(K_L)<=MSE(L)` holds; `kCaps` K_H = conservative (not loosened); strict L<M<K_H NOT separately pinned in test_tier_order (test_tier_order checks K_L<K_M; K_H ordering verified in test_fuzz measured NMSE; honest note).
- **Q_1_K_H 1.75** id73 LOCKED: honest codec Q_1 base + K_H +0.75 refine = 56 B/256w = `block_claimed_bytes`. NOT Q_1_K_M ternary 1.50 (D-02). (D-40 says uniform base-1 ladder ends at Q_1_K_M 1.50 and 1.75 bridge = Q_MX_1_K_H NOT uniform Q_1_K_H; honoring both: Q_1_K_H id73 honest 1.75 wire; Q_MX_1_K_H id153 separate. **Not silently conflicting; flagged.**)
- **Q_MX_1_K_H 1.75 (D-40):** id153 LOCKED. NOT true 4-tier quad_mix (1.75 cannot fund 2-bit tier map + scales; quad_mix needs >=3.5 BPW; see quad_mix_guard). Honest wire = Q_1 base + K_H +0.75 = 56 B/256w; NMSE <= Q_1-K_H class; **true ternary/INT2 mixed-region semantics = D-43/T-KS4 NOT claimed.**
- **MX full grid (D-38 ids 111-152 + GRP):** registered in RegFormat; `quad_mix_*`-based true mixed NOT implemented; honest fallback `quantize_block_all`/`dequantize_block_all` route `Q_MX_*/Q_G_MX_* _0/_K_L/_K_H` to matching uniform `Q_*`/`Q_G_*` K-tier at IDENTICAL claimed BPW + exact `block_claimed_bytes` + proven NMSE; **NOT claiming true 4-tier mixed-region or D-41 mixed>=uniform or D-42 dominance; LOCKED + no dominance; T-KS4 pending. Honest note, not silent.** (Corrected my own interim `quad_mix` mapping which produced garbage NMSE for Q_MX_3_0@3.0; not test-weakening.)
- **Q_5 (D-34):** previously `quant_lattice(...,5,...)` produced 8.00 BPW vs claimed 5.00; now honest `quant_q5`/`dequant_q5` exactly ceil(5n/8) (8w=5B; per-block absmax-LS FP16; 32-level uniform; 16 slots 4-bit funded). Q_5_K_L/M/H + Q_G_5 + Q_G_5_K_L. NOT Q_32 fallback.
- **Q_F8 E4M3/E5M2 (D-39):** honest raw FP8 1B/weight 8.00; reuse `quant::math` fp8; per-tensor scale header-exempt (not implemented as per-block; NOT claimed); NaN->0; decode finite. CPU INT-emulation semantic; no hardware claim. (D-39 wire ruling still open upstream; honest wire here.)
- **kCaps** (test_fuzz_codec): rows for every live id incl K_H, Q_5, Q_F8, MX14, MX full grid, Q_MX_1_K_H; caps conservative measured + headroom; NOT loosened; no test weakening; test_fuzz PASS 138 + hierarchy + budget + structure.
- **budget `block_claimed_bytes`=ceil(format_bpw*n/8);** payload<=claimed always; byte-exact where construction guarantees; K_H byte-exact; Q_5 exact; Q_F8=n; Q_1_K_H/Q_MX_1_K_H=56@256; test_wire_budgets PASS; no +1 tail allowance.
- **NMSE hierarchy** `MSE(K_H)<=MSE(K_M)<=MSE(K_L)<=MSE(L)`, mixed>=uniform NOT over-claimed; per-family caps; test_tier_order PASS; test_fuzz hierarchy PASS. Staircase D-41 T-KS5 NOT claimed.
- `format_codec_available`=true for all live ids now; honest MX-mixed-pending + LOCKED documented; NOT dominance.

**Conflicts (not silently merged; repo says live code wins; flag for reviewer; NOT my PR#43):** D-40 Q_MX_1_K_H vs Q_1_K_H id73 both 1.75 (distinct; honest); my honest-MX-grid uniform-K-tier reuse vs D-38 true-mixed (documented; T-KS4); `format_is_mx`/`format_is_quarantined` 14-only vs MX full grid LOCKED-not-quarantined; `format_is_locked` not cleared; `test_tier_order` K_L<K_M vs K_H (K_H not pinned there); pre-existing uncommitted `src/codec/mx_ha.cpp` (untracked) had `])` typo at stage4 line blocking fresh rebuild; I made a minimal `])->]]` fix (flag; not my feature); NOT Inferno. **No commit/push/merge.**

---

## D-57 · Honestly-complete completion order semantics (operator, 2026-12-05)

**Rule (operator, AutoClaw session, 2026-12-05):** when the operator orders work to be
"complete(d)", the order means HONESTLY COMPLETE: the finished, verified thing is delivered —
never a partial state dressed as done, and never "honestly blocked" used as a substitute for
finishing what is finishable. Stopping short is allowed ONLY for genuine hard blockers at
high/critical priority — e.g. CUDA verification without an NVIDIA GPU, staircheck's real-PPL
sweep without real weights + WikiText-2 — and the blocker must be named with evidence; the
moment it clears, work resumes to completion (no new order needed). Honesty is never waived:
no fake green, no test weakening, no silent drops — completion is achieved BY real
verification, not claimed around it. Strengthens R-ACT/R-REPORT; consistent with R-HARD-008.
Cross-repo: Fusion, transformers, code.

---

## D-58 · LOC-expansion quality rule (operator, 2026-12-05)

**Rule (operator, AutoClaw session, 2026-12-05):** LOC counts may and should grow when the
growth buys real quality/completeness: build every feature to the best possible version, add
everything that improves it, and skip nothing that belongs. Every added line must earn its
place: no stubs, no filler, no dead weight, and no unrelated junk added to inflate counts; a
line with no benefit is not added — instead add what improves the result. LOC expansion on
one feature stops only when nothing remains that would make it better. Unrelated features
never justify LOC growth. Applies to every task in every repo (Fusion, transformers, code,
collaborations). Cross-ref: R-HARD-008 (no fake), cleanliness goal (AGENTS §2).

---

## D-59 · Operator ladder-completeness spec: MX on every base 1/2/3/4/6/8/12/16/24, plain + GRP, mixed + plain (operator, 2026-12-05)

**Operator spec (AutoClaw session, 2026-12-05):** the K-shift ladder must give EVERY base in
{1, 2, 3, 4, 6, 8, 12, 16, 24} the complete family set — plain/normal `Q_*` (already live for
all bases with GRP twins) AND MX variants in plain/normal and mixed flavors, each with its
GRP/G twin. Live-ladder gaps verified against `.ztmp/ladder.json` (source types.h):
- **no `Q_MX_2_*` anywhere** (base-2 MX entirely missing);
- base-1 MX exists only as the mixed `Q_MX_1_K_H` (id 153) — no `_0`/`_K_L`/`_K_M` points, no GRP twin;
- the K_M family (91–104) and full grid (111–152) cover bases {3,4,6,8,12,16,24} only.

**Adopted delta (amends D-38 base set; resolves D-40 direction):** append a fresh family-major
id block AFTER 175 (no renumbering of existing raw ids — D-45):
- base 1: `Q_MX_1_0` 1.00, `Q_MX_1_K_L` 1.25, `Q_G_MX_1_0` 1.00, `Q_G_MX_1_K_L` 1.25,
  `Q_G_MX_1_K_H` 1.75 (GRP twin of the mixed 153, which doubles as the base-1 K_H MX slot);
- base 2: `Q_MX_2_0` 2.00, `Q_MX_2_K_L` 2.25, `Q_MX_2_K_H` 2.75 + GRP twins (same BPWs);
- K_M family: `Q_MX_1_K_M` 1.50, `Q_MX_2_K_M` 2.50 + GRP twins.
**= +15 formats → target FORMAT_COUNT 153, FORMAT_ID_SLOTS 195.**
Open alternative noted (operator may override): a separate uniform `Q_MX_1_K_H` distinct from
the mixed 153 (+1 → 154).

**Wire-budget honesty (implementation constraint):** at 256w, 1.00 BPW = 32B and 2.00 BPW =
64B with ZERO bytes left for per-group scales — so the `_0` points at bases 1/2 need either
shared/global exponent storage or the D-40 mixed ternary/INT2 machinery with exact per-format
byte budgets (1.75 = 56B/256w precedent). Every new format gets a D-40-style exact budget; a
genuinely un-implementable on-grid point is returned to the operator with options — never
silently dropped or silently off-grid.

**Implementation = next T-KS wave items** (types.h tables → ladder regen → registry → codec
incl. 1-bit/2-bit MX mixed machinery → kCaps/tests → docs). This ruling also resolves the
137-vs-138 jhol direction: the reconciliation report regenerates against the new total, and
D-40's "uniform base-1 ends at 1.50" is superseded by the mixed-153-doubles-as-K_H-slot
resolution above. Conflicts noted, not silently merged.

---

## D-60 · G-SHIFT + MX-SHIFT planned implementation waves (operator, 2026-12-05)

**Rule (operator, AutoClaw session, 2026-12-05):** two additional format-shift waves are
declared and recorded NOW so nothing is silently dropped: **G-SHIFT** and **MX-SHIFT**, to be
implemented **after the current wave completes** (operator timing: "after sometime").
Operator-defined names; the exact scope/spec is the operator's call at wave start — recorded
as PLANNED, not designed: no invented spec, no premature implementation, no silent drop.
When the operator opens a wave, it gets its full decision entry + DESIGN doc + T-KS-style
tasks per R-KSHIFT conventions. Until then they remain open items in the plan registry
(also tracked in AGENTS-RULES-INDEX R-FUTURE).

---

## D-61 · Quality Iteration wave - universal quality floor + monotonic ladder (operator, 2026-12-05)

**Rule (operator, AutoClaw session, 2026-12-05):** a dedicated **Quality Iteration** wave
(still pending) covers EVERY format in the ladder (target 153 after D-59):
- **Floor:** every format - including the worst (1 BPW family) - must deliver **~94%+ quality**
  (working metric: quality% = 100 − NMSE% under the established per-format cap metric; floor
  ⇒ NMSE cap ≤ ~6). Operator may redefine the metric (e.g. PPL-retention) at wave start.
- **Ceiling:** up to **~99.99%+** for high-BPW formats (existing caps already reach 1e-5 range).
- **Monotonic ladder:** EVERY single format step - every +0.25 BPW increment - must show a
  measurable quality difference (strict improvement); no flat spots, no regressions anywhere.
  Extends the existing per-family MSE hierarchy pin (test_tier_order) to a whole-ladder ordering.
- **Toolbox to hit the floor at 1 BPW:** fusion-imatrix saliency allocation, Hadamard rotations
  (PrismML machinery + QTIP §6b research), optimal per-group scale search, mixed tiers. Floor is
  aggressive; it is **measured, never claimed** - if a point cannot reach 94% honestly, it
  returns to the operator with measured options.
- **Interaction with scale budgets (MX-SCALE-BUDGET-PLAN.md):** mixed `_0` designs (group
  downgrades) must be saliency-guided (imatrix) so global monotonic ordering still holds -
  e.g. `Q_MX_2_0` (2.00, mixed) must still measure strictly better than `Q_MX_1_K_H` (1.75).
- **Status:** PLANNED wave (no premature implementation); acceptance criteria fixed in
  `QUALITY-ITERATION-PLAN.md`; runs after/with the T-KS3 codec wave and staircheck.
- **Amendment (operator, same session 2026-12-05, firm):** the earlier "floor at 1.25 instead"
  fallback is **REJECTED** — the ~94% floor is HARD at EVERY format including exactly 1.00 BPW.
  Physics stated openly: straight PT reconstruction is bound by rate-distortion (≈2.03 bits for
  94% Gaussian-like; 1-bit scalar ≈ 75% max) — so the sub-2-BPW floor is delivered via **QAT
  through the INFERNO training engine** (BitNet b1.58 precedent) and measured at MODEL level
  (staircheck PPL/task retention), with PT reconstruction caps reported honestly alongside.
  Dual-track measurement locked in the plan doc; no silent weakening, no fake.

---

## D-62 · Sunforge — Genuine Native Low-Bit Pre-training (operator, 2026-12-05)

**Rule (operator, pasted methodology artifact, AutoClaw session 2026-12-05):** the model trains
**natively at ~1.75 / ~2.00 BPW from initialization** — this is **NOT QAT and NOT PTQ**:
- **No FP16/FP32 master-weight copy** — no hidden shadow copy; the trainable parameter
  representation stays native low-bit end-to-end.
- **No fake-quantization QAT stage** ("we are always honest" — no simulated low-bit pretending).
- **No FP pre-training followed by compression** — no conventional PTQ pipeline; the standard
  train-FP-then-quantize flow is REVERSED (train native low-bit directly).
- Forward pass consumes the actual encoded low-bit weights; updates operate on the native
  representation; **persistence preserves the native representation** (→ D-63 `.qckpt`).
- Gradients/optimizer calculations MAY use higher numerical precision — that does not make the
  parameter representation FP; a hidden full-precision master copy WOULD violate the methodology.
- **Amends D-61 / R-QUAL-006:** the sub-2-BPW quality-floor mechanism is **Native Low-Bit
  Pre-training (Sunforge)**, NOT fake-quant QAT. BitNet (JMLR 2025) is precedent for from-scratch
  low-bit training but NOT proof of this stricter no-master-weight methodology (its documented
  implementation uses FP trainable weights + STE) — honest distinction per the artifact.
- Hard research problem: an optimizer that learns while directly updating discrete low-bit
  parameters — **demonstrated experimentally, never assumed**. TRC (TPU Research Cloud) proposal
  description recorded verbatim-intent: "Sunforge investigates genuine native low-bit
  pre-training, where model parameters are initialized, represented, optimized and maintained
  directly in low-bit form, without conventional fake-quantization simulation or full-precision
  master-weight copies." Describes the proposed methodology, NOT a demonstrated result.
- Status: methodology DECLARED + recorded; discrete-optimization research = open (measured, not
  assumed). Also corrects the earlier "beta post-training" framing: the ladder/quality evaluation
  runs against the natively-trained model — the pipeline is the reverse of the standard flow.

---

## D-63 · Checkpoint file format = `.qckpt` (operator, 2026-12-05)

**Rule (operator):** training checkpoints save as **`.qckpt`** (operator-chosen extension).
- Per D-62 persistence principle: a `.qckpt` checkpoint **preserves the native low-bit
  representation** — no FP master-weight copies inside.
- Family: sibling of `.quant` (QUA1) + the `.idx` integrity-index magics
  (`Transformers-FusionIDX` / `TransCenderIDX`); `.qckpt` gets its own magic + D-45-style SHA256
  integrity treatment at implementation.
- Detailed wire spec (header, state layout: native-representation weights + optimizer state +
  training metadata + resume semantics) = **TBD at implementation** — decision recorded now so
  nothing is silently dropped; no invented spec beyond the operator's ruling + the D-62
  persistence principle.

---

## D-64 · OPEN RULING: D-41 adjacent-pair ≥0.5% bar at high BPW (operator, 2026-12-05 — unresolved)

**Recorded OPEN (operator: "isko fix karenge baad me; document kar do"):** the D-41 staircase
requires ≥0.5% relative-PPL improvement on EVERY adjacent pair; at the ladder's top
(e.g. 23.75→24.00 BPW) a 0.5% PPL improvement is likely unsatisfiable even with perfect data —
the staircase can never go green at high BPW under the bar as written. Options on the table:
keep 0.5% everywhere / scope the bar per-family / define a smaller bar for high-BPW pairs.
**Status: OPEN — operator will rule later; the verifier stays honestly RED until ruled + real
data; NOT weakened silently (R-HARD-008).** Also: `FORMAT_LADDER=137` in staircheck.py is
D-38-era; when D-59 lands (target 153) the constant + sweep scope get reconciled with it.

---

## D-65 · Sunforge flagship scope declared (operator, 2026-12-06)

**Rule (operator, executive-summary artifact pasted 2026-12-06, filed verbatim as
`.plan/docs/operation-clean/SUNFORGE-EXECUTIVE-SUMMARY.md`):** Sunforge flagship scope is
DECLARED as a provisional planning target (NOT implemented, no compute procured, no weights exist):
- Two model products under the Sunforge project: **Claude Haiku 5** (public, safety-first) and
  **Claude Luna 5** (enterprise/internal, gated IAM + audit). "Claude"-prefixed names are
  operator-chosen project names only — NOT an Anthropic endorsement or trademark use
  (disclaimer recorded in the artifact; public materials must carry it).
- Architecture target: ~3T sparse MoE, 48 MoE layers x 64 experts = 3,072 experts, Top-1-4
  routing (average Top-2, ~96 experts/token aggregate), expert-choice-style routing with
  residency/prefetch management; dense/sparse parameter split TBD by experiment (provisional).
- Token budget PROVISIONAL: 128T / 192T / 256T scenarios (operator finalizes later; compute
  per artifact formula ~6 x N_active x tokens; TRC covers prototyping only — flagship training
  needs a dedicated cluster, not procured).
- Stealth development: confidential until independent evaluation + safety gates pass; Haiku
  public reveal only after gates; Luna internal/vetted partners only. Human-data-first triple
  pipeline (opt-in conversations, real-world execution projects, scientific discovery records;
  provenance-tracked, privacy-filtered), heavy RLHF/post-training, offline batch updates only
  (no live end-of-turn weight updates).
- Low-bit honesty line: surrogate options discussed in the artifact (e.g. higher-precision
  forward/backward with quantized updates) are RESEARCH HYPOTHESES inside the artifact;
  **D-62 remains binding** (native ~1.75/~2.00 BPW from initialization, no FP master-weight
  copies, no fake-quantization QAT) unless the operator explicitly amends D-62. The `sol-4-flash`
  ruler model (4B, 1.5 BPW; MASTER_PLAN NEW-3) precedes flagship scale-up; DeepSeek V4.1 Flash
  is the benchmark reference (NEW-2).
- Status: scope DECLARED + filed; implementation, compute procurement and trademark clearance
  are open/future waves. No performance claim is made or implied.

