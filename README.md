# RTX_Linux_Tray

A lightweight GTK3 / Ayatana AppIndicator system-tray applet, modern dark-card Control Center, and VS Code auto-configurator developed and tested on **Ubuntu 26.04 LTS** for Linux workstations with NVIDIA RTX GPUs. It provides one-click LLM profile switching, dynamic SVG taskbar badges, a built-in GTK3 Settings & Setup UI, automatic **Cline & Continue** synchronization, toggleable auto-rotating JSONL session logging, and real-time GPU & **Min / Avg / Max** token speed (`Tok/s`) telemetry directly in your desktop panel.

---

## ⚠ Required Dependency: AI-Switcher Core

**`RTX_Linux_Tray` is a desktop frontend controller and is NOT standalone.**  
To function, it requires the **[AI-Switcher with LIVE-MONITOR](https://github.com)** backend ecosystem (`ai-switch` CLI, `ai-router.service` on port `8085`, and `qwen4.service` / `qwen4-strata.service`).  
Run `./scripts/install.sh` for automated dependency setup, passwordless `sudoers` configuration, and desktop autostart registration.

---

## Visual Preview

| Gaming VRAM Auto-Unload Enabled (Checked) | Gaming VRAM Auto-Unload Disabled (Unchecked) |
| :---: | :---: |
| ![RTX Tray Auto-Unload Checked](docs/images/rtx_tray-neuV2_activ.png) | ![RTX Tray Auto-Unload Unchecked](docs/images/rtx_tray-neuV2_deactiv.png) |

> **Tip — Using 400W Full Boost for AI Workloads:**  
> You can run your active AI model at **400W / Full Boost** (`Gaming / Max` profile), **provided you uncheck `Auto-Unload AI VRAM on Gaming Mode` beforehand**. If the checkbox is still enabled when switching to Gaming mode, the AI backend is unloaded (`ai-switch off`) to free all 24 GB VRAM. Unchecking the box afterwards will **not** automatically reload the AI model — you will need to re-enable your desired AI profile manually via `ai-switch` or the AI-Switcher tray.

## Features

* **Modern GTK3 Control Center (`⚙ Einstellungen & Setup...`):**
  * **Models & Profiles View:** Add new `.gguf` models via native file picker with automatic badge & ID generation, edit flags/contexts inline, or remove profiles with instant live menu reload.
  * **Paths & Hardware View:** Organized dark-card layout to configure model directories, `llama-server` binary path, ports (`8085`/`8080`/`8081`), CPU thread count, optional NUMA node binding, automatic VS Code sync on model switch, and max log file size (`MB`).
  * **Setup & IDE-Sync View:** Live status indicators (`AKTIV` / `FEHLT`) for `nvidia-smi`, `ai-switch`, `sudoers`, `ai-router.service`, 1-click desktop autostart installation, and 1-click VS Code sync.
* **Automatic & 1-Click VS Code Extension Sync (`ai_ide_sync.py`):**
  * Automatically updates **Cline** (`state.vscdb` endpoint, active model ID, context window safety buffer, and `~/Documents/Cline/Rules/context-handoff.md`) and **Continue** (`~/.continue/config.yaml` with all configured profiles) whenever you switch models (toggleable in the GUI) or via 1-click in the Setup view.
* **Dynamic Taskbar Status Badges:** Automatically renders crisp SVG badges (`OFF`, `...`, `35XL`, `35XS`, `G26`, `G31`, `R1`, `DEV`, `120B`, plus any custom profile badge).
* **Live & Session Telemetry Menu (2s Polling):** Real-time `⚡ Tok/s`, **Min / Ø / Max** `TG` & `PP`, cumulative `In`/`Out` token totals, VRAM (`GB`), and GPU temperature (`°C`).
* **Toggleable Auto-Rotating Session Logging:** Opens a GTK folder chooser on activation and instructs `ai-router.py` to write **4 MB rotating `.jsonl` chunks** tagged with timestamp, engine, and model plus an **`ai_logs_index.json`** summary index.
* **Integrated Terminal Monitor Launcher:** One-click launch of `ai-monitor.py` in your terminal.

---

## Quickstart & 1-Click Setup

```bash
chmod +x scripts/install.sh scripts/*.py
./scripts/install.sh
```

## License

Released under the [MIT License](LICENSE).

## What's New in v0.9
- **Full English UI Localization:** Unified all status lines, display-guard indicators, and error messages into clean English.
- **Gaming VRAM Eviction Hook:** Automatically triggers `ai-switch off` (toggleable in the tray menu) when switching to **Gaming / Max (400W)** so the full 24 GB VRAM is immediately available.
