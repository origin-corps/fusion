# Claude Code session archive — 2026-12-11 to 2026-12-31

Full-details record of every Claude Code session in this workspace except the
OriginRouter/Pull Spark session, which the operator excluded by explicit order.
Compiled 2027-01-01 from the exported transcripts
(`session-export-*.zip` in Downloads) and the app's session index.

Session lineage in the app: five of these sessions are forks of one lineage that
started on 2026-12-11 ("Hi!" → "Hinglish bol be!"). Three of them are
byte-identical copies of the same conversation (see §2). The two substantive
lineages are **Crunchy Spark** and **Furrious/Glorious/Draft** — one grew into
the 2026-12-26→31 run, the other into the 2026-12-14 cleanup run.

| # | Session (app title) | ID suffix | Span | Taxonomy |
|---|---|---|---|---|
| 1 | Crunchy Spark (aka Furrious → Glorious → Crunchy) | `1f53e649` | 2026-12-11 → 12-31 | The live trunk: migration, CI, UI/Glory, audits |
| 2 | Side chat forked from Glorious Spark | `e6ea61c1` | 2026-12-11 → 12-14 | Authors rewrite, stale links, docs structure |
| 3 | Side chat fork `glorious-spark-fork-4` | `e051319b` | 2026-12-11 → 12-28 | glory-ui repo fix + Glory branding start |
| 4 | Side chat fork `glorious-spark-fork-3` | `5f89e4c5` | same | Identical copy of #3 |
| 5 | Side chat fork `glorious-spark-fork-2` | `562231ff` | same | Identical copy of #3 |
| 6 | `furrious-spark-fork` | `8f13b087` | 2026-12-11 → 12-12 | Pre-rename twin of #1's early days (PR #47 saga) |
| 7 | `glorious-spark-fork` (2026-12-10) | `8bfa9cb9` | 2026-12-10 | Codec R-1 chunk: 93/93 ctest, fuzz |
| — | **Pull Spark** (worktree `serene-spence-1533f0`) | `4e5a8141` | — | **Excluded by operator order (OriginRouter)** |

---

## 1. Crunchy Spark — the trunk (163 human turns, 278 messages on the app index, 10,502 transcript blocks)

App-side title history: **Glorious Spark → Furrious Spark → Crunchy Spark**.
Model: claude-fable-5-2, effort max, permission mode bypassPermissions.
PRs opened in this session: transformers#51 (labeler probe, closed),
transformers#52 (pr-target probe, closed). Branch touched: `main`, `master`,
`hotfix/labeler-validate`, plus worktrees under `.ztmp/`.

### 1.1 Timeline

**2026-12-11 — Migration landing.**
Starts with "Hi!" / "Hinglish bol be!". The session inherits a running six-agent
swarm (CI, Archs-A, Archs-B, MTMD, Bonsai, I-5) plus Draft Spark doing the
153-format wave. Live bucket accounting given to the operator:
ledger 814 open / 992 rows (630 proven-blocked, 180 hardware-gated, 12
grammar-banned), Archs ~28 pending builders of 186 catalog (129 implemented,
27 excluded, Gptj enum-only, 1 sentinel), one executor-crash bug
(`test_arch_executor` argsort_top_k), MTMD bespoke-family proofs in flight,
Bonsai Hadamard un-rotate the last item, CI 33 fail / 3 pass / 2 skip with
~6-7 root causes, I-5 two defects + Vulkan.
Honest limits stated: Bonsai 27B executed inference is deterministic
(hash `ED1B8564…`) but **garbled text** because prism.hadamard weights were not
un-rotated; GPU/TPU execution unproven; EXL2/QTIP proven-blocked (no packing
spec in `.ref`); grammar banned until final phase.
CI round 2/3/4 fixes: `unix.h` include (`fusion_common.cpp:38`), README stale
counts, MSVC near/far macro, executor stub wiring (TC=OFF), clang-format scoped
gate, editorconfig, `std::logf` `<cstring>` include, macOS generic byte-sink in
`model_slot_sched.cpp`, docker same-error-as-logf (no separate fix needed).

**2026-12-11 15:38 — Direct push to `main`.** Operator ordered "direct main par
push kar and PR close kar, PR merge nahi karna". A fast-forward push of 460
commits landed PR #47's branch tip on `main` (`3cf6b52`) and GitHub
**auto-marked PR #47 as MERGED** by its default behavior. Operator reacted
angrily; the honest accounting (no merge commit, only `git push …:main`) was
given and the operator chose "Rehne de" — nothing reverted.

