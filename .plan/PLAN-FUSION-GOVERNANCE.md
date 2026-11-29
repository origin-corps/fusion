# Fusion governance + GitHub discipline plan

## Goal

One sentence: document a global professional discipline rule, create a reviewed issue queue from every live to-do, manually open issues with correct labels, and fix GitHub label color/template/URL drift across all in-scope repos — without silently dropping, closing, committing, pushing, or merging anything.

## Status

- **Plan-only.** No GitHub issue, label, remote, template, `AGENTS.md`, `DECISIONS.md`, source, or test change has been made by this plan.
- Thread language: Hinglish; artifacts remain English.
- User's latest corrections incorporated:
  - `_colab/` folder says something + `triage` items exist; fix everything.
  - `origin-site` origin URL was renamed to `origin-site.git`.
- **No execution until scope + `_colab` + clarifications are confirmed.**

## Sources checked (read-only)

- Root `AGENTS.md`, `.gitmodules`, `README.md`, `git status`, `git submodule status`, remotes.
- `transformers/AGENTS.md`, `transformers/README.md`, `transformers/.github/ISSUE_TEMPLATE/{bug_report,feature_request,config}.yml`, `transformers/.github/workflows/*`, `transformers/CONTRIBUTING.md` target.
- `code/AGENTS.md`, `code/README.md`, `code/CONTRIBUTING.md` target, `code/BRAND.md`, `code/arch/windows.json`, consistency gate references.
- `.plan/PLAN.md`, `.plan/BLUEPRINT.md`, `.plan/DRAFT.md`, `.plan/RESEARCH-INDEX.md`.
- `.plan/docs/operation-clean/{PLAN,LADDER,DECISIONS}.md`, append-only `DECISIONS.md`.
- `.plan/telemetry/TODO-TREE.md`, `.plan/telemetry/DASHBOARD.md`, generated `.plan/telemetry/FULL-TODO-CENSUS.md`, `.plan/telemetry/CATEGORIZED-TODOS.md`.
- `.plan/review-tracking/DEFECTS.md`, `.plan/review-tracking/MASTER_PLAN.md`, `.plan/review-tracking/FIX_QUEUE.json`, `.plan/review-tracking/findings_verified.json`, review queue artifacts.
- `origin-site/AGENTS.md`, `origin-site/README.md`, `origin-site/CONTRIBUTING.md`, `origin-site/.github/PULL_REQUEST_TEMPLATE.md`, `origin-site/.github/ISSUE_TEMPLATE/*`, `origin-site` remote + status + `origin-labs-ai/origin-site` GitHub repo + labels.
- Collaboration-name search for `pandacode`, `origin-site`, `origin-router`, `_colab`, `triage`.
- GitHub CLI auth status was checked without printing secrets; active `origin-labs-ai` account works; two invalid inactive accounts were ignored. **No token is copied into docs.**

## Live facts verified

### Repo topology + current dirt

- `fusion` remote: `https://github.com/origin-labs-ai/fusion.git`; branch `main`.
- Fusion submodules:
  - `transformers/` → `https://github.com/origin-labs-ai/transformers.git`, branch `main`.
  - `code/` → `https://github.com/origin-labs-ai/code.git`, branch `main`.
- Fusion working tree has `transformers` modified/new commits and untracked `origin-site/`; nothing should be committed/reverted by this plan.
- `transformers` checked-out `1171d71526e8be825d9f52b8a13aab7a7f89842e`, marked `+`; recorded-pin docs say `28373ed`. Needs explicit reconciliation; no `.git` edits.
- `code` checked-out `823f715578b7c7822c9736ae681db1d6455d2838`, no `+`; docs mention old `1e72c52e0`. Needs doc reconciliation; no `.git` edits.
- `origin-site` is a **nested separate git repo**, untracked by Fusion, not a third Fusion submodule.
- `origin-site` has unrelated untracked `.mimosa/`; do not touch.
- Known infra honesty debt from census: `transformers/build-eng2` stale junction; `math_avx2_tiled.cpp` missing `MicroFn` / `select_micro_ab` / `select_micro_scalar`; `graphify-out/` stale; `DEFECTS.md` + `TODO-TREE.md` stale in both directions. These should be reconciled before trusting green claims; no green claim made here.

