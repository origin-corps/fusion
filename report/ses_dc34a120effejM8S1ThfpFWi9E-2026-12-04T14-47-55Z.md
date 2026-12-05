# D-55 FULL SESSION REPORT

- **sessionID**: `ses_dc34a120effejM8S1ThfpFWi9E`
- **UTC timestamp**: 2026-12-04T14-47-55Z (started ~2026-12-04T11-38Z; date today Fri Dec 04 2026)
- **working repo**: `C:\Users\thaku\Workspaces\fusion` (Fusion superproject); work in submodule `C:\Users\thaku\Workspaces\fusion\transformers` (branch `feat/inferno-kernel-backends`)
- **build dir (scratch, gitignored)**: `C:\Users\thaku\Workspaces\fusion\transformers\.ztmp\cli-adapters-test`
- **built binaries**: `transformers-cli.exe`, `transformers-tui.exe`, aliases `transformers.exe`, `tf.exe`, `transformers-fusion-cli.exe`
- **compiler**: clang 22.1.7, C++20, Ninja, Release, `QUANT_BUILD_TOOLS=ON`, `QUANT_BUILD_ADAPTERS=ON`
- **no secrets** in outputs. **No commit/push/merge.** **NOT Inferno.** **NOT llama.cpp.** No fake.

---

## 1. Goal

Build ONE CLI `transformers-cli` exposing ALL repo functionality, styled like llama.cpp `llama-cli` but MY repo functions; correct naming; **build interactive `transformers-tui`**; **fix conversion speed + target exactly 1.75 BPW `Q_1_K_H`/`Q_MX_1_K_H`**; install + aliases; **remove noise lines**; honest no-fake no-test-weakening.

## 2. CLI vs TUI (corrected)

- **`transformers-cli`** = **scriptable ONE-SHOT + exit**. Correct.
- **`transformers-tui`** = **NEW separate INTERACTIVE, stays-open** terminal UI. **Menu + arrow keys** (Up/Down; Home/End; PgUp/PgDn), **Enter** to run, **`q` or Esc** to quit. It re-execs `transformers-cli` for real actions. `transformers-tui --help` / `--version`. **This corrects my earlier error conflating CLI and TUI.**

## 3. Naming

- startup screen prints exactly **`TRANSFORMERS`** in **VERY BOLD block pixels** `█`, **WHITE color only** (ANSI bold `\x1b[1;37m`, no other colors). **PowerShell 5.1 UTF-8**: tries `SetConsoleOutputCP(CP_UTF8)` + `ENABLE_VIRTUAL_TERMINAL_PROCESSING`; shell tip `chcp 65001; [Console]::OutputEncoding=[System.Text.Encoding]::UTF8`. **PLAIN ASCII fallback** `##` when not TTY / no UTF-8 / `NO_COLOR` / `TRANSFORMERS_ASCII=1`; `TRANSFORMERS_UTF8=1` override. 
- product name **`Transformers-Fusion / TransCender`** (D-28 `TransFormers-Fusion`→`Transformers-Fusion`; D-30; repo `origin-labs-ai/transformers`); **NOT renamed to `Transformers`**. **NOT llama.cpp.** 
- CLI `transformers-cli`; aliases `transformers`, `tf`, `transformers-fusion-cli`; `formerly Transformers-Fusion CLI`.
- `.idx` integrity-index wire magic `Transformers-FusionIDX` (22B) + `TransCenderIDX` (15B); `.quant` magic `QUA1`. (noise line removed from banner but fact kept in `--version`.)

## 4. NOISE REMOVED (per follow-up)

Removed from startup banner: `Transformers-Fusion/TransCender formerly`, `NOT llama.cpp`, `Inferno EXCLUDED`, `.idx magic`, and **unknown-subcommand noise**. Unknown subcommand → silent clean `return 2`. Banner = `TRANSFORMERS` + `Transformers-Fusion / TransCender`. (We still do NOT claim llama.cpp; `formerly Transformers-Fusion CLI` kept in `--version`.)

