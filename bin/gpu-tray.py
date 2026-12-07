#!/usr/bin/env python3
import subprocess
import threading
import time
import gi
gi.require_version('Gtk', '3.0')
gi.require_version('AyatanaAppIndicator3', '0.1')
from gi.repository import Gtk, GLib, AyatanaAppIndicator3

APP_ID = 'rtx3090-control-tray'

class GPUTray:
    def __init__(self):
        self.indicator = AyatanaAppIndicator3.Indicator.new(
            APP_ID,
            "video-display",
            AyatanaAppIndicator3.IndicatorCategory.HARDWARE
        )
        self.indicator.set_status(AyatanaAppIndicator3.IndicatorStatus.ACTIVE)
        self.menu = Gtk.Menu()
        self.active_cmd = "game"
        self.profile_items = {}

        self.status_line1 = Gtk.MenuItem(label="Lade GPU-Daten...")
        self.status_line1.set_sensitive(False)
        self.menu.append(self.status_line1)

        self.status_line2 = Gtk.MenuItem(label="Lade Speicher & Lüfter...")
        self.status_line2.set_sensitive(False)
        self.menu.append(self.status_line2)

        self.menu.append(Gtk.SeparatorMenuItem())

        self.profiles = [
            ("🚀 Gaming / Max (400W, voller Boost)", "game"),
            ("🧠 KI & Resolve Work (330W, Max 1800 MHz)", "work"),
            ("🌱 Eco / Standard (350W)", "pl350"),
            ("🤫 Silent / Nacht (280W)", "silent"),
        ]

        for label, cmd in self.profiles:
            item = Gtk.MenuItem(label=label)
            item.connect("activate", self.on_profile, cmd)
            self.menu.append(item)
            self.profile_items[cmd] = (item, label)

        self.refresh_profile_labels()

        self.menu.append(Gtk.SeparatorMenuItem())
        quit_item = Gtk.MenuItem(label="Beenden")
        quit_item.connect("activate", Gtk.main_quit)
        self.menu.append(quit_item)

        self.menu.show_all()
        self.indicator.set_menu(self.menu)

        self.running = True
        self.worker = threading.Thread(target=self.poll_loop, daemon=True)
        self.worker.start()

    def refresh_profile_labels(self):
        for cmd, (item, base_label) in self.profile_items.items():
            prefix = "✅ " if cmd == self.active_cmd else "    "
            item.set_label(f"{prefix}{base_label}")

    def on_profile(self, _, cmd):
        self.active_cmd = cmd
        self.refresh_profile_labels()
        threading.Thread(
            target=lambda: subprocess.run(["sudo", "/usr/local/bin/gpu-tray-helper", cmd]),
            daemon=True
        ).start()

    def poll_loop(self):
        while self.running:
            try:
                smi = subprocess.check_output(
                    [
                        "nvidia-smi",
                        "--query-gpu=power.draw,power.limit,temperature.gpu,clocks.gr,memory.used,memory.total,fan.speed",
                        "--format=csv,noheader,nounits"
                    ],
                    text=True,
                    timeout=2
                ).strip().split(", ")

                p_draw, p_limit, temp_gpu, clock_gr, mem_used, mem_total, fan = smi
                vram_temp = subprocess.check_output(
                    ["sudo", "/usr/local/bin/gpu-tray-helper", "vram"],
                    text=True,
                    timeout=3
                ).strip() or "N/A"

                mem_used_gb = float(mem_used) / 1024.0
                mem_total_gb = float(mem_total) / 1024.0

                GLib.idle_add(
                    self.apply_ui,
                    f" ⚡{float(p_draw):.0f}W | G:{temp_gpu}°C | V:{vram_temp} | {mem_used_gb:.1f}GB",
                    f"Limit: {float(p_limit):.0f}W | Takt: {clock_gr} MHz | Lüfter: {fan}%",
                    f"VRAM: {mem_used_gb:.1f} / {mem_total_gb:.0f} GB ({vram_temp})"
                )
            except Exception:
                GLib.idle_add(self.apply_ui, " GPU Err", "Fehler beim Auslesen", "Bitte Helper prüfen")
            time.sleep(1)

    def apply_ui(self, top_label, line1, line2):
        self.indicator.set_label(top_label, "")
        self.status_line1.set_label(line1)
        self.status_line2.set_label(line2)
        return False

if __name__ == "__main__":
    GPUTray()
    Gtk.main()