### `origin-site` URL correction

- Local `origin-site` remote currently says `https://github.com/origin-labs-ai/origin-labs-ai.github.io.git`.
- User says renamed to `origin-site.git`.
- Verified read-only:
  - `gh repo view origin-labs-ai/origin-site` → `origin-labs-ai/origin-site`, “Origin — static GitHub Pages deployment”.
  - `git ls-remote https://github.com/origin-labs-ai/origin-site.git HEAD` → `b88cfbaf6cb73c2c8c7a3a57f84541438e9f9208`.
- `gh repo view origin-labs-ai/origin-labs-ai.github.io` also resolves (likely redirect/old name), but target should be `origin-labs-ai/origin-site`.
- **Do not manually edit `.git`.** If approved, use `git -C origin-site remote set-url origin https://github.com/origin-labs-ai/origin-site.git`, then verify `git -C origin-site remote -v` + `git ls-remote origin-site origin HEAD`. Because repo policy says never touch `.git`, confirm before execution.

### `_colab` + `triage` + collaboration names

- `_colab` was **not found** in `fusion`, `origin-site`, `C:\Users\thaku\Workspaces`, or remote `origin-site` `_colab`.
- A broad `C:\Users\thaku` scan timed out; not claimed clean.
- `gh api repos/origin-labs-ai/origin-site/contents/_colab` → 404.
- No project `_colab/triage` artifacts were found.
- No project-owned `triage` label exists on `origin-labs-ai/transformers`, `origin-labs-ai/fusion`, `origin-labs-ai/code`, or `origin-labs-ai/origin-site`; transformers `bug_report.yml` already references `["bug","triage"]`, so **`triage` must be created/recolored, not assumed.**
- `pandacode` was **not verified as a collaboration repo**. Only hit: vendored `code/payloads/extras/_extract_ds_20261101/deepseek-stack-main/README.md` says any harness reads `SKILL.md`, including “Claude Code, Codex, Cline, OpenCode, PandaCode and others.” Do not invent provenance or pin.
- `origin-router` is a visual reference name in Fusion docs, pointing at `C:\Users\thaku\Workspaces\side-projects\origin-router`, especially `origin-router/README.md`. That local path **does not exist** on this machine. `origin-router` style guidance exists in `.plan` + `publication`, but no origin-router repo/pin was verified.
- `origin-site` collaboration repo is `origin-labs-ai/origin-site`, separate from Fusion; it already has its own `AGENTS.md`, PR template, issue templates, labels. Keep its own repo rules; mirror Fusion discipline by link, don't duplicate blindly.
- Global doc list should carry collaboration names exactly, with “unknown/stale evidence” where true; do not silently normalize unknown repos.

### GitHub labels live state

- `origin-labs-ai/transformers`: every shown label `#BFD4F2`; defaults `bug`, `documentation`, `duplicate`, `enhancement`, `good first issue`, `help wanted`, `invalid`, `question`, `wontfix`, plus `accessibility`, `tests`, `triage` absent, `merged-from-*` exception on Fusion not transformers. Missing `triage`. 
- `origin-labs-ai/fusion`: every `#BFD4F2` label `#BFD4F2`; `merged-from-code` + `merged-from-transformers` are `#D4C5F9`, proving colors can differ.
- `origin-labs-ai/code`: every shown label `#BFD4F2`.
- `origin-labs-ai/origin-site`: normal GitHub defaults with distinct colors, no `triage`, not all `#BFD4F2`; still include in audit.
- **Root cause confirmed:** repos contain labels but no explicit good colors; inbuilt issue templates apply label names whose colors are `#BFD4F2`, and `bug` template references nonexistent `triage`.
- `transformers/.github/ISSUE_TEMPLATE/config.yml` contact links point at stale `origin-labs-ai/transformers-fusion` repo (`.../transformers-fusion/blob...`, `.../transformers-fusion/discussions`), inconsistent with D-24 `transformers/` + remote `origin-labs-ai/transformers`. Fix.
- `bug_report.yml` has `labels: ["bug","triage"]`, `feature_request.yml` has `labels: ["enhancement"]`. Create/recolor `triage`; keep inbuilt templates but make colors real and labels valid. `blank_issues_enabled: false` stays unless user wants otherwise.
- `origin-site` PR template exists but is thin; not global professional PR discipline.
- Fusion `code` has no `.github/PULL_REQUEST_TEMPLATE.md` or `.github/ISSUE_TEMPLATE/*`; Fusion root has no `.github`; transformers has issue templates but no PR template.

