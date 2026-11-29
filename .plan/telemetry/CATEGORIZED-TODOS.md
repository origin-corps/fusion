# Fusion Superproject — Categorized To-Dos (poore project, total ka total)

> Generated from a live scan: open `- [ ]` checkboxes across `.plan/`, `transformers/`, `code/`
> (excluding generated/archived/vendored/third-party trees), `.plan/review-tracking/FIX_QUEUE.json`,
> and merged session to-dos; plus existing GitHub issues. **Categorization is heuristic** (light / medium / hard / critical / research) with extra labels per item; adjust freely.
> Regen counts: `python .plan/.rea-tmp/census.py` . Gate: `python .plan/telemetry/gen_dashboard.py`.
>
> **2026-11-29 re-verification:** the Summary block is re-checked live this round —
> checkbox source 116 = 43 (TODO-TREE) + 58 (DEFECTS.md) + 15 (onyx bundle-plugin
> reference checklists) ✓ · FIX_QUEUE 51 ✓ · `merged-session` 21 unchanged. Detail tables
> below remain the 2026-11-18 categorisation snapshot (heuristic labels, adjust freely);
> the GitHub issue counts (5/6/7) are external state, not re-verified this round.

## Summary

**Total unique to-dos/issues: 189**

### By category

- **Critical (critical): 34**
- **Hard (hard): 27**
- **Medium (medium): 69**
- **Research (research): 38**
- **Light (halke) (light): 21**

### By repo attribution

- `fusion`: 113
- `code`: 69
- `transformers`: 7

### By source

- `checkbox`: 117
- `FIX_QUEUE`: 51
- `merged-session`: 21

### Existing GitHub issues already open (not duplicated)

- `origin-labs-ai/fusion`: 5
- `origin-labs-ai/transformers`: 6
- `origin-labs-ai/code`: 7

---

## Critical — 34