**2026-12-15 → 12-18 — Grammar OOM saga (10 rounds of CI).**
CI rounds R1-R10 listed in the transcript: MSVC macros, executor TU, server
workflow, POSIX headers, UTF-8 encoder, Json box, `isatty`/`<unistd.h>`,
`std::find`/`<algorithm>`, doc newlines, README counts, `return out;` UB,
duplicate `wstring_to_utf8`, OOB activation array, per-platform PSNR pins,
allocator-generic helpers, portable `std::log`, POSIX path joins (29 sites),
ws2_32 link on MinGW, and the decisive change **bare `-j` = unlimited →
`-j2` cap in every workflow** (runners were OOM-killed).
`test_grammar_integration` diagnosis chain, evidence-first:
monolith → hang at "required props"; hypothesis of exponential stack frontier
(3^8 nullable `space` ambiguity); per-section split (8/9 sections green in
seconds); the split proved `json_schema` alone is the culprit; instrumentation
markers showed the process died before printing; per-case subprocesses made the
suite finish; final named cause `test_grammar_integration_schema_22`
= **127 nested arrays**; depth probe showed `lv=60 → std::bad_alloc` on a
1698-byte JSON — a recursive `JsonValue` destructor/copy stack overflow, not
heap exhaustion; class-level fix (stop double-storing `obj` map + parser depth
cap 128 → 256), and with the fix **every leg green** including the gcc-15 ASAN
leg (~1h27m). Operator's standing order recorded: **never cancel any CI run**
and **never run the heavy grammar test locally, only in CI**.

**2026-12-18 → 12-26 — Quiet stretch and labeler.** Pull Request Labeler was
`startup_failure` 8/8; probe workflow proved the org blocks
`pull_request_target` at startup (an empty echo-only probe also failed).
Labeler moved to `pull_request`, went green, labels landed. Final CI state
`d0e4b70c`: all 7 workflows green.

**2026-12-26 — HF cards.** Uploaded `claude-haiku-5`, `claude-luna-5`
(honest placeholders — planning target, not implemented, no Anthropic
endorsement) and `CyberSecurity`, `HackMe` (purpose + empty-state + licensing).
README Space, arXiv, ModelDemo explicitly parked for the operator's manual
instructions (memory rule: HF content only as dictated).

**2026-12-28 — glory-ui repo fixes.** Default branch flipped to `master`,
`main` deleted after merging its only unique commit (`90dd398b`, README rename
to Glory-UI) into master (`ff69a87`); org-admin token used via `gh auth login`
device flow. Then Branding Day: `apps/chat-glory`, `lib/glory-ui` (later
renamed to `apps/chat`, `lib/ui`), packages `@origin-corps-team/chat-glory`,
`chat-glory-cli`, `glory-ui`, `glory-voice`, `glory-harness`,
`glory-huggingface`, `glory-demo`, `glory-brand`; `TRANSFORMERS_*` → `GLORY_*`;
Bonsai-2.5 display name fix; Greeting "Hello There" → "Hey!" with exclamation
marks; tab title "Glory UI".
`apps/code-glory` was built, then deleted on operator order and rebuilt later
as `apps/code` (Claude-Code-style right panel: Changes, Files, Terminal, Side
chat, Background tasks, Browser → later trimmed to Changes/Files/Background
tasks). Tools family: engine read/write/edit, glob, grep, shell, background
task, get_info; app-side web_fetch, web_search, spawn_subagent (Ultra),
todo_write, notebook_edit. Reasoning ladder Low→Medium→High→Extra High→Max→Ultra
(Off/Default removed). `/` menu with Commands + Skills (985 skills baked from
the `code` submodule). Effort slider ported from `fusion/code/slider/effort`
(Svelte 5, 28px track, 26×32 knob, Ultra right-to-left dissolve).
OriginFonts mandated everywhere (OriginSans/OriginSerif/OriginMono).
Live localhost stack verified repeatedly: engine :9931 (tiny.quant), Chat
:5180, Code :5181.
Operator correction recorded: Models page must NOT be deleted (project is
model-based) — only big models, use tiny.quant/test.quant; 14 GB RAM OOM-kills
Bonsai 27B (7.9 GB + overhead).

