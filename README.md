# RTX_Linux_Tray

A lightweight GTK3 / Ayatana AppIndicator system-tray applet, visual configuration manager, and VS Code auto-configurator for Linux workstations with NVIDIA RTX GPUs. It provides one-click LLM profile switching, dynamic SVG taskbar badges, a built-in GTK3 Settings & Setup GUI, automatic **Cline & Continue** synchronization, toggleable auto-rotating JSONL session logging, and real-time GPU & **Min / Avg / Max** token speed (`Tok/s`) telemetry directly in your desktop panel.

---

## ⚠ Required Dependency: AI-Switcher Core

**`RTX_Linux_Tray` is a desktop frontend controller and is NOT standalone.**  
To function, it requires the **[AI-Switcher with LIVE-MONITOR](https://github.com)** backend ecosystem (`ai-switch` CLI, `ai-router.service` on port `8085`, and `qwen4.service` / `qwen4-strata.service`).  
Run `./scripts/install.sh` for automated dependency setup, passwordless `sudoers` configuration, and desktop autostart registration.

---

## Features

* **Automatic & 1-Click VS Code Extension Sync (`ai_ide_sync.py`):**
  * Automatically updates **Cline** (`state.vscdb` endpoint, active model ID, context window safety buffer, and `~/Documents/Cline/Rules/context-handoff.md`) and **Continue** (`~/.continue/config.yaml` with all configured profiles) whenever you switch models (toggleable in the GUI) or via 1-click in the Setup tab.
* **Built-in GTK3 Settings & Setup Dialog (`⚙ Einstellungen & Setup...`):**
  * **Models & Profiles Tab:** Add new `.gguf` models via native file picker with automatic badge & ID generation, edit flags/contexts, or remove profiles with instant live menu reload.
  * **Paths, Ports & Hardware Tab:** Configure model directories, `llama-server` binary path, ports (`8085`/`8080`/`8081`), CPU thread count, optional NUMA node binding, automatic VS Code sync on model switch, and max log file size (`MB`).
  * **System-Check & Setup Tab:** Live status indicators for `nvidia-smi`, `ai-switch`, `sudoers`, `ai-router.service`, 1-click desktop autostart installation, and 1-click VS Code sync.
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