### To-do inventory seen

Generated census currently says `FULL-TODO-CENSUS.md` generated `2026-11-18`; today is `2026-11-29`. Treat as stale until regen + reconciliation. Existing `CATEGORIZED-TODOS.md` is heuristic.

Known counts from live generated docs (not assumed current):

- `FULL-TODO-CENSUS.md`: plan-side open checkboxes **103**; `TODO-TREE` **45/78**; `DEFECTS.md` **58 open/58**; Phase-0 OPEN **21**; Operation Clean **9 open/24**; `FIX_QUEUE.json` **51**; `findings_verified.json` **44 confirmed + 59 incomplete + 21 unverified + 23 refuted = 147**; source TODO/FIXME/HACK **0**; P0.0/P0.1 stale/debt notes.
- `CATEGORIZED-TODOS.md`: **189 unique to-dos/issues**; **34 critical + 27 hard + 69 medium + 38 research + 21 light**; attribution **fusion 113 + code 69 + transformers 7**; source **checkbox 117 + FIX_QUEUE 51 + merged-session 21**; existing GitHub issues not duplicated.
- Operation Clean open items include P0.0/P0.1, S1–S4, L3/L4/L7, T1, Q1/Q2, Z1–Z3, V1, R1–R6; several `fusion`-attributed rows are actually `transformers` work; reconcile.
- `DEFECTS.md` says stale in both directions; examples already-fixed/stale boxes (`E2a`, `G-*`, `Q-*`, R4–R6 `[~]`) must not become duplicate issues without verification.
- Exclude generated/archived/vendored/third-party trees: `.plan/_archive`, `_ref`, `graphify-out`, `publication`, `code/payloads`, `code/windows/**`, `origin-site/node_modules`, `origin-site/.next`, `origin-site/out`, `origin-site/.git`, `_colab` unknown. Include `_colab` once path is provided.
- `origin-site`, `pandacode`, `origin-router`, `origin-labs-ai/origin-site`, `origin-labs-ai/origin-labs-ai.github.io`, `transformers-fusion`, `code-fusion`, `Transformers-Fusion`, `CodeFusion`, `OriginRouter`, `origin-router`, `PandaCode` naming/provenance to-dos must be triaged, not blindly renamed.

### First Transformers-Fusion issue candidates

After regen + de-dup + verification, first `origin-labs-ai/transformers` batch should start with highest-risk professional evidence items, not silently all 189:

1. `S1` / `CRIT` `transformers/src/codec/block_codec.cpp:401` `sc_f[256]` stack overflow (`n > 8192`).
2. `S2` `QG6/QG_6_K` tail overrun `n=8..15`, `block_codec.cpp` d-only path.
3. `S3` kill +1 byte allowance if verification says still open.
4. `S4` remaining critical/high review findings.
5. `L3` `format_registry.h` half-GRP mapping + `ste_quantizer` ladder duplication.
6. `L4` leftover old clamp predicate.
7. `L7` MX quarantine enforcement.
8. `Q1` `fit_scale_true_mse` scale-fit quality.
9. `Q2` bench honesty.
10. `Z2` `QUANT*` → `Quant*` casing.
11. `T1` wire-budget harness/test migration.
12. `T3.4` `install_test` `magic_size_=15` ruling.
13. `T3.1` quality floor rulings D-12/D-13/D-14.
14. `T5.3` security audit 2/10 MX quarantine.
15. `T6.4` security audit 3/10 generation paths V20 class.
16. `T8.2` security audit 4–10 Inferno.
17. `V1` final verify + dominance bench.
18. `R1/R2/R3` transformers security/correctness/build findings.
19. `P0.0` stale `build-eng2` + rename-path build triage.
20. `P0.1` findings reconcile / stale boxes cleanup.
Plus HIGH tokenizer/paging/kv_cache/generator items if not already duplicated in S4.