**2026-12-29 — History rewrite #2.** Root commit "chore: initial commit -
repo recovery snapshot" → "Initial commit"; all 897 commits get
`Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>` trailer; force-push
main + all tags; local backup `backup/pre-rewrite-20261229`; fusion pin
`d1ee5bc8`.

**2026-12-31 — Release, Kaggle, audits.**
- Glory UI **0.0.1** released from GitHub: one image
  `ghcr.io/origin-corps-team/glory-ui:0.0.1` serving both apps (chat :3000,
  code :3001), plain `0.0.1` tag (no `v`), `docker-release.yml` builds on any
  version tag. Old `glory-ui-code` package deleted after operator granted
  `delete:packages`.
- README count-refresh fix: marker pair `<!-- count-refresh: ignore -->` /
  `<!-- count-refresh: end -->` so historical lines stay; CI fully green
  (`bcba5319`: 9/9 workflows).
- Release notes: UI DOWNLOAD section fixed (duplicate DISABLED heredoc removed,
  `f10e07f3`) and moved to the last section (`06be869d`); asset count verified
  40/40 (the 19 was mid-upload timing).
- Kaggle backends track: `kaggle/backends-test.ipynb` + kernel-metadata pushed
  (`ad21823b`); operator supplied `kaggle.json`; T4 x2, CUDA 13.0,
  driver 580.178.04, 30 h quota. **v1-v11 debugging chain** (18 iterations,
  evidence-first):
  - v1: engine reports "No CUDA GPU/Driver" despite a real T4 → embedded PTX
    `.target sm_30` rejected (CUresult 218 = INVALID_PTX), driver chain fine.
  - v3: per-stage diagnostics added (`init failed at <stage> (CUresult=N)`).
  - v4: standalone probe (`kaggle/cuda-probe.c`) proved `cuInit`,
    `cuDeviceGet`, `cuCtxCreate`, trivial PTX load all succeed; engine's own
    600-line blob fails at every ISA header.
  - v5/v6: per-kernel split probe → 11/17 kernels invalid by name.
  - v7: hypotheses `%rN` reuse and `.shared` placement — both wrong.
  - v8: minimization probe — even a 10-line relu fails; structural.
  - v9: exact-vs-exact — **`%ntid.x` was removed by CUDA 13**; every failing
    kernel used it, every passing kernel did not.
  - v10: elementwise kernels hardcode 256; reducers/MoE take explicit `.param
    .u32 BS`.
  - v11: `%tid` via-mov + serial reducers → **0/17 invalid**;
    `GPU_CUDA live gemm max-abs-err 1.19e-07 (tol 1e-3)`, relu bit-perfect,
    128³ gemm 16-18 GFLOPS on T4; GPU_OPENCL also available. First real GPU
    execution of the engine in project history.
- Security audits (operator: one subagent at a time, 7 & 8 whole-repo, target 8
  now, 9-12 after full completion):
  - Audit 1 (wire validation) — done earlier, 4 fixes + regression.
  - Audit 2 (MX quarantine) — subagent verdict **BYPASSED**, 6 gaps; all fixed
    (`dd63f2fe`): writers refuse quarantined ids, import default non-MX,
    planner/select_best_mix/get_four_mix never return quarantined, bench
    verdicts SKIP unmeasured rows, enforcement assertions in gate (379 tests),
    full non-tc suite 168/168.
  - Audit 3 (JIT codegen) — 9 findings incl. 2 critical: SIMD attention
    emitter never compiled (`_mm256_float`, nonexistent intrinsics);
    `apply_template` C++ source injection sink. Fixed `1d330cbe`: real vector
    types + target attributes, integer-only bounds-checked template params, V20
    gate on all 12 generators, shell-free compile probe with bounded 60 s wait,
    toolchain probe silent-skip fix (which then caught 5 real bugs),
    `test_code_gen` 65/65.
  - Audit 4 (memory hot paths) — 12 findings; fixed `fea464d5`: lazy+quantized
    KV never-allocated planes loud refusal, `append_at` overflow throws,
    `Tensor::deserialize` bounded reads, `flash_decoding` shape match,
    `Shape::numel` overflow throw (zero-length legal), sampler hard refusal
    instead of `assert()`.
  - Audit 5 (concurrency) — fixed `9bf93706`: paged-KV `get_range`/`append`
    take `async_mtx_`, `_locked` internals, stats guarded; subagent reproduced
    SIGSEGV 5/5 before the fix.
  - Audit 6 (HTTP/server) — 2 highs fixed: keyless `--tools` server forces CORS
    to localhost + credentials off (S6-1); `/api/pull` restricted to
    `--models-dir` canonical paths (S6-2).
  - Audits 7-8 — **not started**; operator stopped the first subagent attempt.
    Standing orders: whole repo, no module excluded; one subagent at a time;
    subagents are not trusted with session-only context ("Draft Spark").