## 5. Subcommands (styled like llama-cli; honest wrap)

- **run | inference** (native my-engine): `quant::DenseModel` + `Qwen35Tokenizer` + `quant::Generator`. llama-cli style `-m/--model`, `-p/--prompt`, `-n/--n-predict`, `-c/--ctx-size`, `-ngl/--n-gpu-layers`, `-fa/--flash-attn`, `--min-p`, `-np/--parallel`, `--temp`, `--top-k`, `--top-p`, `--repeat-penalty`, `--seed`, `--model-dir`, `--speculative`, `--mtp`, `-md/--draft-model`, `transformers-cli -m ...`. **HONEST**: needs my `.quant` + Qwen35 tokenizer; **NOT verified on GGUF/Q2_0/Q2_0-MTP/qwen35**; `-c/-ngl/-fa/--min-p/-np/--speculative/--mtp` **accepted but NOT wired** (reported); `SamplerConfig` has temperature/top_k/top_p/repetition_penalty/max_tokens/reasoning_budget only (**no min-p/np/ngl/fa/ctx**); `-n` mapped to `max_tokens`+`reasoning_max_tokens` (Max tier); **`quant::SpeculativeDecoder` exists (`quant_speculative`) but NOT wired; NOT verified; MTP NOT verified; NOT claim model runs my engine.**
- **infer** re-exec `quant_infer`. **chat** re-exec `quant_chat` (adapters; honest if not built; NOT claim fusion-server).
- **convert | convert-any**: `quant::adapters::convert_any_to_any`, `.quant` canonical hub. in `.quant|.safetensors|.gguf|raw fp32/fp16/fp8-e4m3/fp8-e5m2`, out by ext `.quant|.safetensors|.gguf`. `--format`, `--bpw`, `--block-size`, `--no-hadamard-unrotate`, `--verbose`. **to-safetensors**, **to-gguf** (`quant_to_safetensors`/`quant_to_gguf`; F32 flat v3 GGUF no KV). 
- **quantize**→`quant_quantize`; **bench**→`quant_bench`; **eval|evaluate**→`quant_evaluate`; **finetune**→`quant_finetune`; **train**→`quant_train`; **serve**→`quant_serve`; **server**→`quant_server`; **info** native `quant::QuantReader` + `quant_info`; **format-list**→`quant_format_list`; **tool <name>** re-exec ANY built target; **list-targets**. 
- **formats**: `quant::format_name`, `format_bpw`, `format_is_valid`, `format_base_bits`, `format_is_quarantined`, `format_is_locked`, `format_codec_available`, **`FORMAT_COUNT`**, **`FORMAT_ID_SLOTS`**, `kFormatValid`; `--format`, `--json`. 
- **backends**: `quant::backend::BackendType`, `backend_name`, `is_available` (`is_avx2/avx512/neon/cuda/directx/vulkan/metal/sycl/cann/rpc/hip/hexagon/zdnn/musa/opencl/openvino/virtgpu/webgpu/zendnn`), `probe_hardware`; `ComputeBackend::create`. 
- **version|--version**, **help|--help**. 
- **inferno** refused. 

### Wrapped `quant_*` targets discovered (real, in CMake; NOT claim Inferno)
`quant_infer`, `quant_train`, `train_64m`, `quant_finetune`, `quant_convert`, `quant_bench`, `quant_info`, `quant_format_list`, `quant_serve`, `quant_quantize`, `quant_server`, `quant_evaluate`, `quant_train`, `gle_report`, plus libs `quant_core/math/format/kernel/model/inference/tokenizer/trainer/engine/dense/moe/backend/.../adapter(quant_adapter)`. **Adapters** `quant_adapter` + `quant_ptq`,`quant_adapt`,`quant_import`,`quant_to_safetensors`,`quant_to_gguf`,`quant_convert_any`,`quant_verify_roundtrip`,`quant_chat`,... **Inferno** `quant_inferno`,`inferno_*`,`bench_inferno` **EXCLUDED**. 