**Manual issues only** — no automated issue-creation script in this plan. Create one issue at a time with `gh issue create` after confirmation; re-read existing issues first to avoid duplicates; record returned issue URLs; link duplicates instead of reopening; do not close source to-dos automatically.

## Proposed global rule set (to append, not edit old rules)

### Name working title

`Fusion Discipline v1` — append as a new `DECISIONS.md` entry (`D-32` already exists; next free is `D-33` unless user renumbers; existing D-01..D-32 untouched) + global `AGENTS.md` section + `CONTRIBUTING.md` + PR/issue template references. No silent rewriting of old decisions.

### Required for every task / every repo / every collaboration

1. **PR required.** No direct commit to `main`, no untracked hidden work, no “just do it” bypass. Every change, including docs, labels, generated files, governance changes, and collaboration repos, starts on a new branch from clean `main`, links an issue or explicit task record, lands via PR, and merges only after checks + review. No commits/pushes/PRs/merges without explicit user authority.
2. **Professional standard.** Clear scope, evidence, no secrets, Conventional Commits, no dead code, no stubs, no fake “done”, no silently failing checks, no test weakening to go green, no stale/generated drift, append-only `DECISIONS.md`, honest reporting of run vs not-run, failed checks, skipped checks, and leftovers.
3. **Comments required.** 
   - PR conversation comments: summary, tests, evidence, risks, rollback, unresolved questions; every reviewer comment answered, fixed, or explicitly deferred with linked issue; no silent resolve/dismiss.
   - Code comments: only where needed to explain non-obvious invariants, safety constraints, wire/persistence contracts, measured-quality tradeoffs; no noise comments.
   - Issue comments: status changes, evidence updates, blockers, scope changes, duplicate/stale reconciliation; no silent state changes.
4. **Discipline.** One task to 100%, small verified diffs, DoD + evidence, no silent drops, no hidden/unverified claims, no direct `.git` tampering, no `--force`, no secret leakage, no destructive cleanup without confirmation, no rewriting pushed history, no touching other people's work, no modifying vendored `code/windows/**`, `code/payloads/**`, `_archive`, `_ref`, `publication`, generated outputs unless regenerating correctly.
5. **Global documentation.** This rule must live at Fusion level and in each repo; reference once, don't fork divergent policy. 
6. **Collaborations.** `pandacode`, `origin-site`, `origin-router`, `PandaCode`, `OriginRouter`, `origin-labs-ai/origin-site`, `origin-labs-ai/origin-labs-ai.github.io`, `origin-labs-ai/transformers-fusion`, `origin-labs-ai/code-fusion`, `transformers-fusion`, `code-fusion`, `Transformers-Fusion`, `CodeFusion`, `Origin`, `origin-labs-ai` names/provenance carried through docs, issues, PRs, label `collaboration:*`, and notices. Only canonical repo/pin after verification. Do not invent roles. `origin-site` canonical target = `https://github.com/origin-labs-ai/origin-site.git`. `origin-router` external reference currently stale on disk. `pandacode` unverified.
7. **Labels.** Every label has explicit non-default hex color; no `#BFD4F2`; no uncolored labels; defaults have professional colors; custom `area:*`, `kind:*`, `severity:*`, `source:*`, `verdict:*`, `repo:*`, `collaboration:*`, `triage`, `critical/hard/medium/light/research`, `merged-from-*`, etc. match templates; `triage` exists; stale `transformers-fusion` URLs removed. 
8. **`_colab`.** Include `_colab/` contents, `_colab/triage`, collaboration notes once exact path is supplied; until then, don't invent.

### PR checklist to embed

