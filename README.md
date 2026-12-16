# RTX_Linux_Tray (`v1.5.11`)

## What's New in v1.5.11 (Shared-Script Sync: AI-Switcher v1.20.11 — Router P1 Bundle)

- `ai-router.py` synced byte-identical with AI-Switcher v1.20.11 (md5 `33ee74ef`): central sent-response guard (no second response after headers went out), whisper structured errors (503/504/502 + exit-code check) and multipart `file`-part extraction, chunked `Transfer-Encoding` rejected with 400.
- No tray-specific changes; all other shared scripts unchanged.


## What's New in v1.5.10 (Shared-Script Sync: AI-Switcher v1.20.10 — Router Audit Round 4)

- `ai-router.py` synced byte-identical with AI-Switcher v1.20.10 (md5 `bfd152a4`): prefill telemetry merged from the Strata log tail (usage-first + row paths), handler socket timeout (300 s), `ai-switch embed-on` timeout (60 s) under `SWITCH_LOCK`, active-profile `desc` guard, `max_tokens` budget cap, `MAX_BODY` (256 MiB) request guard, ComfyUI profiles reject chat with 400, loopback-only `Host` check, word-boundary `plan` keyword.
- No tray-specific changes; all other shared scripts unchanged.


## What's New in v1.5.9 (Shared-Script Sync: AI-Switcher v1.20.9 — Router Round 3)

- `ai-router.py` synced byte-identical with AI-Switcher v1.20.9 (md5 `f7f51b4f`): stream-safety guard (`response_started` — no second status line after stream begin), `IdeogramBusyError` → 503 + `Retry-After: 30` in all image hooks + temp-file cleanup, prefix-scoped 24 h output retention, payload-aware route resolution, `_comfy_out_dir` path fix (`<comfyui_dir>/ComfyUI/output`).
- No tray-specific changes; all other shared scripts unchanged.


## What's New in v1.5.8 (Shared-Script Sync: AI-Switcher v1.20.8)
- **Shared script synced byte-identically with AI-Switcher v1.20.8:** `ai-router.py` (second-opinion round 2: route by resolved profile, input guards → 400, recovery cooldown → 503 + Retry-After, idle-timer fix, config-derived image pipeline).
- No tray-specific changes.

## What's New in v1.5.7 (Shared-Script Sync: AI-Switcher v1.20.7 Review Cycle)
- **Shared scripts synced byte-identically with AI-Switcher v1.20.7:** `ai-router.py` (review cycle: sticky-switch race fix, generator-lock serialization, recovery hardening, `load_config` mtime cache + TCP pre-check, token-budget routing, inflight cap + hop-header stripping, ID-correlated telemetry via usage block & `/v1/telemetry`, defensive profile field access), `ai_config.py` (mtime/size cache, heretic service key), `ai-tray.py` (heretic-aware status + hardening), `ai-switch` (heretic-v3 service handling: stop lists, per-profile target service).
- `ai-monitor.py`, `ai-ide_sync.py`, `ai_logs_view.py`, `ai_settings_gui.py`, `install.sh` were already byte-identical — unchanged.
- No tray-specific changes.

## What's New in v1.5.6 (Shared-Script Sync: Router Thinking-Flag + swift Default)
- Shared scripts synced with AI-Switcher v1.20.6 (byte-identical): `preserve_thinking=False`
  for `qwen4-strata`/`auto-code` in ai-router.py; swift permanent default + `CONFIG_VERSION`
  1.11 in ai_config.py.
- No tray-specific changes.

## What's New in v1.5.5 (AI Tray GPU Stats — Real Fix)

- **scripts/ai-tray.py synced (root-cause fix):** `temperature.gpu` arrives with decimals (`48.28`) on this driver — all fields are parsed via `float()` instead of bare `int()`; the per-poll `ValueError` behind the fake zeros / `--` is gone. Byte-identical to the canonical repo; carries the v1.5.4 hardening (timeout, cache, error log).

## What's New in v1.5.4 (AI Tray GPU Stats Fix)