- Code-scanning: 49 alerts fixed (`c24ed283`): 38 integer-multiplication casts,
  1 use-after-lifetime, 8 workflow permissions, 1 cache-poisoning (release body
  shell interpolation), 1 vendored non-https excluded with provenance note.
  Fusion CodeQL js/ts error was a historical scan; 2 stale alerts for a file on
  no branch.
- LOC/scale planning: own code 0.47 M lines (src 306K, include 37K, tests 83K,
  tools 9K) vs llama.cpp b13852 ~0.98 M (ggml backends 576K alone, cpu 99,868,
  cuda 69,593, opencl 52,980, sycl 44,169, hexagon 106,744). Completion
  estimate from both archives ~1.4-2.2 M additional. Operator's standard:
  every item finalized + polished + tested; "2M LOC" target accepted as
  natural outcome of genuine completion, not padding.
- `docs/decision-and-rules/pending-decisions-2026-12-31.md` (`de3db76`): P-1…P-10
  rulings requested (loop exit policy, G/S variant, T1.4 memos, Loop Quant
  shared weights/KV, EAIN scope, MX final, speed-track order, issue triage,
  UI download line, `--allow-quarantined`). Operator's rulings so far:
  R-A NCM and DSpine are different things, both wanted (speed track:
  NCM + DSpine + DFlash/DFlash-2, encode AND decode); R-B Draft Spark is the
  formats track already landed via D-59; R-C audits 7-8 whole repo;
  R-D 8 audits now.

### 1.2 End state when the session went idle (2026-12-31 15:37Z)

- CI: **3 red** — root causes confirmed (KV self-deadlock, MSVC `__restrict__`,
  AVX-512 probe flags), fix written, parked.
- Audits: 6/8 done and pushed; 7-8 pending, whole-repo, operator stopped the
  subagent twice.
- Kaggle v11: first real T4 CUDA execution achieved.
- Open decisions P-1…P-10 awaiting operator rulings.
- Open issues: transformers 35, fusion 60, origin-router boards (excluded).
- Operator's last orders: "Parallel me dono!" and "CI waala kaam bhi tum hi
  kar lena" — then a stop.

---

## 2. The three identical forks (#3, #4, #5) — glory-ui + branding start

MD5-identical human turns (9 turns) and assistant text (23,354 chars) across
`e051319b`, `5f89e4c5`, `562231ff`. Content:
1. Transformers CI green (`d0e4b70c`), only Labeler red at first.
2. HF cards uploaded; README Space / arXiv / ModelDemo parked for manual
   instructions; origin-router declared "not my work" and dropped (memory rule
   written and still in force).
3. transformers-ui / glory-ui discussion → default branch `master`, `main`
   deleted (see §1.1 2026-12-28; the fork and trunk did this work in parallel
   copies).
4. Last operator message (truncated by an interrupt): branding Glory everywhere
   — `code-glory`, `chat-glory`, "Glory is the UI for Transformers-Fusion",
   `app/` subfolders with domain code, UI on localhost against the
   Transformers-Fusion backend. Work stopped mid-flight (npm ci had completed,
   engine build state check in progress).

These three add nothing beyond §1; they are kept only for lineage accounting.

---

## 3. `furrious-spark-fork` (#6) — PR #47 days (32 human turns)

This is the pre-rename twin of the trunk's first day, with the same lineage ID
family. Distinct content vs §1: the operator's day-long model-quality
interrogation and the completed migration accounting.
- GGUF and `.quant` both load and infer (engine sniffs magic; QUA1 native).
  Deterministic hash proven; **garbled text** because of un-rotated
  prism.hadamard weights; coherent parity pending.
