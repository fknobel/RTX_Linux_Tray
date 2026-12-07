#!/bin/bash
set -e
sudo apt update && sudo apt install -y python3-gi gir1.2-gtk-3.0 gir1.2-ayatanaappindicator3-0.1
sudo cp bin/gpu-tray-helper /usr/local/bin/gpu-tray-helper
sudo chmod 755 /usr/local/bin/gpu-tray-helper
echo "$USER ALL=(ALL) NOPASSWD: /usr/local/bin/gpu-tray-helper" | sudo tee /etc/sudoers.d/gpu-tray-helper > /dev/null
sudo chmod 440 /etc/sudoers.d/gpu-tray-helper
mkdir -p ~/.local/bin ~/.config/autostart
cp bin/gpu-tray.py ~/.local/bin/gpu-tray.py && chmod +x ~/.local/bin/gpu-tray.py
printf "[Desktop Entry]\nType=Application\nName=RTX 3090 Control\nExec=$HOME/.local/bin/gpu-tray.py\nX-GNOME-Autostart-enabled=true\n" > ~/.config/autostart/gpu-tray.desktop
pkill -9 -f gpu-tray.py 2>/dev/null || true
nohup ~/.local/bin/gpu-tray.py >/dev/null 2>&1 &