- **scripts/ai-tray.py synced (GPU-stats hardening):** 3 s `nvidia-smi` timeout (was 1 s) + absolute-path fallback; honest `GPU: -- | VRAM: -- | --°C` on query failure instead of fake zeros (`VRAM: 0.0/24.0 GB` while VRAM was nearly full). Byte-identical to the canonical repo.

## What's New in v1.5.3 (Monitor Sync with AI-Switcher v1.20.3)

- **scripts/ai-monitor.py synced (v1.22):** Ideogram line cleanup — `Ideogram: ComfyUI ON/OFF` without the "4.6" suffix; the session tag now reads `last run: Ns long` (was `last session: Ns ago (Ns long)`). Byte-identical to the canonical repo.

A lightweight GTK3 / Ayatana AppIndicator system-tray applet for **Ubuntu 26.04 LTS** to monitor and control **NVIDIA RTX GPUs** (power limits, GPU/GDDR6X memory temperatures, fan speed, automatic DPMS display protection during heavy VRAM workloads, bidirectional AI-Switcher Safe VRAM Eviction, and 1-click AI Workflow Presets).


## What's New in v1.5.2 (Profile Rename + Startup Default)

- **Profiles renamed:** the `350W` profile is now **AI & Resolve Work (350W / 2100 MHz)** and the `330W` profile is now **ECO AI (330W / 1800 MHz)**. Internal ids (`pl350`, `work`) and helper effects are unchanged, so AI workflow presets and the display guard keep working exactly as before.
- **Startup default:** AI & Resolve Work (350W) is applied automatically when the tray starts (login), replacing the previous `work` (330W) default.
- Everything else (Gaming/Max 400W, Silent/Night 280W, presets, DPMS guard) unchanged.

## What's New in v1.5.1 (Monitor Sync)

- `scripts/ai-monitor.py` synced to AI-Switcher v1.21 — the tray repo copy was stale (v1.8, no Ideogram/ComfyUI status line). All five shared scripts (`ai-router.py`, `ai-switch`, `ai-tray.py`, `ideogram-gen`, `ai-monitor.py`) are again byte-identical across both repos.

## What's New in v1.5 (Shared-Script Sync with AI-Switcher v1.20)

- Synced shared scripts with AI-Switcher v1.20: `ai-tray.py` (Ideogram 4.6 / ComfyUI status), `ai-switch` (profile `ideogram46`, comfyui engine orchestration), `ai-router.py` (`POST /v1/images/generations` endpoint), plus the new `ideogram-gen` wrapper (Qwen4 JSON captioning, lock file, 300 s idle auto-stop).
- All shared scripts are now byte-identical to the canonical repo; repo-local extras (`sync_github.sh`) stay repo-specific by design.

## What's New in v1.4 (Live Power-Limit Profile Sync)

* **Live Power-Limit Profile Sync:** Automatically synchronizes GPU power limits (Watts) in real time when switching active AI profiles or workloads.
* **Tighter AI-Switcher Integration:** Instant tray icon status and power-state updates without restarting the background helper.
* **Stability & Tray Polish:** Refined menu responsiveness and cleaner systemd/helper state handling.

## Visual Preview

| Gaming VRAM Auto-Unload Enabled (Checked) | Gaming VRAM Auto-Unload Disabled (Unchecked) |
| :---: | :---: |
| ![RTX Tray Auto-Unload Checked](docs/images/rtx_tray-neuV2_activ.png) | ![RTX Tray Auto-Unload Unchecked](docs/images/rtx_tray-neuV2_deactiv.png) |

> **Tip — Using 400W Full Boost for AI Workloads:**
> You can run your active AI model at **400W / Full Boost** (`Gaming / Max` profile), **provided you uncheck `Auto-Unload AI VRAM on Gaming Mode` beforehand**. If the checkbox is still enabled when switching to Gaming mode, the AI backend is unloaded (`ai-switch off`) after waiting for active requests to finish so all 24 GB VRAM are freed. Unchecking the box afterwards will **not** automatically reload the AI model — you will need to re-enable your desired AI profile manually via `ai-switch` or the AI-Switcher tray.

