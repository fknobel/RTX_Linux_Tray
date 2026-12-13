#!/usr/bin/env python3
import os, subprocess, threading, time, json, urllib.request
import gi
gi.require_version('Gtk', '3.0')
gi.require_version('AyatanaAppIndicator3', '0.1')
from gi.repository import Gtk, GLib, AyatanaAppIndicator3

APP_ID = 'rtx3090-control-tray'
HELPER_PATH = '/usr/local/bin/gpu-tray-helper'
AI_SWITCH_PATH = '/mnt/programme/Local_Ai/Basic_Config/ai-switch'
ROUTER_STATUS_URL = 'http://127.0.0'
POLL_INTERVAL_SEC = 2
VRAM_THRESHOLD_GB = 6.0

def get_ai_router_status():
    try:
        with urllib.request.urlopen(ROUTER_STATUS_URL, timeout=0.3) as r:
            return json.loads(r.read().decode("utf-8", errors="ignore"))
    except Exception:
        return None

class GPUTray:
    def __init__(self):
        self.indicator = AyatanaAppIndicator3.Indicator.new(APP_ID, "video-display", AyatanaAppIndicator3.IndicatorCategory.HARDWARE)
        self.indicator.set_status(AyatanaAppIndicator3.IndicatorStatus.ACTIVE)
        self.menu = Gtk.Menu()
        # v1.5.2: "AI & Resolve Work" (350 W / 2100 MHz) is the default profile at system start
        self.active_cmd = "pl350"
        self.profile_items = {}
        self.evict_ai_on_game = True
        self.default_idle_delay = self.get_gnome_idle_delay() or 300
        self.dpms_protected = False

        self.status_line1 = Gtk.MenuItem(label="Loading GPU metrics...")
        self.status_line1.set_sensitive(False)
        self.menu.append(self.status_line1)

        self.status_line2 = Gtk.MenuItem(label="Loading memory & fan...")
        self.status_line2.set_sensitive(False)
        self.menu.append(self.status_line2)

        self.status_line3 = Gtk.MenuItem(label="Display Standby: Checking...")
        self.status_line3.set_sensitive(False)
        self.menu.append(self.status_line3)
        self.menu.append(Gtk.SeparatorMenuItem())

        # v1.5.2: profiles renamed — 350 W becomes "AI & Resolve Work" (startup default),
        # 330 W becomes "ECO AI". Internal ids (work/pl350/game/silent) and effects unchanged.
        self.profiles = [
            ("🚀 Gaming / Max (400W, Full Boost)", "game"),
            ("🧠 AI & Resolve Work (350W / 2100 MHz)", "pl350"),
            ("🌱 ECO AI (330W / 1800 MHz)", "work"),
            ("🤫 Silent / Night (280W)", "silent"),
        ]
        for label, cmd in self.profiles:
            item = Gtk.MenuItem(label=label)
            item.connect("activate", self.on_profile, cmd)
            self.menu.append(item)
            self.profile_items[cmd] = (item, label)

        self.refresh_profile_labels()
        self.menu.append(Gtk.SeparatorMenuItem())

        ai_sub = Gtk.Menu()
        for plabel, prof_id in (("💻 AI Coding Mode (330W + Qwen4 Strata)", "qwen4-strata"),
                                ("🔬 AI Deep Research (330W + Gemma 31B)", "gemma4-31b")):
            ai_it = Gtk.MenuItem(label=plabel)
            ai_it.connect("activate", self.on_ai_preset, prof_id)
            ai_sub.append(ai_it)
        ai_menu_item = Gtk.MenuItem(label="🤖 AI Workflow Presets")
        ai_menu_item.set_submenu(ai_sub)
        self.menu.append(ai_menu_item)
        self.menu.append(Gtk.SeparatorMenuItem())

        self.evict_item = Gtk.CheckMenuItem(label="Auto-Unload AI VRAM on Gaming Mode")
        self.evict_item.set_active(self.evict_ai_on_game)
        self.evict_item.connect("toggled", lambda w: setattr(self, "evict_ai_on_game", w.get_active()))
        self.menu.append(self.evict_item)

        quit_item = Gtk.MenuItem(label="Quit")
        quit_item.connect("activate", self.on_quit)
        self.menu.append(quit_item)
        self.menu.show_all()
        self.indicator.set_menu(self.menu)

        self.running = True
        # v1.5.2: apply the default profile (AI & Resolve Work, 350 W / 2100 MHz) at startup
        threading.Thread(target=self._apply_startup_profile, daemon=True).start()
        threading.Thread(target=self.poll_loop, daemon=True).start()

    def get_gnome_idle_delay(self):
        try:
            out = subprocess.check_output(["gsettings", "get", "org.gnome.desktop.session", "idle-delay"], text=True).strip()
            val = int(out.split()[-1])
            return val if val > 0 else 300
        except Exception:
            return 300

    def set_display_protection(self, enable_protection):
        if enable_protection == self.dpms_protected:
            return
        try:
            if enable_protection:
                current = self.get_gnome_idle_delay()
                if current > 0:
                    self.default_idle_delay = current
                subprocess.run(["gsettings", "set", "org.gnome.desktop.session", "idle-delay", "0"], check=False)
                self.dpms_protected = True
            else:
                subprocess.run(["gsettings", "set", "org.gnome.desktop.session", "idle-delay", str(self.default_idle_delay)], check=False)
                self.dpms_protected = False
        except Exception:
            pass

    def refresh_profile_labels(self):
        for cmd, (item, base_label) in self.profile_items.items():
            prefix = "✅ " if cmd == self.active_cmd else "    "
            item.set_label(f"{prefix}{base_label}")

    def on_ai_preset(self, _, prof_id):
        """Switch GPU to 330W AI profile and launch target AI model with background embeddings."""
        self.active_cmd = "work"
        self.refresh_profile_labels()
        def worker():
            subprocess.run(["sudo", HELPER_PATH, "work"], check=False)
            if os.path.exists(AI_SWITCH_PATH):
                subprocess.run(["sudo", AI_SWITCH_PATH, prof_id], check=False)
                subprocess.run(["sudo", AI_SWITCH_PATH, "embed-on"], stderr=subprocess.DEVNULL)
        threading.Thread(target=worker, daemon=True).start()

    def on_profile(self, _, cmd):
        self.active_cmd = cmd
        self.refresh_profile_labels()
        def worker():
            if cmd == "game" and self.evict_ai_on_game and os.path.exists(AI_SWITCH_PATH):
                st = get_ai_router_status()
                if st and st.get("active_requests", 0) > 0:
                    subprocess.Popen(["notify-send", "-a", "RTX-Tray", "Safe VRAM Evict", "Waiting for active AI request to finish..."],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
                    deadline = time.time() + 15
                    while time.time() < deadline:
                        cur = get_ai_router_status()
                        if not cur or cur.get("active_requests", 0) == 0: break
                        time.sleep(0.5)
                subprocess.run([AI_SWITCH_PATH, "off"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            subprocess.run(["sudo", HELPER_PATH, cmd], check=False)
        threading.Thread(target=worker, daemon=True).start()

    def _apply_startup_profile(self):
        """v1.5.2: enforce the startup default profile (AI & Resolve Work, 350 W)."""
        try:
            subprocess.run(["sudo", HELPER_PATH, self.active_cmd], check=False)
        except Exception:
            pass

    def on_quit(self, _):
        self.set_display_protection(False)
        self.running = False
        Gtk.main_quit()

    def poll_loop(self):
        while self.running:
            try:
                smi = subprocess.check_output(
                    ["nvidia-smi", "--query-gpu=power.draw,power.limit,temperature.gpu,clocks.gr,memory.used,memory.total,fan.speed", "--format=csv,noheader,nounits"],
                    text=True, timeout=2
                ).strip().split(", ")
                p_draw, p_limit, temp_gpu, clock_gr, mem_used, mem_total, fan = smi
                detected_cmd = {400: "game", 350: "pl350", 330: "work", 280: "silent"}.get(int(round(float(p_limit))))
                if detected_cmd and detected_cmd != self.active_cmd:
                    self.active_cmd = detected_cmd
                    GLib.idle_add(self.refresh_profile_labels)
                vram_temp = subprocess.check_output(["sudo", HELPER_PATH, "vram"], text=True, timeout=3).strip() or "N/A"
                mem_used_gb, mem_total_gb = float(mem_used) / 1024.0, float(mem_total) / 1024.0

                need_protection = (mem_used_gb >= VRAM_THRESHOLD_GB) or (self.active_cmd == "work")
                self.set_display_protection(need_protection)
                display_status = "🖥 Monitors: AI Display Guard Active (No DPMS-Off)" if self.dpms_protected else f"🖥 Monitors: Normal Standby ({self.default_idle_delay}s)"

                ai_st = get_ai_router_status()
                ai_tag = ""
                if ai_st and ai_st.get("active_model"):
                    act_r = ai_st.get("active_requests", 0)
                    ai_tag = f" | AI: {ai_st['active_model']}" + (f" [{act_r} active]" if act_r > 0 else "")

                GLib.idle_add(
                    self.apply_ui,
                    f" ⚡{float(p_draw):.0f}W | G:{temp_gpu}°C | V:{vram_temp} | {mem_used_gb:.1f}GB",
                    f"Limit: {float(p_limit):.0f}W | Clock: {clock_gr} MHz | Fan: {fan}%",
                    f"VRAM: {mem_used_gb:.1f}/{mem_total_gb:.0f}GB ({vram_temp}){ai_tag}",
                    display_status
                )
            except Exception:
                GLib.idle_add(self.apply_ui, " GPU Err", "Error reading telemetry", "Please check gpu-tray-helper", "🖥 Monitors: Unknown")
            time.sleep(POLL_INTERVAL_SEC)

    def apply_ui(self, top_label, line1, line2, line3):
        self.indicator.set_label(top_label, "")
        self.status_line1.set_label(line1)
        self.status_line2.set_label(line2)
        self.status_line3.set_label(line3)
        return False

if __name__ == "__main__":
    GPUTray()
    Gtk.main()