- [ ] Linked issue / task; scope + non-goals.
- [ ] Branch from clean `main`; no secrets; no `.git` tampering; no pushed-history rewrite.
- [ ] Conventional Commits.
- [ ] Code comments only where invariant/non-obvious.
- [ ] Tests + exact commands + real output; not-run checks named; no silent failures.
- [ ] Evidence: file:line, measured numbers, logs; no fabricated metrics.
- [ ] Docs updated; global rule referenced; collaborations named correctly.
- [ ] Labels applied correctly with colors; `triage` handled.
- [ ] Review comments addressed/deferred with links.
- [ ] Rollback plan; risk + blast radius.
- [ ] Final telemetry gate re-run where applicable: `python .plan/telemetry/gen_dashboard.py` → `Gate: ALL GREEN`.
- [ ] Transformers build/test where applicable: `cmake --build transformers/build-norm`, `ctest --test-dir transformers/build-norm -C Release --output-on-failure`.
- [ ] CodeFusion gate where applicable: `node code/scripts/rebrand/check-consistency.mjs` → 13/13.
- [ ] origin-site gate where applicable: `npm run check`.
- [ ] No commit/push/merge without explicit user order.

### Label taxonomy + professional palette

No exact user palette supplied; propose standard GitHub-style + Fusion taxonomy. **Do not apply until confirmed.**

- Defaults: `bug d73a4a`, `documentation 0075ca`, `duplicate cfd3d7`, `enhancement a2eeef`, `good first issue 7057ff`, `help wanted 008672`, `invalid e4e669`, `question d876e3`, `wontfix 6e7781`, `accessibility e99695`, `tests 0e8a16`, `triage fbca04`.
- Severity/category: `critical b60205`, `hard d93f0b`, `medium fbca04`, `light 0e8a16`, `research 5319e7`, `severity:critical b60205`, `severity:high d93f0b`, `severity:medium fbca04`, `severity:low 0e8a16`.
- Kind/source/verdict/repo/collaboration get distinct category colors, no `#BFD4F2`, no empty color. Preserve label names; recolor, don't rename unless separate issue. 
- Keep `merged-from-code`, `merged-from-transformers`, `merged-from-*` provenance labels, normalize color.
- `_colab`-sourced `triage` labels to merge/dedupe once `_colab` path is confirmed.

### Files expected to change later (not changed now)

- `.plan/docs/operation-clean/DECISIONS.md` append `D-33` (`D-32` already exists).
- Root `AGENTS.md`; `transformers/AGENTS.md`; `code/AGENTS.md`; `origin-site/AGENTS.md`.
- Root `CONTRIBUTING.md`; `transformers/CONTRIBUTING.md`; `code/CONTRIBUTING.md`; `origin-site/CONTRIBUTING.md`.
- `.github/PULL_REQUEST_TEMPLATE.md`; `transformers/.github/PULL_REQUEST_TEMPLATE.md`; `code/.github/PULL_REQUEST_TEMPLATE.md`; `origin-site/.github/PULL_REQUEST_TEMPLATE.md`.
- `.github/ISSUE_TEMPLATE/*`; `transformers/.github/ISSUE_TEMPLATE/{bug_report,feature_request,config}.yml`; `code/.github/ISSUE_TEMPLATE/*`; `origin-site/.github/ISSUE_TEMPLATE/*`.
- `transformers/.github/ISSUE_TEMPLATE/config.yml` stale `origin-labs-ai/transformers-fusion` → `origin-labs-ai/transformers`.
- `.github/labels.yml` or `docs/LABELS.md` per repo; live GitHub labels via `gh label edit` / `gh label create`, never `.git`.
- `.plan/telemetry/ISSUE-QUEUE.md` (new reviewed manual issue queue).
- `.plan/telemetry/FULL-TODO-CENSUS.md`, `.plan/telemetry/CATEGORIZED-TODOS.md`, `.plan/telemetry/DASHBOARD.md` regen; `DEFECTS.md` reconciliation separate from issue creation.
- `_colab/**` once path confirmed.
- `origin-site` remote URL update only via `git remote set-url`, not `.git` file edit, after confirmation.
- `origin-site/.github/PULL_REQUEST_TEMPLATE.md` already exists; extend, don't overwrite blindly.
- No source fixes are bundled with governance/label PRs unless separately scoped; issue creation does not imply issue completion.