## AI Workflow Presets (`v1.1`)

* **AI Coding Mode (330W + Qwen4 Strata):** Switches the GPU power limit to `330W` (`work`), activates `qwen4-strata`, and starts the zero-VRAM background CPU embedding worker (`ai-switch embed-on`).
* **AI Deep Research (330W + Gemma 31B):** Switches the GPU power limit to `330W` (`work`), activates `gemma4-31b`, and starts the background CPU embedding worker.

![AI Workflow Presets](docs/images/ai_workflow_presets.png)

## Architecture & Design Rationale (Why & How)

* **Hardware Power & Clock Profiles (`bin/gpu-tray-helper`):** Capping an RTX 3090 at `330W` and `1800 MHz` reduces power consumption and fan noise by ~20% during sustained LLM inference with <2% speed impact.
* **Live GPU : GDDR6X VRAM Telemetry (2s Polling):** GDDR6X hotspots can throttle long before the GPU core overheats. The tray displays both temperatures live in the taskbar.
* **Smart AI Display Guard (Automatic DPMS Protection):** Ubuntu DPMS screen blanking can interrupt long agentic coding runs. The tray disables `gnome idle-delay` while VRAM >= 6.0 GB or the AI profile (`work` / ECO AI, 330 W — also used by the 1-Click presets) is active, and restores it when idle.
* **Bidirectional AI-Switcher Integration & Safe VRAM Eviction:** Queries `http://127.0.0` to display the active AI model live in the menu and waits up to 15s for in-flight requests to finish before triggering `ai-switch off` on Gaming mode.

## Key Features

* **Instant GPU Power & Clock Profiles (`bin/gpu-tray-helper`):**
  * **Gaming / Max (`400W`, Full Boost):** Maximum power limit and unlocked boost clocks for gaming or peak compute bursts.
  * **AI & Resolve Work (`350W` / `2100 MHz`):** Default profile at system start — near-full-boost clocks for sustained LLM inference and DaVinci Resolve rendering.
  * **ECO AI (`330W` / `1800 MHz`):** Efficiency sweet spot (~20 % less power and fan noise during sustained inference); also the profile used by the 1-Click AI presets.
  * **Silent / Night (`280W`):** Quiet, low-heat operation for overnight tasks or idle periods.
* **1-Click AI Workflow Presets (`v1.1`):** Directly launch `AI Coding Mode` or `AI Deep Research` from the GPU tray.
* **Live Panel Telemetry (2s Polling):** Displays real-time power draw (`W`), GPU core temperature (`°C`), GDDR6X VRAM hotspot temperature, VRAM usage (`GB`), clock speed (`MHz`), and fan speed (`%`).
* **Smart AI Display Guard (DPMS Protection):** Automatically disables GNOME screen blanking (`idle-delay 0`) during heavy AI/VRAM workloads and restores your original standby timer when idle.

## Quickstart & Installation

```bash
chmod +x install.sh uninstall.sh bin/*
./install.sh
setsid python3 ~/.local/bin/gpu-tray.py >/dev/null 2>&1 < /dev/null &
```

## What's New in v1.3 (Shared-Script Sync with AI-Switcher v1.10)
- **Config Version Regression Guard:** synced `ai_config.py` — `CONFIG_VERSION` single source of truth, no more legacy `"1.5"` downgrade.
- **Embedding Unit `StartLimit` Placement:** synced `ai-switch` — generated units put `StartLimitIntervalSec` / `StartLimitBurst` in `[Unit]`.
- **Slot-Cache Empty-Slot Guard:** synced `ai-switch` — header-only slot snapshots are dropped instead of cached.
- **`ai_ide_sync` Recursion Fix:** `_user_home()` no longer recurses infinitely when `SUDO_USER` is unset.
- **Tray Switching-State Hardening:** the synced `ai-tray.py` now spawns `ai-switch` via `sys.executable` and clears the switching flag in a `finally` block — a spawn failure can no longer wedge the tray icon in the orange "Switching" state.

## License

Released under the [MIT License](LICENSE).