| # | To-do | repo | source | location | labels |
|---|-------|------|--------|----------|--------|
| 1 | A deadline that fires after the tool has already resolved converts a successful result into a spurious TOOL_TIMEOUT — The wrapper arms deadline and, after awaiting next, unconditionally replaces whatever came back with toolTimeoutResult whe | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/guard/timeout-policy/src/index.ts` | `kind:correctness` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 2 | A misspelled launcher flag is reported as "--profile <name> is required" — Because the first unknown token starts the app-argument boundary (`allowUnknownOption()` + `passThroughOptions()`, lines 127-129), a typo'd launcher flag never reach | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/apps/cli/src/args.ts` | `kind:error-ux` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 3 | addToHot() hard-hangs the process once the HOT layer reaches capacity — addToHot() evicts in a synchronous while-loop, but evictFromHot() only removes the id from the LRU order (hotAccessOrder.shift()) — it does NOT remove it from this.hotC | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/cf/src/mad/utils/advanced-memory.ts` | `kind:correctness` `repo:code` `severity:critical` `source:FIX_QUEUE` `verdict:confirmed` |
| 4 | BYOK: cost is priced off the wrong map key, the budget is never enforced, and unknown-provider fallback recurses forever — Three defects in the credential/budget manager. (1) estimateCost does `baseRates[provider?.name.toLowerCase() ?? 'ope | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/cf/src/byok.ts` | `kind:security` `repo:code` `severity:high` `source:FIX_QUEUE` `verdict:confirmed` |
| 5 | closeBlock synthesizes `CallId('')` instead of a per-block identity when a tool call arrives with no id — A tool-call block opened because the wire carried `tool_calls` deltas but never a `call.id` assembles to `{ id: CallId(''), name: bloc | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/llm/llm-deepseek/src/translate.ts` | `kind:correctness` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 6 | CRIT code/packages/cf/src/mad/core/god-runtime.ts:3015 unbounded discussion loop | `code` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:crit` `repo:code` `source:checkbox` |
| 7 | CRIT code/packages/cf/src/mad/core/god-runtime.ts:3679 VerificationEngine Math.random() | `code` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:crit` `repo:code` `source:checkbox` |
| 8 | CRIT code/packages/cf/src/mad/utils/advanced-memory.ts:427 addToHot() hard-hang | `code` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:crit` `repo:code` `source:checkbox` |
| 9 | Critical safety boundaries are early and explicit. | `code` | `checkbox` | `code/windows/onyx/resources/app/resources/plugins/bundle-plugins/better-harness/references/coding-agent-practices/agents-md-review.md` | `repo:code` `source:checkbox` |
| 10 | Default 'context-clear' stop policy can never fire — executeTask's discussion loop is unbounded — GodRuntime hard-codes stopPolicy: 'context-clear' (line 5646) and drives discussion with `while (shouldContinue) { ... shouldContinue = discus | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/cf/src/mad/core/god-runtime.ts` | `kind:correctness` `repo:code` `severity:critical` `source:FIX_QUEUE` `verdict:confirmed` |
| 11 | deleteComposition's containment guard is a raw prefix test without a path separator — `preset.path.startsWith(dir)` accepts any path that shares a string prefix with the writable root. With two configured `user` roots `/a/b` and `/a/b2`, a  | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/preset/agent-presets/src/authoring.ts` | `kind:correctness-path-containment` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 12 | drainPipe leaks 3-4 native koffi slots per iteration and busy-polls the event loop at 1 kHz — The drain loop allocates three `allocUint32()` slots (each a `koffi.alloc`, never freed — see `ffi.ts` `allocUint32`) on *every* iteration plus a  | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/sandbox/sandbox-windows-acl/src/spawn.ts` | `kind:performance-resource` `repo:code` `severity:high` `source:FIX_QUEUE` `verdict:confirmed` |
| 13 | EventBus.request leaks a permanent listener on every timeout and cross-delivers responses between concurrent callers — Two independent bugs in the request/response correlation. (a) The timeout branch only sets settled and rejects — it never | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/cf/src/mad/core/god-runtime.ts` | `kind:correctness` `repo:code` `severity:high` `source:FIX_QUEUE` `verdict:confirmed` |
| 14 | Gauntlet quality gate is simulated: critic verdict is Math.random(), so the gate passes by looping — In executeTask Phase 5 the blind critic is `winner: Math.random() > 0.3 ? 'bar' : 'artifact'` and the builder is a no-op that echoes its fe | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/cf/src/mad/core/god-runtime.ts` | `kind:correctness` `repo:code` `severity:high` `source:FIX_QUEUE` `verdict:confirmed` |
| 15 | JSON-RPC output writes are fire-and-forget with no callback and no 'error' listener — a broken stdio pipe becomes an uncaught EPIPE crash — `write()` calls `this.output.write(json)\n` with neither a completion callback nor any error contain | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/sdk/protocol/src/transport.ts` | `kind:missing-error-handling` `repo:code` `severity:medium` `source:FIX_QUEUE` `verdict:confirmed` |
| 16 | PolicyAgentTreeManager.terminateAgent never removes nodes from the tree, permanently exhausting maxTotalAgents — terminateAgent() recursively marks descendants 'active'→'terminated' and clears childrenIds, but never deletes anything from th | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/cf/src/mad/core/god-runtime.ts` | `kind:correctness` `repo:code` `severity:medium` `source:FIX_QUEUE` `verdict:confirmed` |
| 17 | Production readiness gate returns READY on three fabricated, hard-coded criteria — computeGateResult() builds criteriaMet with `testsPass: true`, `performanceOk: true`, `documented: true` — all literal, with the authors' own comments admitt | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/cf/src/mad/core/god-runtime.ts` | `kind:correctness` `repo:code` `severity:high` `source:FIX_QUEUE` `verdict:confirmed` |
| 18 | Responses carrying a string JSON-RPC id are silently dropped, permanently poisoning the pooled LSP instance — `dispatch()` accepts a server->client *request* for a string id (line 246), but a *response* is gated on `typeof id === 'number'`. | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/lsp/lsp-stdio/src/connection.ts` | `kind:correctness` `repo:code` `severity:medium` `source:FIX_QUEUE` `verdict:confirmed` |
| 19 | Sandbox denial is inferred from a raw stderr substring, so ordinary permission errors are reported as policy denials — `matchesSignature` returns true for any non-zero exit whose stderr merely *contains* one of the backend's denial substrin | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/shell/bash-sandbox/src/helpers.ts` | `kind:correctness-classification` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 20 | Spill artifacts are never deleted anywhere in the spill stack — unbounded disk growth in the OS temp dir — `saveTextFile` creates `<root>/session-<hash>/<random>-<name>` on every oversized tool result and there is no delete, purge, TTL, quo | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/spill/spill-local/src/store.ts` | `kind:resource-leak` `repo:code` `severity:medium` `source:FIX_QUEUE` `verdict:confirmed` |
| 21 | subagentChildren retains strong Agent references released only by a subagent/end edge that may never arrive — subagent/start stores the live Agent object in a Map keyed by runId, and only subagent/end removes it. If the end edge is not emit | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/hooks/hooks-claude-code/src/index.ts` | `kind:correctness` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 22 | The default `stdio: 'pipe'` confined spawn path never places the child in a kill-on-close job — `spawnSandboxedInherited` (used by the runner) creates a `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE` job, starts the child suspended, assigns it, then  | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/sandbox/sandbox-windows-acl/src/spawn.ts` | `kind:correctness-orphan-processes` `repo:code` `severity:medium` `source:FIX_QUEUE` `verdict:confirmed` |
| 23 | tools/list pagination loop is unbounded — a buggy MCP server can hang plugin activation and unload forever — `syncTools` drains pages with a bare `do { ... cursor = response.nextCursor } while (cursor)`. There is no page cap, no seen-cursor | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/mcp/mcp-client/src/tools.ts` | `kind:correctness` `repo:code` `severity:high` `source:FIX_QUEUE` `verdict:confirmed` |
| 24 | VerificationEngine decides pass/fail with Math.random() — the whole verification gate is a coin flip — Every registered check (micro-syntax, gen-security, adv-counterexample, …) has an executor that does nothing but return status:'pending'. | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/cf/src/mad/core/god-runtime.ts` | `kind:correctness` `repo:code` `severity:critical` `source:FIX_QUEUE` `verdict:confirmed` |
| 25 | Windows process inspector leaks native koffi memory on every liveness probe — `allocNative` calls `koffi.alloc()`, which allocates process-lifetime native memory that is only released by `koffi.free()`. There is no `koffi.free` call anywher | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/subprocess/subprocess-local/src/windows-inspector.ts` | `kind:performance-resource` `repo:code` `severity:high` `source:FIX_QUEUE` `verdict:confirmed` |
| 26 | writeFileAtomic never fsyncs the temp file or the parent directory — credentials and settings documents are not crash-durable — The temp file is written and immediately renamed with no `fsync` on the file handle and no `fsync` on the parent | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/util/atomic-write/src/index.ts` | `kind:durability-data-loss` `repo:code` `severity:high` `source:FIX_QUEUE` `verdict:confirmed` |
| 27 | HIGH cordis-host-runner/guard.ts:685 sandbox escapable | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:fusion` `source:checkbox` |
| 28 | HIGH god-runtime.ts:928 EventBus listener leak | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:fusion` `source:checkbox` |
| 29 | T5.3 Security audit 2/10 — MX quarantine enforcement (no MX id sneaks into wire path) | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t5.3` `repo:fusion` `source:checkbox` |
| 30 | T6.4 Security audit 3/10 — generation paths (V20 class: JIT-emitted C++ bounds) | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t6.4` `repo:fusion` `source:checkbox` |
| 31 | T8.2 Security audit 4–10 across Inferno (memory-safety, dead code, bench honesty) | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t8.2` `repo:fusion` `source:checkbox` |
| 32 | CRIT transformers/src/codec/block_codec.cpp:401 sc_f[256] stack overflow (n>8192) | `transformers` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:crit` `repo:transformers` `source:checkbox` |
| 33 | HIGH transformers/src/model/kv_cache.cpp:876 mutex race | `transformers` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:transformers` `source:checkbox` |
| 34 | HIGH transformers/src/model/transformer.cpp:363 GQA kh OOB | `transformers` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:transformers` `source:checkbox` |

---

## Hard — 27

| # | To-do | repo | source | location | labels |
|---|-------|------|--------|----------|--------|
| 1 | `clientDocumentTitle` silently no-ops if the title placeholder ever drifts — The plugin rewrites the document title by string-replacing the literal `<title>CF Local Build</title>`. If that exact substring is absent — someone edits `index.ht | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/apps/web/vite.config.ts` | `kind:correctness` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 2 | A bundle resolution failure is treated as "not a bundle", silently removing it from cf.profile.bundles — `exportsPatch` collapses *any* `resolveBundleDir` failure into `false` (comment: "npm reported success yet the package is unresolvable  | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/apps/cli/src/plugin.ts` | `kind:correctness` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 3 | allowScripts hint misses npm's other git-host shorthands (gitlab:, bitbucket:, git://) — reference/README.md promises that "Git-hosted plugins that ship sources build during install through their `prepare` script, the first `add` fails with | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/apps/cli/src/plugin.ts` | `kind:error-ux` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 4 | Every search request re-materializes every attached session's full document set + sha256 fingerprint, and the index rebuilds persisted_docs rows for each persisted session once per process — all on the request path — `_reconcile` runs on ev | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/session-query/session-query-sqlite/src/index.ts` | `kind:performance` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 5 | findProjectRoot treats an fs provider failure as "no marker" and keeps walking up, silently adopting an ancestor project's instructions — `existsAsMarker` collapses *every* provider exception into `false`, so a transient `ctx.fs` failure on | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/context/agent-instructions/src/files.ts` | `kind:correctness` `repo:code` `severity:medium` `source:FIX_QUEUE` `verdict:confirmed` |
| 6 | LLMProviderManager.stream() converts a failed stream into a successful empty completion — stream() wraps the per-provider generator in try/catch and, on any error (HTTP 4xx/5xx, abort, network), yields a final chunk with `delta: ''` and `is | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/cf/src/mad/core/god-runtime.ts` | `kind:correctness` `repo:code` `severity:high` `source:FIX_QUEUE` `verdict:confirmed` |
| 7 | mux/host SSE fan-out has no backpressure: FrameQueue buffers every session event for a stalled client without bound — `FrameQueue.push()` unconditionally appends to an unbounded array and `iterate()` is the only drain point. `sseResponse` ( | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/host/apiproxy/src/api-proxy.ts` | `kind:performance` `repo:code` `severity:medium` `source:FIX_QUEUE` `verdict:confirmed` |
| 8 | npm-not-found detection is unreachable on win32 — wrong message and wrong exit code — `result.error.code === 'ENOENT'` is how spawn reports a missing executable, but that only happens when no shell is used. On win32 the code deliberately se | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/apps/cli/src/plugin.ts` | `kind:correctness` `repo:code` `severity:high` `source:FIX_QUEUE` `verdict:confirmed` |
| 9 | StateManager rejects legal MAD pipeline configs; AdvancedMADEngine's finally block masks the original error — transitionTo() THROWS on any transition not in the allow-list, and executeTask awaits it at every phase. 'PLANNING' only permits [ | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/cf/src/mad/core/god-runtime.ts` | `kind:correctness` `repo:code` `severity:high` `source:FIX_QUEUE` `verdict:confirmed` |
| 10 | win32 shell:true forwards unescaped argv to cmd.exe, so npm arguments corrupt, expand and redirect — On win32 the npm forwarder runs through cmd.exe with `shell: true`, and Node builds the command line by simply joining `['npm', ...args].jo | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/apps/cli/src/plugin.ts` | `kind:security` `repo:code` `severity:high` `source:FIX_QUEUE` `verdict:confirmed` |
| 11 | E1a MX family CATASTROPHIC: -21..-37 dB vs same-BPW refs (Q_MX_8.5 vs Q8_0 -23.6; | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:e1` `repo:fusion` `source:checkbox` |
| 12 | E3a 105 names = ~20 distinct codecs. 54 K/K_G names from llama.cpp with ZERO K-quant internals | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:e3` `repo:fusion` `source:checkbox` |
| 13 | E3b registry bugs: format_registry.h:187 maps all 9 half-GRP -> RegFormat::Q1 (QG_24_5 -> Q1!); | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:e3` `repo:fusion` `source:checkbox` |
| 14 | F-3 ALL of E1/E2/E3 + B (quant defects) + A (review findings) go into the master PLAN now; | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:f-3` `repo:fusion` `source:checkbox` |
| 15 | G-5 **ZERO BPW violations project-wide** — name says X => wire cuts exactly X. All 27 | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:g-5` `repo:fusion` `source:checkbox` |
| 16 | HIGH home-paths:102 migration stranding | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:fusion` `source:checkbox` |
| 17 | L3 registry/planner/inferno/ste_quantizer | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `area:l3` `repo:fusion` `source:merged-session` |
| 18 | Migration: .ref GEMM/GEMV/attention kernels | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `repo:fusion` `source:merged-session` |
| 19 | Migration: quantized kernels + INT8 native + FP8 | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `repo:fusion` `source:merged-session` |
| 20 | Migration: SIMD GEMM/GEMV/attention from .ref | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `repo:fusion` `source:merged-session` |
| 21 | quant_server binds INADDR_ANY with no authentication whatsoever and reflects Access-Control-Allow-Origin: * — `QuantHTTPServer` has no auth mechanism at all: no token, no check_auth, nothing — a repo-wide search for auth/token/Authorization | `fusion` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/transformers-fusion/tools/quant_server.cpp` | `kind:security` `repo:fusion` `severity:high` `source:FIX_QUEUE` `verdict:confirmed` |
| 22 | T1 wire-budget harness + test migration | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `area:t1` `repo:fusion` `source:merged-session` |
| 23 | T4.2 Design: loop-aware quant track spec (§9b.2 Track B → written design) | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t4.2` `repo:fusion` `source:checkbox` |
| 24 | T7.1 Scope to implementable subset (OPEN-DESIGN #7) — per-unit importance/decay + | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t7.1` `repo:fusion` `source:checkbox` |
| 25 | T8.1 Full Inferno kernel + training-engine breakdown (file-by-file, call graph) | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t8.1` `repo:fusion` `source:checkbox` |
| 26 | T8.3 Gap review vs origin requirement → close every miss | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t8.3` `repo:fusion` `source:checkbox` |
| 27 | T12.1 List every PDF that ever existed in `transformers/` git history | `transformers` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t12.1` `repo:transformers` `source:checkbox` |

---

## Medium — 69

| # | To-do | repo | source | location | labels |
|---|-------|------|--------|----------|--------|
| 1 | `AGENTS.md` and `CLAUDE.md` responsibilities are split without conflicting | `code` | `checkbox` | `code/windows/onyx/resources/app/resources/plugins/bundle-plugins/better-harness/references/coding-agent-practices/agents-md-review.md` | `repo:code` `source:checkbox` |
| 2 | Approval requirements are explicit. | `code` | `checkbox` | `code/windows/onyx/resources/app/resources/plugins/bundle-plugins/better-harness/references/coding-agent-practices/agents-md-review.md` | `repo:code` `source:checkbox` |
| 3 | Blocking Stop hook force-continues the turn forever with no cap and a hardcoded stop_hook_active of false — Both bridges map a deny decision at the agent/turn-stopping extension point to agent.steer(), which enqueues into inbox.nextStep. In | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/hooks/hooks-claude-code/src/index.ts` | `kind:correctness` `repo:code` `severity:high` `source:FIX_QUEUE` `verdict:confirmed` |
| 4 | bridge() does not contain a rejection from apiHandler.fetch — the shared /api carrier surfaces carrier faults as HTTP 400 — `bridge` awaits `apiHandler.fetch(request)` with no try/catch, so a rejection escapes to the webserver's per-request | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/client/connection/src/http-bridge.ts` | `kind:missing-error-handling` `repo:code` `severity:medium` `source:FIX_QUEUE` `verdict:confirmed` |
| 5 | Commands are copy-pasteable and current. | `code` | `checkbox` | `code/windows/onyx/resources/app/resources/plugins/bundle-plugins/better-harness/references/coding-agent-practices/agents-md-review.md` | `repo:code` `source:checkbox` |
| 6 | Exact versions and non-standard tools are stated when they affect agent | `code` | `checkbox` | `code/windows/onyx/resources/app/resources/plugins/bundle-plugins/better-harness/references/coding-agent-practices/agents-md-review.md` | `repo:code` `source:checkbox` |
| 7 | HIGH code-fusion BYOK cost/budget/recursion (byok.ts:417) | `code` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:code` `source:checkbox` |
| 8 | IntelligentCache.set() double-subtracts an entry's size when eviction selects the key being replaced — set() unconditionally subtracts the old entry's estimated size up front (`this.currentSize -= estimateSize(existingEntry.value)`) but lea | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/cf/src/mad/core/god-runtime.ts` | `kind:correctness` `repo:code` `severity:medium` `source:FIX_QUEUE` `verdict:confirmed` |
| 9 | It states what not to do for risky areas. | `code` | `checkbox` | `code/windows/onyx/resources/app/resources/plugins/bundle-plugins/better-harness/references/coding-agent-practices/agents-md-review.md` | `repo:code` `source:checkbox` |
| 10 | Language is imperative and direct. | `code` | `checkbox` | `code/windows/onyx/resources/app/resources/plugins/bundle-plugins/better-harness/references/coding-agent-practices/agents-md-review.md` | `repo:code` `source:checkbox` |
| 11 | Nested modules have local instruction files where needed. | `code` | `checkbox` | `code/windows/onyx/resources/app/resources/plugins/bundle-plugins/better-harness/references/coding-agent-practices/agents-md-review.md` | `repo:code` `source:checkbox` |
| 12 | No coverage for cf plugin --help, npm-missing, or specs containing spaces — The plugin-mode tests stop at happy-path arg routing (`tests/args.spec.ts:48-58`) and two manifest-reconciliation e2e cases (`tests/built-bin.e2e.ts:625` and `:674` | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/apps/cli/tests/args.spec.ts` | `kind:testing` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 13 | npm publish paths use mutable action tags while sibling workflows SHA-pin the same actions — The publish jobs that hold registry credentials pull third-party code from a mutable ref: `pypa/gh-action-pypi-publish@release/v1` at python-releas | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/.github/workflows/landlock-run-release.yml` | `kind:security` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 14 | Root file is concise enough to stay in context comfortably. | `code` | `checkbox` | `code/windows/onyx/resources/app/resources/plugins/bundle-plugins/better-harness/references/coding-agent-practices/agents-md-review.md` | `repo:code` `source:checkbox` |
| 15 | Root file length passes the Length And Density Gates, or the overload is | `code` | `checkbox` | `code/windows/onyx/resources/app/resources/plugins/bundle-plugins/better-harness/references/coding-agent-practices/agents-md-review.md` | `repo:code` `source:checkbox` |
| 16 | Runtime-bearing projects expose a minimal, current AI-debug route naming | `code` | `checkbox` | `code/windows/onyx/resources/app/resources/plugins/bundle-plugins/better-harness/references/coding-agent-practices/agents-md-review.md` | `repo:code` `source:checkbox` |
| 17 | Stale, generated, or speculative rules are identified for removal. | `code` | `checkbox` | `code/windows/onyx/resources/app/resources/plugins/bundle-plugins/better-harness/references/coding-agent-practices/agents-md-review.md` | `repo:code` `source:checkbox` |
| 18 | Stale-file retry fires on any HTTP status whose body merely mentions a file id — a non-retriable INVALID_REQUEST becomes a duplicate upload plus an immediate re-send — `staleFile` is computed as `usedFiles.length > 0 && providerRejectedFile | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/llm/llm-deepseek/src/adapter.ts` | `kind:correctness` `repo:code` `severity:medium` `source:FIX_QUEUE` `verdict:confirmed` |
| 19 | The /permission command and the public set API write the approval-policy knob through different writers with different model-visible effects — apply takes the approval writer as a callback so the two entry points can diverge, and they do. T | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/interaction/permission-presets/src/index.ts` | `kind:correctness` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 20 | The file explains repo-specific traps, not generic programming advice. | `code` | `checkbox` | `code/windows/onyx/resources/app/resources/plugins/bundle-plugins/better-harness/references/coding-agent-practices/agents-md-review.md` | `repo:code` `source:checkbox` |
| 21 | (medium/low list: findings.json) | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `repo:fusion` `source:checkbox` |
| 22 | C-1 bench_bitnet_comparison hardcoded % claims vs actual bpw (Q-10) | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:c-1` `repo:fusion` `source:checkbox` |
| 23 | C-3 bench_industry_real: no Q_12/Q_24 in singles list; tiers missing high-BPW bands | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:c-3` `repo:fusion` `source:checkbox` |
| 24 | D-2 CMake QUANT_BUILD_ADAPTERS=OFF by default — adapters/tools not built in default CI config | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:d-2` `repo:fusion` `source:checkbox` |
| 25 | E1b 8-bit K-variants lose on real data: QG_8_K_L/M/H@8.5 (53.60) vs Q8_0 (59.75) = -6.15. | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:e1` `repo:fusion` `source:checkbox` |
| 26 | E1c INT8 uniform @8.125: no exact slot (Q8@8.0 -1.9; @8.5 +2.2). | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:e1` `repo:fusion` `source:checkbox` |
| 27 | E2a name-vs-wire 27 GAPS ALIVE: QG2 name says 2.0 wire cuts 2.625 (+31%), QG3/4/8/12/16/24 +0.5, | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:e2` `repo:fusion` `source:checkbox` |
| 28 | E2b QG6/QG_6_K tails n=8..15 1-byte overrun: quant_6k d-only path (block_codec.cpp:1077-1121) | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:e2` `repo:fusion` `source:checkbox` |
| 29 | F-0 Q-10 (BitNet bench honesty) and Q-11 (NEW ternary wire format) = DO NOT BUILD. Dropped by user. | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:f-0` `repo:fusion` `source:checkbox` |
| 30 | F-1 L/M/H rule (user's example, apply same pattern across families): | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:f-1` `repo:fusion` `source:checkbox` |
| 31 | F-2 Format count will SHRINK from 105 — how many remains is fine, as long as F-1 and all | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:f-2` `repo:fusion` `source:checkbox` |
| 32 | FIX ledger sync — DEFECTS.md + TODO-TREE.md vs real code state | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `repo:fusion` `source:merged-session` |
| 33 | FIX Z3 — 7 conflicting SHA256_TEST_LOG.md copies | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `repo:fusion` `source:merged-session` |
| 34 | G-1 Binary: Q_1 = binary, EXACT 1.0 BPW (wire = name). Permanent. | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:g-1` `repo:fusion` `source:checkbox` |
| 35 | G-3 M tier: exact 1.25 BPW; quality must sit BETWEEN L (1.0 binary) and H (1.5 ternary). | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:g-3` `repo:fusion` `source:checkbox` |
| 36 | G-4 GRP families (Q_G_*) bhi SAME L/M/H rule follow karenge (L retired / M mid-BPW / H top). | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:g-4` `repo:fusion` `source:checkbox` |
| 37 | G-6 Operation name: **Operation Clean**. Scope = G-1..G-5 + E1/E2/E3 + F-1..F-3 + B + A. | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:g-6` `repo:fusion` `source:checkbox` |
| 38 | HIGH cordis-client-runner:182 wedged transition | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:fusion` `source:checkbox` |
| 39 | HIGH cordis-host-runner:210 orphan fiber | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:fusion` `source:checkbox` |
| 40 | HIGH god-runtime.ts:2146 StateManager rejects legal configs | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:fusion` `source:checkbox` |
| 41 | HIGH god-runtime.ts:401 stream failure -> empty success | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:fusion` `source:checkbox` |
| 42 | HIGH god-runtime.ts:5264 Production gate fabricated | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:fusion` `source:checkbox` |
| 43 | HIGH god-runtime.ts:5878 Gauntlet simulated | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:fusion` `source:checkbox` |
| 44 | HIGH hooks-claude-code:270 infinite stop | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:fusion` `source:checkbox` |
| 45 | HIGH settings:621 concurrent edit loss | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:fusion` `source:checkbox` |
| 46 | HIGH web scaffold.ts:898 Windows no-op | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:fusion` `source:checkbox` |
| 47 | L5 consumers (adapter/import/benches) | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `area:l5` `repo:fusion` `source:merged-session` |
| 48 | L5 consumers (write_quant_mixed, import whitelist) | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `area:l5` `repo:fusion` `source:merged-session` |
| 49 | Q-1 Q_12 plain encoder suboptimal scale fit: 41.45 dB@n=256 vs K_H (24 iters) ~59 dB. | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:q-1` `repo:fusion` `source:checkbox` |
| 50 | Q-10 BitNet comparison bench prints FALSE claims (says "QUANT Mixed (1.50 bpw) WINS at LOWER bpw" | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:q-10` `repo:fusion` `source:checkbox` |
| 51 | Q-11 Ternary (QuantEngine {-1,0,+1}) exists only as in-memory engine; not a wire format. | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:q-11` `repo:fusion` `source:checkbox` |
| 52 | Q-2 Q_6 same issue (3 iters, no golden section): 31.08 dB@256 | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:q-2` `repo:fusion` `source:checkbox` |
| 53 | Q-3 Q_3 same issue: 11.91 dB@256 (cap 1.0 NMSE barely passes at 0.064) | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:q-3` `repo:fusion` `source:checkbox` |
| 54 | Q-4 Q_G_12 budget formula suspicious: grp12_compound_fits requires | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:q-4` `repo:fusion` `source:checkbox` |
| 55 | Q-6 MX mixes far behind plain at same BPW (Q_MX_8_5 24.76dB vs Q_8 43.17; Q_G_MX_16_5 40.75 vs Q_16 89.95). | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:q-6` `repo:fusion` `source:checkbox` |
| 56 | Q-7 Q_G_12 (43.77 dB) worse than Q_G_8 (45.30 dB) — quality inversion at higher BPW. grp12 compound | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:q-7` `repo:fusion` `source:checkbox` |
| 57 | Q-8 Q_G_16_K_* shows 16.00 claimed vs 16.5 wire in audit row (Q_G_16_K_L 89.95@16.00) — wire table says 16.5. Check types.h format_bpw for Q_G_16_K_* == 16.0? MISMATCH with Q_G_16 = 16.5. | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:q-8` `repo:fusion` `source:checkbox` |
| 58 | Q1 fit_scale_true_mse + Q2 bench honesty | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `repo:fusion` `source:merged-session` |
| 59 | Re-measure honest SIMD kernel baseline | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `repo:fusion` `source:merged-session` |
| 60 | Re-measure true SIMD kernel baseline | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `repo:fusion` `source:merged-session` |
| 61 | T1 test_wire_budgets.cpp harness | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `area:t1` `repo:fusion` `source:merged-session` |
| 62 | T13.2c Appendix: annotated source-file cards fill the page count to exactly 512 | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t13.2` `repo:fusion` `source:checkbox` |
| 63 | T13.2e **PENDING (2026-11-14) — publication build round in flight, uncommitted.** | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t13.2` `repo:fusion` `source:checkbox` |
| 64 | T15.2 `pdfinfo` proof for both 512-page artifacts | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t15.2` `repo:fusion` `source:checkbox` |
| 65 | T7.3 Bench wiring (CS-Bench / D&CC-Bench / MQC-Bench parity targets §4) | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t7.3` `repo:fusion` `source:checkbox` |
| 66 | T9.3 Ledger tags updated as items close (nothing silently open) | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t9.3` `repo:fusion` `source:checkbox` |
| 67 | HIGH transformers/src/inference/generator.cpp:242 empty prompt underflow | `transformers` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:transformers` `source:checkbox` |
| 68 | HIGH transformers/src/inference/inference_paging.cpp:263 pool size wrap | `transformers` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:transformers` `source:checkbox` |
| 69 | HIGH transformers/src/tokenizer/bpe_tokenizer_bpe.cpp:511 unvalidated vs/len | `transformers` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:high` `repo:transformers` `source:checkbox` |

---

## Research — 38

| # | To-do | repo | source | location | labels |
|---|-------|------|--------|----------|--------|
| 1 | Baseline instruction load reads every candidate file in full before the render budget is applied — no aggregate read cap — `loadBaselineInstructionSet` discovers the user-global file plus every candidate in every directory of the root→cwd c | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/context/agent-instructions/src/files.ts` | `kind:resource-leak` `repo:code` `severity:medium` `source:FIX_QUEUE` `verdict:confirmed` |
| 2 | First-pass image offload budgets against master attachment bytes, so the second pass drops roughly 4x more images than the bound needs — `toPiContextWithImages` runs `offloadRequestImagesWithPolicy` twice. The first pass (line 229-234) supp | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/llm/llm-pi-ai/src/context.ts` | `kind:correctness` `repo:code` `severity:medium` `source:FIX_QUEUE` `verdict:confirmed` |
| 3 | Handler throw on a shared RPC channel answers a bare-text HTTP 500 instead of a server-response envelope — `rpcFetchHandler` catches a rejection from `handler(...)` and returns `new Response(`handler failure: ${String(error)}`, { status: 50 | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/client/connection/src/rpc-host.ts` | `kind:missing-error-handling` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 4 | Linux PTY readiness polling enumerates all of /proc (plus per-thread syscall and /proc/<pid>/mem reads) every 50 ms — `LocalPtySession.pollReadiness` (terminal-bash/src/session.ts:432) runs every `pollIntervalMs` (default 50) while any fore | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/subprocess/subprocess-local/src/process-inspector.ts` | `kind:performance` `repo:code` `severity:high` `source:FIX_QUEUE` `verdict:confirmed` |
| 5 | macOS isAlive() re-runs a full `ps -axo` for every identity on every poll — `MacProcessInspector.isAlive` shells out to `/bin/ps -axo pid=,ppid=,lstart=` and reparses the whole process table *per call*. `LocalTerminalHandle.survivors(member | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/subprocess/subprocess-local/src/process-inspector.ts` | `kind:performance` `repo:code` `severity:medium` `source:FIX_QUEUE` `verdict:confirmed` |
| 6 | One unadmittable image in an MCP result collapses every image block to the same generic diagnostic — `prepareImageProjection`'s final `catch` (the `attachments.saveImages(decoded)` path) projects *every* image block through `block => ({ typ | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/mcp/mcp-client/src/tools.ts` | `kind:correctness` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 7 | Patched node-pty honors CF_NODE_PTY_SPAWN_HELPER, letting env control which binary is executed as the PTY spawn helper — The local patch makes node-pty's unixTerminal.js read `process.env.CF_NODE_PTY_SPAWN_HELPER` and, if set, `path.resolve | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/patches/node-pty@1.2.0-beta.15.patch` | `kind:security` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 8 | Session-log ZIP entry paths are built from an unvalidated ImageAttachmentRef parsed out of the stored log — `collectImageRefs` walks the raw JSONL of the exported artifact and does `refs.set(String(ref.attachmentId), ref)` with no shape val | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/host/apiproxy/src/session-export.ts` | `kind:security` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 9 | session.list re-walks the whole project/session directory tree once per cold blank session — `listVisibleSessionSummaries()` runs `summarizeCold()` for every persisted session that is not attached. A cold session whose projection-cache hint | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/host/apiproxy/src/api-proxy.ts` | `kind:performance` `repo:code` `severity:high` `source:FIX_QUEUE` `verdict:confirmed` |
| 10 | The duplication gate excludes all test code and all JS, in the loosest mode — `npm run duplication` (`jscpd --config .jscpd.json packages scripts`) is a blocking gate in `ci-primary`, `ci-consumers` and `ci-windows-observational`, but the c | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/.jscpd.json` | `kind:config` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 11 | The HTTP bridge collapses multi-valued response headers when re-emitting them onto the node response — `Object.fromEntries(response.headers.entries())` produces one value per header name, so any header the upstream `Response` carries more t | `code` | `FIX_QUEUE` | `C:/Users/thaku/Workspaces/fusion/code-fusion/packages/client/connection/src/http-bridge.ts` | `kind:correctness` `repo:code` `severity:low` `source:FIX_QUEUE` `verdict:unverified-low` |
| 12 | C-2 test_format_audit PSNR floors too lax (cap 20 dB says "sanity"; Q_12 46 dB passes | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:c-2` `repo:fusion` `source:checkbox` |
| 13 | E2c test_format_audit weak: only N=256, sigma-1.0, tolerance 1e-3 (header claims 0.0001), | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:e2` `repo:fusion` `source:checkbox` |
| 14 | Inferno complete to its spec + 32x evidence | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `repo:fusion` `source:merged-session` |
| 15 | Inferno complete to SPEC-INFERNO + 32x evidence | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `repo:fusion` `source:merged-session` |
| 16 | Migration: backends capability matrix + fail-loud | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `repo:fusion` `source:merged-session` |
| 17 | Migration: backends capability matrix fail-loud | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `repo:fusion` `source:merged-session` |
| 18 | Q-5 Q_12_K_L/M/H: L==M identical wire+search? Audit shows K_L 46.36 == K_M 47.93 slightly better. | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:q-5` `repo:fusion` `source:checkbox` |
| 19 | Q-9 test_format_audit Q_MX rows: Q_MX_16_5 45.51 dB vs Q_MX_12_5 46.97 — inversion (16>12 should be better). | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:q-9` `repo:fusion` `source:checkbox` |
| 20 | T1.3 S/G depth-axis variant pick (OPEN-DECISION #13) | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t1.3` `repo:fusion` `source:checkbox` |
| 21 | T1.4 Loop-µP ×1/N scaling ruling (#16) · T=2 fixed-depth baseline (#17) · exit-distribution | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t1.4` `repo:fusion` `source:checkbox` |
| 22 | T1.5 U-curve on WEIGHT-TIED looped model (OPEN-UNKNOWN #11) — experiment design + run | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t1.5` `repo:fusion` `source:checkbox` |
| 23 | T1.6 Stability above few-B params (OPEN-UNKNOWN #23) — literature + experiment design | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t1.6` `repo:fusion` `source:checkbox` |
| 24 | T10.4 Standard: "every detail, opened up" - operator will run research audit x3 for | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t10.4` `repo:fusion` `source:checkbox` |
| 25 | T12.2 Compare vs disk + `.plan/_archive`; recover missing ones from history | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t12.2` `repo:fusion` `source:checkbox` |
| 26 | T13.1 Research audit x3 for publishability (operator is running this) | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t13.1` `repo:fusion` `source:checkbox` |
| 27 | T13.2b Body: superproject, D-01..D-30, engine, quantization ladder, seats, research, | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t13.2` `repo:fusion` `source:checkbox` |
| 28 | T2.1 §5d market-scan refresh (any 2026-11 papers missed) — browser pass | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t2.1` `repo:fusion` `source:checkbox` |
| 29 | T2.2 Baseline bench spec (§9) — traditional vs looped head-to-head protocol | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t2.2` `repo:fusion` `source:checkbox` |
| 30 | T3.1 Quality floor rulings: D-12 scale fitting · D-13 MX quarantine · D-14 bench honesty | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t3.1` `repo:fusion` `source:checkbox` |
| 31 | T3.4 install_test duplicate header ruling (magic_size_=15 deliberate stale fixture vs fix) | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t3.4` `repo:fusion` `source:checkbox` |
| 32 | T4.3 Shared-vs-separate weights ruling (OPEN-DECISION #5) — sets parameter count | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t4.3` `repo:fusion` `source:checkbox` |
| 33 | T4.4 KV-cache policy for T loops (OPEN-DECISION #22) — naive vs shared-KV (15→4 sets) | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t4.4` `repo:fusion` `source:checkbox` |
| 34 | T5.1 **Research pass (browser)**: mixed-format / bit-mixing quantization literature — | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t5.1` `repo:fusion` `source:checkbox` |
| 35 | T5.2 MX family ruling (D-13 quarantine vs fix) informed by T5.1 | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t5.2` `repo:fusion` `source:checkbox` |
| 36 | T6.1 NCM full read — arXiv 2610.14162 Appendix F.1.1 + I (OPEN-RESEARCH #10) — browser | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t6.1` `repo:fusion` `source:checkbox` |
| 37 | T7.2 Stack choice ruling (OPEN-DECISION #8) — which of the 3 parallel stacks EAIN sits on | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t7.2` `repo:fusion` `source:checkbox` |
| 38 | T9.4 **GRAPHIFY reminder (operator, 2026-11-12): regenerate the full `fusion/` graph** with | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t9.4` `repo:fusion` `source:checkbox` |

---

## Light (halke) — 21

| # | To-do | repo | source | location | labels |
|---|-------|------|--------|----------|--------|
| 1 | It avoids duplicating README/docs. | `code` | `checkbox` | `code/windows/onyx/resources/app/resources/plugins/bundle-plugins/better-harness/references/coding-agent-practices/agents-md-review.md` | `repo:code` `source:checkbox` |
| 2 | Most guidance is non-inferable from code, README, or standard framework | `code` | `checkbox` | `code/windows/onyx/resources/app/resources/plugins/bundle-plugins/better-harness/references/coding-agent-practices/agents-md-review.md` | `repo:code` `source:checkbox` |
| 3 | E3c README.md:237 "No external quantization schemes implemented or referenced anywhere" is FALSE | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:e3` `repo:fusion` `source:checkbox` |
| 4 | FIX Z2 — casing QUANT→Quant (146 ALL-CAPS symbols) | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `repo:fusion` `source:merged-session` |
| 5 | G-2 Ternary: Q_1_5 family ka H variant = PURE TERNARY (−1/0/+1), renamed style Q_1_K_H, | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:g-2` `repo:fusion` `source:checkbox` |
| 6 | Q-12 Q_1 (1.0 bpw) 3.53 dB vs BitNet 1-bit — check head-to-head on real weights. | `fusion` | `checkbox` | `.plan/review-tracking/DEFECTS.md` | `area:q-12` `repo:fusion` `source:checkbox` |
| 7 | T1.2 Loop-exit policy decision (OPEN-DECISION #6) — evidence note → operator ruling | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t1.2` `repo:fusion` `source:checkbox` |
| 8 | T11.1 Inventory `.plan/_archive` (md/pdf/docx counts, duplicate detection) | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t11.1` `repo:fusion` `source:checkbox` |
| 9 | T11.2 Mine EVERY doc; rename ours to current naming (Sol 4 Flash etc.) and copy into | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t11.2` `repo:fusion` `source:checkbox` |
| 10 | T11.3 Cross-link mined docs from master plan + BLUEPRINT | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t11.3` `repo:fusion` `source:checkbox` |
| 11 | T12.3 Same check on the superproject repo history (fetched origin/main) | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t12.3` `repo:fusion` `source:checkbox` |
| 12 | T12.4 Per-doc status report: in-git / recovered / missing | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t12.4` `repo:fusion` `source:checkbox` |
| 13 | T13.2 Research report **PDF + DOCX** - same page-block model, **exactly 512 pages each**, | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t13.2` `repo:fusion` `source:checkbox` |
| 14 | T13.2a Cover + title page + document-control page + manual TOC (looks-first) | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t13.2` `repo:fusion` `source:checkbox` |
| 15 | T13.2d Verify with `pdfinfo` (PDF) and Word COM -> `pdfinfo` (DOCX); both must read 512 | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t13.2` `repo:fusion` `source:checkbox` |
| 16 | T15.3 Manifest (`docgen/manifest.json`) + dashboard section + TODO checkboxes updated | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t15.3` `repo:fusion` `source:checkbox` |
| 17 | T4.1 Research: LoopQ/LoopQuant at **1.5 BPW** feasibility note (browser — their numbers | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t4.1` `repo:fusion` `source:checkbox` |
| 18 | T6.2 DSpine §3c spec × NCM §3b spec → **merger design** (one generation mechanism doc) | `fusion` | `checkbox` | `.plan/telemetry/TODO-TREE.md` | `area:t6.2` `repo:fusion` `source:checkbox` |
| 19 | V1 verify + dominance bench | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `area:v1` `repo:fusion` `source:merged-session` |
| 20 | Z1 dead code + Z2 QUANT→Quant casing | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `repo:fusion` `source:merged-session` |
| 21 | Z1 zero dead code + Z2 casing | `fusion` | `merged-session` | `.plan/telemetry/MERGED-SESSION-TODOS.md` | `repo:fusion` `source:merged-session` |