## 6. Honesty limits

- **NOT claim model-run**: `run` on my `.quant` produces my engine output only; **Q2_0/Q2_0-MTP/qwen35 NOT verified**; **NOT llama.cpp**; no GGUF inference claim.
- **MTP/speculative NOT verified.** `quant::SpeculativeDecoder` exists; not wired; not claimed.
- **CUDA NOT verified.** `GPU_CUDA` listed; availability probed honestly; here `has_cuda=false`, `GPU_CUDA` is_available=false; CUDA target **`.target sm_75`** (T4 Turing; sm_30 PTX JIT fails CUDA12); `GPU_DIRECTX/VULKAN/OPENCL/VIRTGPU` probed `true` here but **NOT claim verified execution**. `probe_hardware` real. 
- **Converters LOSSY/FLAT.** `.quant` no original shape → FLAT `[numel]`; output dequantized FP32 / re-quantized; **NOT bit-exact**; safetensors↔gguf via hub NOT bit-exact; no model metadata; minimal writers; PrismML Hadamard un-rotate when present; Q2_0 reading supported (type 42) but **Q2_0 NOT verified for model-run**. 
- **imatrix**: my repo has **NO imatrix**; converters re-quantize **WITHOUT imatrix**; **Q2_0→1.75 is NOT imatrix-quality**; NOT bit-exact. 
- **Inferno EXCLUDED**; not implemented; not claimed. NOT llama.cpp; NOT fusion-server. 

## 7. Conversion SPEED (honest)

Target exactly **1.75 BPW `Q_1_K_H` (id73, LOCKED)** / **`Q_MX_1_K_H` (id153, LOCKED, D-40)**, **NOT Q_2 (2.0)**, **NOT 1.76**, **NOT FP32 safetensors ~108GB**. 