- **QUA1 is Fusion-original** (magic `QUA1` in `include/quant/quant_format.h`,
  `QuantWriter`/`QuantReader`, first appears in Fusion commits; upstream
  `.ref/llama.cpp` has GGUF only). `convert_matrix.h`: ".quant (QUA1) is the
  CANONICAL HUB".
- Engine scope confirmed live: Inferno training (forward/backward/autograd,
  optimizer states, mixed precision, gradient checkpointing), LoRA/QLoRA
  adapters in `src/adapters/`, KV cache 4M tokens, Fusion attention G(GS),
  conversion hub, `bench_format_comparison`.
- Honest limits: no coding-benchmark proof (HumanEval etc. never run), quality
  bar D-61 is PSNR/NMSE measured, GPU/TPU training unproven, Sunforge (D-62)
  and `.qckpt` (D-63) only declared.
- 814-open ledger split reiterated; three-star verification language
  (verified / CI-tested / implemented-unverified) established.
- Operator asked for a disk cleanup (freed ~40 GB across `.ztmp`, draft quants,
  caches; Glorious Spark and subagent worktrees preserved) and a buckets
  document; then the direct-push order and the "Saale, tune merge kiya hai"
  blowup covered in §1.1.

---

## 4. `glorious-spark-fork` (#2) — git rewrite + cleanup (67 human turns)

