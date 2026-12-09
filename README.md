# RTX_Linux_Tray

A lightweight GTK3 / Ayatana AppIndicator system-tray applet for Linux workstations with NVIDIA RTX GPUs. It provides one-click LLM profile switching, dynamic SVG taskbar badges, toggleable JSONL session logging, and real-time GPU & token generation speed (`Tok/s`) telemetry directly in your desktop panel.

---

## ⚠️ Required Dependency: AI-Switcher Core

**`RTX_Linux_Tray` is a desktop frontend controller and is NOT standalone.**  
To function, it strictly requires the **[AI-Switcher with LIVE-MONITOR](https://github.com)** backend ecosystem:

1. **CLI Profile Switcher (`ai-switch`):** Must be installed at `/usr/local/bin/ai-switch` with passwordless `sudo` permissions (`NOPASSWD` in `/etc/sudoers.d/ai-switch`) so the GUI can switch models without blocking on a password prompt.
2. **Smart Reverse Proxy (`ai-router.py`):** Required on port `8085` for unified API routing and dynamic JSONL session logging.
3. **Systemd Services:** Relies on `qwen4.service` (`llama.cpp` backend on port `8080`) and `qwen4-strata.service` (`Strata Engine` backend on port `8081`) to detect active models and trigger switches.
4. **NVIDIA Driver & NVML (`nvidia-smi`):** Required for polling VRAM allocation, GPU utilization, and core temperature.

---

## Features

* **Dynamic Taskbar Status Badges:** Automatically renders crisp SVG badges (`OFF`, `...`, `35XL`, `35XS`, `G26`, `G31`, `R1`, `DEV`, `120B`) indicating the currently active LLM.
* **Live Telemetry Tooltip & Menu (2s Polling):**
  * Active model name and inference engine (`Strata` or `llama.cpp`)
  * Real-time generation speed (`⚡ Tok/s`), prompt prefill (`PP`), and MoE expert cache hit rates
  * Used / total VRAM (`GB`) and GPU temperature (`°C`)
* **Toggleable Session Logging (`Logging aktivieren`):** Built-in menu checkbox that opens a native GTK folder chooser dialog on activation, persists your selected target directory in `~/.config/ai-switcher/tray_config.json`, and dynamically enables/disables daily `.jsonl` request/response logging in `ai-router.py`.
* **Non-Blocking Asynchronous Switching:** Runs `sudo /usr/local/bin/ai-switch <profile>` in a background worker thread so your desktop UI never freezes during model loading.
* **Integrated Terminal Monitor Launcher:** One-click menu entry to launch `ai-monitor.py` inside your default Linux terminal (`konsole`, `gnome-terminal`, `xfce4-terminal`, or `x-terminal-emulator`).

---

## Installation & Setup

### 1. Install GTK3 & AppIndicator Dependencies (Ubuntu / Debian / Kubuntu)
```bash
sudo apt update && sudo apt install -y python3 python3-gi gir1.2-gtk-3.0 gir1.2-ayatanaappindicator3-0.1
```

### 2. Enable Passwordless `sudo` for `ai-switch`
```bash
echo "\$USER ALL=(ALL) NOPASSWD: /usr/local/bin/ai-switch" | sudo tee /etc/sudoers.d/ai-switch
sudo chmod 0440 /etc/sudoers.d/ai-switch
```

### 3. Launch & Desktop Autostart
Start manually in the background:
```bash
chmod +x scripts/*.py
nohup python3 scripts/ai-tray.py >/dev/null 2>&1 &
```

To launch automatically upon login, create `~/.config/autostart/rtx-linux-tray.desktop`:
```ini
[Desktop Entry]
Type=Application
Name=RTX Linux Tray
Comment=System tray controller and live Tok/s monitor for AI-Switcher
Exec=python3 /mnt/programme/Local_Ai/Basic_Config/ai-tray.py
Icon=utilities-system-monitor
Terminal=false
Categories=Development;Utility;
X-GNOME-Autostart-enabled=true
```