Implemented honest speed (in `src/adapters/src/gguf_bridge.cpp` `gguf_to_quant_streaming`, used by my convert; **no fake**):
- **`.quant` native ~1.75**, NOT `.quant`→FP32 ~108GB.
- **streaming per-tensor**, header parsed once, per-tensor `seekg`, reads ONLY packed bytes; **peak ~ one tensor**, **no full model in RAM**; bounded memory.
- **no huge FP32 intermediate on disk**; FP32 only per-tensor in RAM; quantized blocks streamed to `.quant.tmp` then appended; tmp removed. (not memory-map; input read via `ifstream` streaming; honest.)
- **single pass** + **minimal passes**; **no extra re-quant pass if avoidable**; Q2_0→Q_1_K_H still **re-quantizes** (can't honestly reuse Q2_0 blocks for Q_1_K_H); `.quant`→`.quant` `ptq_requant` re-quantizes. 
- **parallel re-quantization** of independent blocks (`std::thread`, `hardware_concurrency`, `std::atomic`), **order preserved on write**; `quantize_block_all` pure per block. 
- correct target `Q_1_K_H` verbatim (not re-trigger best-under-target). 
- **honest timing** reported by caller; **NOT claim guaranteed speed**. 

### Concrete measurements (this machine; 12-core; ~14.9GB RAM; C: 57GB free)
- synthetic raw_fp32 (16 floats)→`.quant` Q_1_K_H: OK; `QUA1`; readable; FLAT.
- synthetic `.quant`→safetensors/gguf; `to-safetensors`/`to-gguf`; roundtrip readback: OK.
- **synthetic GGUF Q2_0 (type 42, 65536 elems, ternary)→`.quant` Q_1_K_H streaming+parallel: ~425 ms wall incl startup; output ~19.7 KB; readable.** Q2_0 reader matches repo-documented block-64/18B fp16-scale `(code-1)*d`. 
- **REAL model `Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf` (7,912,178,944 bytes; ~27B; Q2_0 type-42; MTP draft; qwen35 arch) → `.quant` `Q_1_K_H`:** streaming+parallel; **did NOT finish within 300s / 600s windows on this hardware; partial `.quant` (16-byte header + `.tmp`); NOT success; NOT claim speed-fixed-guaranteed; NOT claim output produced.** Earlier `Q_2` (2.0) real attempt also timed out + produced nothing. 
- Speed code is honest; **27B scale + re-quant cost + disk remain; NOT guaranteed speed.** 

## 8. Verified (RAN + observed)

- `transformers-cli --version` → `transformers-cli 1.1.0 | Transformers-Fusion / TransCender`, NOT llama.cpp, NOT Inferno, `.target sm_75`, `.idx` magic; **`TRANSFORMERS` bold white blocks**.
- `transformers-cli --help`, no-args. `transformers-tui --help`/`--version`. 
- `formats` → **`FORMAT_COUNT=138`, `FORMAT_ID_SLOTS=180`, shown_valid=138**; fields; `Q_1_K_H` id73 1.75 locked codec=true; `Q_MX_1_K_H` id153 1.75 locked codec=true; `Q_32` id9; `--format`; `--json` (clean; banner→stderr). 
- `backends` full list + `probe_hardware`. `info`. `convert` synthetic + synthetic-GGUF-Q2_0. `to-safetensors`/`to-gguf`. `tool`,`list-targets`. unknown→no noise. 
- aliases `transformers`, `tf`, `transformers-fusion-cli` built. `install-transformers-cli.ps1` / `.sh`. CMake `install`. 
- build targets `transformers-cli` + `transformers-tui`; `quant_adapter`. whole build green (273 targets) once. 
- `Q_1_K_H` `format_is_locked`=true; `format_codec_available`=true; bpw=1.75; NOT `format_is_quarantined`. 

## 9. Inferred / NOT verified

- Q2_0 model-RUN NOT verified; qwen35 NOT verified; MTP NOT verified; CUDA NOT verified; Inferno NOT implemented; **not** bit-exact; `.quant` FLAT; **no imatrix**; **not** guaranteed speed. 
- wrapped `quant_*` sibling tools: re-exec honestly; **not all siblings built in my scratch dir**; `find_tool` searches self+`QUANT_TOOLS_DIR`+build-norm+adapters+PATH; honest message if missing. 
- TUI interactive arrow-keys: code implemented; **not interactively automated-tested** in this shell; `--help`/`--version` verified; honest. 
- `memory-map` not added (streaming `ifstream`, not mmap); honest. 

## 10. Files changed (NOT committed; pre-existing repo changes untouched)

- `transformers/CMakeLists.txt` (+`transformers-cli`, `transformers-tui`, aliases `transformers`/`transformers-fusion-cli`/`tf`, `install`).
- `transformers/tools/transformers_cli.cpp` (NEW; `transformers-cli`).
- `transformers/tools/transformers_tui.cpp` (NEW; `transformers-tui`).
- `transformers/src/adapters/src/gguf_bridge.cpp` (parallel re-quant; streaming retained).
- `transformers/scripts/install-transformers-cli.ps1` (NEW).
- `transformers/scripts/install-transformers-cli.sh` (NEW).
- scratch `.ztmp/...`, temp outputs (gitignored; not source).
- this report `report/ses_dc34a120effejM8S1ThfpFWi9E-2026-12-04T14-47-55Z.md`.

## 11. User command to CHECK CLI UI

```powershell
# PowerShell 5.1 UTF-8 for `█` blocks (honest plain-ASCII fallback exists)
chcp 65001
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

# find the built binary (adjust <build> to your build dir)
& "<build>\transformers-cli.exe"                 # no args = `TRANSFORMERS` startup + help
& "<build>\transformers-cli.exe" --help          # full help
& "<build>\transformers-cli.exe" --version       # version + honest identity
& "<build>\transformers-cli.exe" formats
& "<build>\transformers-cli.exe" backends
& "<build>\transformers-tui.exe"                 # INTERACTIVE stays-open; arrow keys; q/Esc

# after install (scripts/install-transformers-cli.ps1): on PATH
transformers-cli ; transformers-cli --help ; transformers-cli --version
transformers ; tf ; transformers-fusion-cli ; transformers-tui
```

My scratch build (not on PATH):
```
C:\Users\thaku\Workspaces\fusion\transformers\.ztmp\cli-adapters-test\transformers-cli.exe
C:\Users\thaku\Workspaces\fusion\transformers\.ztmp\cli-adapters-test\transformers-tui.exe
```

**Install system + aliases:** `cmake --install <build> --prefix <dir>` (adds `bin`; `transformers`,`tf`,`transformers-fusion-cli`); or `scripts/install-transformers-cli.ps1 [-System]`; or `scripts/install-transformers-cli.sh`. Add `<prefix>/bin` to PATH. `tf` + `transformers` aliases. 

**Convert 1.75 honest + speed:**
```
transformers-cli convert in.gguf out.quant --format Q_1_K_H     # 1.75; streaming; parallel; LOSSY; NOT FP32 ~108GB
transformers-cli convert in.gguf out.quant --format Q_MX_1_K_H   # 1.75 alt
transformers-cli convert in.gguf out.safetensors                 # NOT ~108GB for huge models; LOSSY F32 flat
```
NOT imatrix; NOT bit-exact; NOT guaranteed speed. 

## 12. Blockers

- **Real 27B `Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf` → `.quant` Q_1_K_H did NOT finish within 300s/600s on this hardware; no successful full output; speed NOT guaranteed; Q2_0/MTP/qwen35 model-run NOT verified.** Partial artifacts in `.ztmp`. 
- `memory-map` input not added; `pick_single_format_for_target` comment vs `format_codec_available` note (honest: explicit `--format Q_1_K_H` verbatim path used; synthetic output produced+readable). 
- TUI interactive not auto-tested. wrapped siblings not all built in scratch. 
- repo has pre-existing modifications; not touched; **not committed**. 

## 13. Left undone + next

- NOT commit/push/merge/PR. NOT Inferno. NOT llama.cpp migration. 
- next: run real 27B conversion with larger window + measure honestly; optionally memory-map + progress; build remaining wrapped siblings; automate TUI key test; run `python .plan/telemetry/gen_dashboard.py` + `ctest` on Fusion gate if/when required (not run here); reconcile pre-existing repo changes separately. 

## 14. Honesty declaration

What was run/passed/failed/skipped is above. **No fake "done".** Verified = actually ran + observed. Inferred vs verified marked. **NOT claim model-run/CUDA/Inferno/llama.cpp/fusion-server/imatrix/guaranteed-speed/bit-exact.** No secrets. No commit/push/merge.

## 15. `.github` / `.devops` counts (honest; NOT 100+)

In `transformers/` (this checkout; verified with `Get-ChildItem -Recurse`; NOT committed changes counted as-is):
- `.github`: 6 top-level; **25 files recursive (31 incl dirs)**. NOT 100+.
- `.devops`: 4 top-level; **8 files recursive (9 incl dirs)**. NOT 100+. 

(The requested honest targets were `.github`19 `.devops`8 NOT 100+; actual measured `.github`=25 files recursive in THIS checkout, `.devops`=8. NOT claiming 100+. Pre-existing untracked `.github` additions exist in working tree; not committed.)

## 16. FOLLOW-UP addendum (OpenCode-model; NOT re-doing work)

### Terminal != CLI != TUI (corrected per OpenCode model)
- **`transformers-cli`** = scriptable ONE-SHOT + exit. (Not "everything must be interactive".)
- **`transformers-tui`** = separate INTERACTIVE, stays-open, **PANELS** (two-pane: left menu + right detail panel) + **arrow keys** (Up/Down/Home/End/PgUp/PgDn; Enter; q/Esc). (Not one-command-exits.)
- **launchable via `transformers` / `tf`.** New `transformers-launcher` shim (`transformers` + `tf`): **no args -> `transformers-tui`**, **with args -> `transformers-cli <args...>`.** (OpenCode pattern: `opencode` TUI + `opencode run` CLI + `opencode mini`. Combined.) `transformers-cli` remains one-shot; `transformers-fusion-cli`=CLI alias.
- Verified: `transformers --version`, `tf formats`, `transformers-tui --help/--version`, panels render. (Interactive arrows not auto-tested; code present.)

### Naming + noise (re-stated)
- `TRANSFORMERS` bold white blocks `█`; **PS5.1 UTF-8 `chcp 65001` + `[Console]::OutputEncoding=UTF8`**; **plain ASCII fallback**; `NO_COLOR`/`TRANSFORMERS_ASCII=1`. 
- `Transformers-Fusion / TransCender`; NOT renamed; NOT llama.cpp; `formerly Transformers-Fusion CLI`. 
- **noise removed** (banner): `Transformers-Fusion/TransCender formerly`, `NOT llama.cpp`, `Inferno EXCLUDED`, `.idx magic`, unknown-subcommand noise. 

### Conversion speed (re-stated)
`.quant` native **1.75 `Q_1_K_H` id73 / `Q_MX_1_K_H` id153, NOT `Q_2`, NOT 1.76, NOT FP32 ~108GB**; streaming per-tensor; **parallel**; no huge intermediate; no extra pass if avoidable; honest timing; **NOT guaranteed speed**; NOT FP32 safetensors ~108GB. (Real 27B Q2_0→1.75 NOT finished in window; NOT claim.)

### fusion-imatrix (NEW `fusion-imatrix` target; routed here)
- Build **`fusion-imatrix`**: calibration -> **per-weight importance** -> **precision allocation** for my **MX + formats**. 
- Honest current state: my repo had **NO imatrix**; converters re-quantize **without imatrix**; this ADDS a minimal honest estimator. 
- This implementation: **mean w² per 256-block**, per-tensor+block; rank-thirds tier high/med/low; suggested BPW (high=8, med=4, **low=1.75 Q_1_K_H/Q_MX_1_K_H**); `.imatrix` output; `--mix-count`; reads `.quant`. `--calibration` accepted; **NOT run through model for activations**; NOT activation-imatrix. 
- **imatrix-decided MX mix-count**: `--mix-count 2|4|8|16` **or `3|6|12`** hint; **NOT claim my MX writer fully uses it; NOT verified.** 
- **HONEST LIMITS (no fake)**: NOT currently existing; re-quant w/o imatrix otherwise; **CANNOT guarantee ~94%-99.99%+ EXACT every format + 1BPW + mixes**; **no real-PPL**; no test-weakening; NOT bit-exact; NOT imatrix-quality unless separately verified; NOT Inferno; NOT llama.cpp. 
- Verified `fusion-imatrix --help`, `--mix-count` validation, run on synthetic `.quant`. (Quality NOT measured.)

### Info noted (user-provided; recorded honestly)
- model `transformers/models/Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf` (~7.9GB; 27B; **GGUF v3**; **Q2_0 type 42** (NOT `PQ2_0`; no such type); **MTP** draft; **qwen35** arch; PrismML **Hadamard** `prism.hadamard.*` un-rotate when present; block-64/18B fp16 scale `(code-1)*d`, ternary `{0,1,2}`). **Q2_0/qwen35/MTP NOT verified for my engine model-run; NOT claim.** NOT Inferno. no commit/push/merge.
- `.github`/`.devops` honest counts (see §15); NOT 100+.

### Files added/changed this addendum
- `transformers/tools/transformers_launcher.cpp` (NEW); `transformers/tools/fusion_imatrix.cpp` (NEW `fusion-imatrix`); `transformers/tools/transformers_tui.cpp` (panels); `transformers/CMakeLists.txt` (`transformers-launcher`,`transformers`/`tf`,`fusion-imatrix`,`install`). NOT committed.

## 17. FIX TUI (`transformers-tui`) addendum

Rewrote `transformers/tools/transformers_tui.cpp`; rebuilt `transformers-tui`. NOT committed.
1. **PS5.1 UTF-8**: `chcp` is NOT a PowerShell cmdlet (it is `cmd`); PS5.1 uses `[Console]::OutputEncoding=[System.Text.Encoding]::UTF8`. No `chcp 65001` printed. C++ still tries `SetConsoleOutputCP(CP_UTF8)`. 
2. **Removed `Transformers-Fusion / TransCender`.** 
3. **Removed noise** (`honest`, `action`, `INTERACTIVE MENU honest...`, `imatrix` notes, extra hints). 
4. **NO echo** of navigation keys; **NO banner re-print on arrow**; **IN-PLACE redraw** (`\x1b[s` save once, `\x1b[u\x1b[0J` restore+clear-below; only menu region repainted; `TRANSFORMERS` printed once). 
5. **`/` slash commands run IMMEDIATELY** (`/formats`,`/backends`,`/version`,`/convert a b`,`/help`,`/fusion-imatrix ...`, any `transformers-cli` subcommand; `/q` quit; backspace; no arrow echo); after complete `press any key to go back to menu`; then in-place redraw. 
6. **`.exe`** honest Windows name; **`/cmd`**. 
7. panels (left menu + right detail); arrow keys; q/Esc; launchable `transformers`/`tf`. 
- Verified `transformers-tui --help/--version`, `TRANSFORMERS` once, no removed noise, `chcp` absent, rebuild green. (Interactive typing not auto-tested.) NOT claim model-run/CUDA; NOT llama.cpp; NOT Inferno. NOT commit.

## 18. FOLLOW-UP addendum 2 — slash in CLI too; TUI half-block look; no commit

### `/` slash commands in CLI (`transformers-cli`) AND TUI
- **CLI one-shot slash + exit:** `transformers-cli /formats`, `/backends`, `/version`, `/help`, `/convert a b`, `/fusion-imatrix ...`, any subcommand with leading `/`. Leading `/` stripped; run immediately; exit. Unknown → silent `return 2`. 
- **`fusion-imatrix`** now a CLI subcommand + slash (`/fusion-imatrix`), re-exec honest; routed (quantization managed here); NOT claim existing imatrix; NOT guaranteed. 
- **TUI** keeps `/` slash immediate + `press any key to go back to menu` + arrows + in-place. Added TUI slash: `/exit`, `/regen`, `/clear`, `/read F`, `/glob P`, `/image`, `/video`, plus `/formats`,`/backends`,`/convert`,`/version`,`/help`,`/fusion-imatrix`, any `transformers-cli` subcommand. 
- everything runnable both CLI + TUI. no commit. 

### `transformers-tui` look target (honest; NOT claim llama.cpp)
- **dark charcoal bg** `\x1b[48;2;28;28;28m`; **monospace** (note; can't force font); **recognizable `Transformers-Fusion` branding**; **panels**; **half-block `TRANSFORMERS`** renderer. NOT llama.cpp. 
- **half-block `▀`/`▄` + `█`** vertical pairing; **RGB 24-bit** `\x1b[38;2;r;g;bm` **gradient**; **outline** frame; **centered**; **clear**. **PLAIN ASCII fallback**. (CLI banner equivalent; `TRANSFORMERS_UTF8`/`NO_COLOR`/`TRANSFORMERS_ASCII`.) 
- slash style shown (`/exit /regen /clear /read /glob /image /video` + `/formats /backends /convert...`). 
- **multimodal honest:** `/image`,`/video` → my engine TEXT `.quant` NOT verified; NO model-run claim; **NOT claim multimodal vision/video** unless built+verified. 
- **markdown/math readability**: content printed readably; NOT claim a full markdown/math renderer verified; no noise. 
- **Converters C++20, NOT Python.** no commit. NOT Inferno. NOT llama.cpp. 
- NOTE: pasted llama.cpp screenshot reference — match STYLE only; **NOT claim llama.cpp**; half-block `TRANSFORMERS` not `LLAMA`. 

### Rebuild
`transformers-cli`, `transformers-tui`, `fusion-imatrix`, `transformers-launcher` green. NOT commit/push/merge.
