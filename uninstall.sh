#!/bin/bash
pkill -9 -f gpu-tray.py 2>/dev/null || true
rm -f ~/.local/bin/gpu-tray.py ~/.config/autostart/gpu-tray.desktop
sudo rm -f /usr/local/bin/gpu-tray-helper /etc/sudoers.d/99-gpu-tray-helper