### Commands expected later

Read-only now. Later, only after confirmation:

```powershell
python .plan/.rea-tmp/census.py
python .plan/telemetry/gen_dashboard.py
rg -n "transformers-fusion|code-fusion|origin-labs-ai.github.io|BFD4F2" .
gh label list -R origin-labs-ai/transformers --limit 1000
gh label list -R origin-labs-ai/fusion --limit 1000
gh label list -R origin-labs-ai/code --limit 1000
gh label list -R origin-labs-ai/origin-site --limit 1000
gh label edit ... --color ...
gh label create triage --color fbca04 --description ...
gh issue list -R origin-labs-ai/transformers --state all --limit 1000
gh issue create -R origin-labs-ai/transformers ...
git -C origin-site remote set-url origin https://github.com/origin-labs-ai/origin-site.git
git -C origin-site remote -v
git ls-remote origin-site origin HEAD
node code/scripts/rebrand/check-consistency.mjs
cmake --build transformers/build-norm
ctest --test-dir transformers/build-norm -C Release --output-on-failure
npm run check
git diff --check
```

## Numbered plan (3–10 steps, one action + one acceptance check each)

1. **Confirm scope, `_colab`, collaboration names, issue target, comment meaning, label palette, and remote-update permission.**  
   Acceptance: user answers clarifying questions; exact `_colab` path or “not available”; explicit issue target (`origin-labs-ai/transformers` only vs respective repos vs all); confirms D-32 name; confirms no commits/pushes; confirms origin-site URL update via `git remote set-url`, not `.git` edit; confirms palette or approves proposal; confirms `_colab`/triage artifacts. No GitHub writes before this.

2. **Rebuild + reconcile to-do inventory with no silent drops.**  
   Acceptance: `python .plan/.rea-tmp/census.py` regenerates; `python .plan/telemetry/gen_dashboard.py` runs with real result; `.plan/telemetry/ISSUE-QUEUE.md` lists every open actionable item, source, repo, severity, evidence, duplicate key, stale/closed reconciliation, collaboration, proposed labels, acceptance, owner; totals reconcile to 103 + 51 + 21 + merged/session + `_colab` + GitHub existing; stale rows explicitly verified not converted; excluded trees listed. If dashboard red, record exact failure; do not claim ALL GREEN.

3. **Fix immediate repo-integrity blockers discovered during triage, in separate PRs.**  
   Acceptance: `transformers/build-eng2` stale junction handled safely (not delete target); `MicroFn`/`select_micro_ab`/`select_micro_scalar` restored or build failure honestly carried; `git submodule status` vs docs pins reconciled; stale `transformers-fusion`/`code-fusion` URLs fixed; no `.git` manual edits; build/tests run honestly; if cannot fix, leave check failing + blocker. 

4. **Add global Fusion discipline + collaboration docs, append-only.**  
   Acceptance: `DECISIONS.md` appended `D-32`, old entries unchanged; `AGENTS.md` + both submodule `AGENTS.md` + origin-site reference it; `CONTRIBUTING.md` contains PR-required + comments + professional + full-discipline rules; `pandacode`, `origin-site`, `origin-router`, `PandaCode`, `OriginRouter`, canonical URLs, unknowns, provenance documented; no secrets; `git diff --check`.

5. **Add professional PR + issue templates and label source-of-truth.**  
   Acceptance: PR template includes comments/addressed-review, tests, evidence, docs, risk, rollback, no-secret, discipline; issue templates reference valid labels; `triage` exists; stale `transformers-fusion` links gone; templates render on GitHub; `labels.yml`/`LABELS.md` matches live; inbuilt defaults recolored; origin-site existing templates preserved/extended.