Runs 2026-12-11 → 2026-12-14. Shares the first day with §1 (the 12-14 rewrite
work also appears in the trunk's transcript — same lineage), then its export
ends while the trunk continues.
- **QuantMagic status**: landed on main (`21e00ca` via `7b87734`), constants
  `QMGC`, version `(1<<22)`, `PREFIX_BYTES=24`, opt-in writer (default off =
  byte-identical QUA1), first-4-bytes sniff reader, cell table, SHA256 D-45,
  32 tests. **Flag-bit collision** `QUANT_FLAG_WIRE_SECTION` vs
  `QUANT_FLAG_QUANTMAGIC` on `1u<<1` → fixed to `1u<<3` (`b66bc23`), 34/34.
- Licence/attribution ruling by Claude (recorded in transcript): migrated code
  keeps MIT notices in `THIRD_PARTY_NOTICES.md`; README acknowledgements only
  for directly vendored libraries, one line each; no llama.cpp mentions in
  user-facing text; code comments may retain provenance. Operator accepted the
  provenance-kept approach.
- **Authorship rewrite #1** (`git filter-repo` + mailmap, all refs):
  `InNova`, `TransCender Hardening`, `zwork`, `Fusion Agent`, `Hoplite WIP`
  → Satyam Thakur across transformers (808 commits), superproject, code.
  Root commit renamed. Two dead ends fixed along the way: callbacks not applied
  (filter-repo version quirk), CRLF mailmap broke matching. Backup ref
  `backup/main-prefilter-20261212`.
- Stale `origin-labs-ai` links fixed everywhere except `pandacode` content
  (operator order): transformers 9 occurrences, superproject user-facing docs,
  code own docs, origin-router 71+3 files; final stale 0. Code `payloads/`
  vendored links (372) left untouched deliberately.
- Docs structure: `fusion/docs/` (superproject map + PROGRESS append-only),
  `code/docs/` (seat map + launcher guide + PROGRESS),
  `transformers/docs/` (English). Hinglish purged; two quoted lines in
  `backend-verification-matrix.md` and `llama-patch-agent.md` flagged for
  Englishing.
- Workspaces consolidated to `~/.claude/worktrees/`; disk 34 GB → 73-76 GB.
- UI local status at the time: clone + rename + build green at
  `~/.claude/worktrees/wt-transformers-ui/repo`, push blocked by 403
  (samgsx lacked write); later resolved in §1.1.
- Last messages: operator renamed sessions (Furrious → Glorious →
  "Draft Spark") and asked for a totals document of remaining buckets with
  migration+UI counted, docs excluded. Answer recorded in §1.1 LOC planning.

---

## 5. `glorious-spark-fork` (#7) — codec R-1 chunk (2026-12-10)

Pre-dates the others. 986-message session (198 + 200 + 200 + 200 + 186 by
pagination) about the FUSION group-map codec for base-3 formats. Full arc:
1. Operator sends it to read the MiniMax Code session
   `mvs_bba66b017157497194cb639adbb8e552` (6 report files in `report/`),
   complete every task listed there, then start the Quality Iteration /
   fusion-imatrix waves.
2. Baseline run: `test_wire_budgets` fails with **51 failures** — two groups:
   36 legacy MX formats whose PSNR collapsed (28-40 dB floor → ~11 dB), and
   15 new formats with no PSNR floors registered. Root cause traced to the
   `fusion_mix_shares` solver capping the top tier at 15% (p3 ≤ 0.15, p2 ≤
   0.25), which pushed ~62% of weights onto the 1-bit sign tier.
3. Design ruling R-3 "every tier is a mix" resolved into the **R-1 hybrid**:
   bases 1-2 stay on the group-map wire (per-weight map overhead 2.00 BPW
   would not fit 1.50-2.75 BPW budgets), bases 3/4/6/8/12/16/24 (42 formats,
   ids 111-152) go back to the proven legacy per-weight `quant_quad_mix` with
   per-tier distributions modelled on the shipped `_K_M` rows. Operator
   interrupted mid-choice twice, then the app quit; work resumed from the
   WIP commit each time.
4. Disparity debugging saga, evidence-first: encode wrote an all-zero map while
   decode read the full mix; guard-vs-collapse mismatch; encode/decode count
   reconciliation order mismatch; writer-exact byte accounting for the guard
   and the collapse; partial-tail pinning desync (segfault at n=31); GRP
   `dom`/`used` tie-break divergence (non-finite decode); scale-fit `inf`
   overflow. Each fix was rebuilt and re-probed.
5. Final proof: `test_wire_budgets` PASS — 380 tests, 8,280 combinations,
   0 failures; 42 PSNR floors re-derived from measured values (min −3 dB;
   old floors were uniform FP16-delegation numbers); `test_fuzz_codec` PASS —
   138 formats, 1,387,176 roundtrips, 0 crashes, all caps held; full ctest
   **93/93 PASS** (monitor-confirmed, corrected from an interim 92/93 claim).
   Telemetry gate RED remained (2 pre-existing verifier failures:
   `verify_step1`, staircheck/D-64).
6. Code left uncommitted on `feat/wave-formats-153` on operator's "Abhi nahi";
   later landed via §4/§1 (`0ec51e2c` / `b8710b67`).
7. Final operator directive in this session: build **QuantMagic** like GGUF's
   magic, push the 16-format mix concept to 99.99% quality at 1 BPW ("above
   ternary"), make the format construction unlike anything else, then start
   Quality Iteration and fusion-imatrix — a one-shot `/goal` to complete
   everything remaining. The session ends mid-spec-read. This is where
   QuantMagic was commissioned; it landed in §4's session on 2026-12-14.
- Formats accounting: 138 live formats, 180 id slots (later 153/195 with D-59,
  now 156).

---

## 5a. Subagent transcripts (14 in furrious, 1 in crunchy) — per-bucket detail

The furrious export carries 14 subagent transcripts; the trunk export carries 1
(the killed Audit-7 attempt). Their final reports are quoted in summary below;
each session's worktree was isolated (`slice/*` branches), local-only commits,
no pushes.

**Research bucket** (`67971c6`, `slice/research-open`): 13 files, 5 EXPERIMENTAL
modules (outlier, codebook merger, EAIN, MoR, NCM skeleton) + `test_research_modules`
all-pass. Measured: outlier wins MSE at 2× bytes (8.375 vs 4.156 BPW) → D-44
phase-2 must widen block; merger emits binary/signed/ternary from one encoder
(ternary halves binary MSE on centred data, but 2.75 BPW packed vs shipped
1.50 entropy-packed — density not claimed); EAIN gate separation 8×
(0.080 vs 0.010), |RPE| 0.986→0.205 at threshold 0.1; MoR toy expert apps
80 = 32+24+16+8 exact; NCM prefix MSE 0.379→0.022 monotone, generation
loud-fails by name. Full inventory table: 10 research docs + R-01..R-18 +
FLAGSHIP clusters B (17), E (23), F (12), L (16) with per-item status and
blockers (compute, IR gaps, operator rulings).

**ARCH-07 + 4M bucket** (`efa35bb`, `slice/arch07-4m`): naming collision found —
`research/ARCH07.md` specs SSD-resident MoE, not depth attention; implemented the
R-17 depth vehicle instead (`use_depth_attention`, lookback, sigmoid gate blend,
identity at construction) and R-18 lazy 4M context (`init_lazy` zero-dense,
`grow_to` doubling, ceiling overflow throws). 28 tests pass ×2; analytic 4M
dense bytes = 536,870,912 exactly. Gaps named: `.idx` proper, SSD-MoE track,
`depth_after_norm` post-attention stream, depth gates not persisted in `.quant`,
lazy+quantized growth untested.

**CI round 4** (`f2d66d4`): `std::logf` `<cstring>`, macOS generic byte-sink
(`auto&` binding both allocator flavors), clang-18 `std::memcmp` include;
docker needed no separate fix.

**Docs synthesis ×4** (TODO-TREE / BLUEPRINT-PLAN-GOVERNANCE-DRAFT / operation-clean
DECISIONS + HANDOVER): TODO-TREE 42 open live-verified, DEFECTS live 2 open
(MSVC `__AVX2__` force-define; `linear_forward_fp8` transpose perf),
CATEGORIZED 189 heuristic (15 third-party checklist lines inflate it),
dashboard RED 7-PASS/1-FAIL (staircheck honest), D-01..D-65 all present,
DRAFT INT×FP research programme (FP8 E4M3 inconsistencies, INT8 not real GEMM,
QAT zero-point/per-channel gaps, codebook merger §16.2 open, TFLOPS-vs-TOPS
§16.3 operator decision), HANDOVER ladder 153/195 with 14 uncommitted files.

**I-5 backend gaps** (6 commits): GGUF Q4_K/Q5_K/Q8_K + IQ dequantizers ported
with tests (114 checks), MSVC force-define removed and `/arch` routed via
per-config flags (project inspection verified; full MSVC build blocked by
missing `rc.exe`), Vulkan shaders regenerated + **on-device proof**
`GPU_VULKAN live gemm max-abs-err 2.38e-07`, FP8 checksum-keyed weight cache
(content hash detects in-place optimizer mutation), stub backends loud-fail
verified.

**Bonsai parity** (`8d2a119`): engine streaming un-rotate (Sylvester FWHT +
signs + GDN perm) with contract gate; adjacent fixes: block head grouping,
64-bit GGUF offsets (uint32 wrap corrupted tensors past 4 GiB), embedded-GGUF
tokenizer fallback. `test_qwen35_hadamard` passes (engine folded-vs-primal
max|dlogits|=1.26e-05). Executed proof ×2 byte-identical
(SHA256 `B54FB617…`) but **output still incoherent** at 64 layers
(`"The capital of France isengen"),"igh;,)_)=}*"`); independent NumPy L0-L3
reference matches engine bit-exactly, so the residual fault is a shared
convention copied from the arch port; debug hooks left default-off.

**Archs-A** (832 assistant messages): resumed from Inkling2, including
`rel_bias` shape fix; ended with per-provider crash loops (OriginRouter
"Cannot reach any provider" repeated).

**Archs-B** (`d5bf7e3`, `9c15799`): 7 builders (MuseGlimmer, Gemma4 PLE,
Gemma4Assistant, Qwen2-VL, PaddleOCR, Hunyuan-VL, CogVLM); registry
implemented 125→132, pending 32→25; `test_arch_models` 942 checks ×2,
`test_arch_executor` ALL OK; remaining 25 with per-item IR blockers (deepstack,
per-axis rope offsets, cross-attention, PLE hash ops, depth-memory ops,
HC/DSA-scale graphs).

**MTMD** (592 messages) and **opencode session dumps** (ses1 Implementation
~3.2 MB / 1754 messages, ses2 Console ~5.1 MB): read fully; ses1 timeline
captured 22+ user instructions including the commit-date backdating refusals
(honest author-date offered, committer-date backdating refused), PR #43/#44
merges, 48-artifact release matrix failure → llama-style rebuild, authorship
trailer verification.

**Crunchy Spark's killed Audit-7 subagent** (2026-12-31 15:37Z): fresh-context
whole-repo read-only audit prompt; the agent only got as far as
"I'll start by mapping the repository structure" + 2 Bash tool calls before
the operator stopped it. Twice.

---

## 6. Cross-session standing orders (all still active)

1. **OriginRouter is not Claude's work** — never touch, never poll (Pull Spark
   session excluded).
2. **HF repos only as the operator dictates** — README Space, arXiv,
   ModelDemo parked.
3. **Never cancel a CI run** — any run, any reason; fix forward.
4. **No local runs of the heavy grammar integration test** — CI only.
5. **Direct pushes to `main`, no PR merges** — operator's preference; GitHub
   auto-merge on fast-forward push is understood and accepted ("Rehne de").
6. **Never delete operator files** — deleted things must not be restored
   beneath them; never restore `.plan/` or `_archive` content unasked.
7. **No Hinglish anywhere in the project** — docs, commits, code comments,
   descriptions all English; chat replies in Hinglish.
8. **No `llama.cpp`/upstream mentions in user-facing text**; provenance stays in
   `THIRD_PARTY_NOTICES.md`; vendored licenses kept.
9. **Audits: one subagent at a time**, wait for its report before the next;
   7-8 whole-repo; session-only context (Draft Spark) is never delegated.
10. **Standard of done**: complete + tested + documented, no stubs, no
    fake-green; Gate ALL GREEN stays honest red until D-41/D-64 resolve.
11. **`-j2` cap** in every workflow (OOM prevention); **`/arch` flags** for
    MSVC intrinsics; clang-format pinned 18.1.8.
12. **Commit trailers**: `Co-Authored-By: Claude Fable 5.2
    <noreply@anthropic.com>` on every commit; authorship is Satyam Thakur only.

---

## 7. Open work at the archive cutoff (2026-12-31 15:37Z)

| Track | State | Where |
|---|---|---|
| CI 3 red fixes | root cause confirmed, fix parked | KV self-deadlock, MSVC `__restrict__`, AVX-512 probe flags |
| Audits 7, 8 | pending, whole-repo, operator to choose subagent vs self | — |
| Kaggle backends | v11 milestone done; next slice = blob CUDA-13 compat/NVRTC | `kaggle/` |
| Engine completion (F1-F4, `_refer` mining, `_draft` D1-D12, speed track) | planned in completion-plan + sessions | `docs/planning-audits-and-history/completion-plan-2026-12-31.md` |
| Draft Spark completion | formats track items open (QuantMagic edge cases, imatrix calibration, Fusion Attention backends) | same plan |
| P-1…P-10 decisions | awaiting operator | `docs/decisions-and-rules/pending-decisions-2026-12-31.md` |
| Bonsai 27B coherent parity | garbled text, oracle compare pending, needs ≥16 GB | — |
| Issues | transformers 35 open, fusion 60 open | GitHub |
| UI polish | release 0.0.1 shipped; remaining polish + CI workflow for glory-ui | glory-ui repo |

---

## 8. Corrections made during the compiled runs (kept honest)

- "92/93 ctest" was interim; final 93/93 (§5).
- "Q_G_MX_1_K_H best at 1.75 BPW" corrected to `Q_1_K_H` overall
  (7.66/9.52 dB PSNR, worst NMSE 0.3964) with `Q_G_MX_1_K_H` best only within
  the MX family (§4/§1).
- "QUA1 hamara hai ya unka" — answered with live evidence: Fusion-original.
- PTX hypotheses `%rN` and `.shared` were wrong; the real cause was
  `%ntid.x` removal in CUDA 13 (§1.1).
- CI README counts: 138 → 153 → 156 formats, 180 → 195 slots, 141/142 tests
  per platform — final values in `types.h` / README are authoritative.

Sources: exported transcripts of sessions `1f53e649`, `e051319b`, `5f89e4c5`,
`562231ff`, `e6ea61c1`, `8f13b087`, `8bfa9cb9` plus subagent transcripts under
`<session>/subagents/`. OriginRouter session `4e5a8141` intentionally not read.

Coverage statement (2026-01-01): all 279 human turns in every included session,
every assistant text block of 700+ characters (~300), the 14 furrious subagent
final reports in full, the 1 crunchy subagent (killed) in full, and the codec
session `8bfa9cb9` end-to-end via live pagination (all 986 messages across five
pages). Not read line-by-line: sub-700-character assistant chatter, raw tool
outputs and full tool arguments (represented by summaries and commit hashes),
and the opencode session dumps' 628 truncated paste segments (marked UNCERTAIN
in the subagent report itself).
