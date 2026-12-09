#!/bin/bash
set -e

TRAY_DIR="/mnt/projekt1/Programmierung/RTX_Linux_Tray"
MSG="${1:-chore: sync latest ai-tray and monitor updates}"

echo "--> [1/3] Aktuelle Tray- & Monitor-Skripte synchronisieren..."
cp /mnt/programme/Local_Ai/Basic_Config/ai-tray.py "$TRAY_DIR/scripts/ai-tray.py"
cp /mnt/programme/Local_Ai/Basic_Config/ai-monitor.py "$TRAY_DIR/scripts/ai-monitor.py"

cd "$TRAY_DIR"
if [ -z "$(git status --porcelain)" ]; then
    echo "[OK] Keine neuen Änderungen zum Hochladen vorhanden."
    exit 0
fi

echo "--> [2/3] Änderungen committen: '$MSG'"
git add .
git commit -m "$MSG"

echo "--> [3/3] Auf GitHub pushen..."
git push origin main
echo "[OK] RTX_Linux_Tray auf GitHub aktualisiert!"