6. **Fix every label color + missing label across all in-scope repos.**  
   Acceptance: `gh label list` for `origin-labs-ai/transformers`, `origin-labs-ai/fusion`, `origin-labs-ai/code`, `origin-labs-ai/origin-site` shows no `#BFD4F2`, no empty colors, no missing template label, `triage`, explicit professional colors; `_colab` repos if any included; verification output saved; no label silently skipped.

7. **Manually create first `origin-labs-ai/transformers` issue batch.**  
   Acceptance: existing issues re-read; no duplicates; each issue manually `gh issue create`; title/body professional; evidence + reproduction + acceptance + PR-required + comments-required + discipline; labels applied + colored; returned URLs recorded; source to-do linked; no issue closed/fixed automatically; PR-required rule noted.

8. **Manually create remaining issue batches from queue.**  
   Acceptance: every unique actionable to-do has issue URL or explicit duplicate/stale/operator-ruling link; stale ledger reconciliation separate; counts reconcile; no silent drop; comments/status recorded; no auto-merge; no source changes bundled; user informed what remains parked.

9. **Verify end-to-end + run relevant gates.**  
   Acceptance: `python .plan/telemetry/gen_dashboard.py` real result; `node code/scripts/rebrand/check-consistency.mjs` 13/13 if `code` changed; transformers `cmake --build` + `ctest` if `transformers` changed; `npm run check` if origin-site changed; `git diff --check`; `gh label list` no `#BFD4F2`; no commits/pushes; summary says what ran/passed/failed/skipped and what is left; no silently failing check.

## Critique prompt (plan-loop step 4)

Reviewer, read only the goal + plan. Answer:
1. Which step is missing (setup, migration, config, tests, cleanup)?
2. Which assumption has not been checked against code/docs/live GitHub?
3. Is there a simpler path with fewer steps?

## Known risks + assumptions to verify

- `_colab` not found; do not invent. Need exact path. 
- `_colab/triage` not found; need whether it means GitHub `triage` label or separate triage process.
- `origin-site` local checkout stale vs remote renamed `origin-site.git`; verify after remote update. 
- `origin-router` external path stale; no pin. 
- `pandacode` unverified; no role. 
- Label palette not user-specified; proposal only. 
- Issue target ambiguous; user said first on `origin-labs-ai/transformers`, later “whole project to-dos → issues”. Confirm. 
- “Comments karne parenge” could mean PR comments vs code comments; plan requires both. 
- “Globally har cheej ke liye” could include external collaboration repos; plan scopes until names/pins confirmed. 
- Census generated docs are stale; regen + reconciliation before issue creation. 
- Some `code` defects in `DEFECTS.md` are path-stale/verified-not-a-bug; don't auto-create. 
- `DECISIONS.md` append-only; no rewrite. 
- `origin-site` has own `AGENTS.md` Next.js rules + separate repo; no Fusion `.git` submodule registration. 
- GitHub label `wontfix` white `ffffff` replaced with `6e7781` for professional contrast in proposal. 
- GitHub template `labels` doesn't recolor labels; actual label API must be updated. 
- No GitHub writes, commits, pushes, merges, remote edits, `.git` edits, source edits performed yet. 

## Blocking clarifications for user

1. `_colab` exact path? It wasn't found. And `_colab/triage` shape? 
2. Issue target: `origin-labs-ai/transformers` only first, then all three + origin-site, or create all issues on `origin-labs-ai/transformers`? 
3. `pandacode` canonical repo/owner/pin/provenance? `origin-router` canonical repo/path? `origin-site` canonical `https://github.com/origin-labs-ai/origin-site.git` correct? 
4. `origin-site` local remote update to `origin-site.git` approved via `git remote set-url`, or leave local remote alone? 
5. “Comments karne parenge” PR comments, code comments, issue comments, or all three? Plan assumes all three. 
6. Label palette approve proposal, or provide exact hex per category? 
7. “Globally har cheej” include `origin-site`, `pandacode`, `origin-router`, vendored `code/windows`, `code/payloads`, `origin-site/node_modules`, `_archive`, `publication`, or only Fusion + 2 submodules + named collaborations? 
8. Append rule as `D-32` or different id? 
9. Confirm execution may modify files + GitHub labels/issues; no commit/push/merge. 
