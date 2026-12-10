#!/bin/bash
set -e

TRAY_DIR="/mnt/projekt1/Programmierung/RTX_Linux_Tray"
MSG="${1:-chore: sync latest ai-tray and monitor updates}"
VERSION="$2"

echo "--> [1/4] Aktuelle Tray- & Monitor-Skripte synchronisieren..."
cp /mnt/programme/Local_Ai/Basic_Config/ai-tray.py "$TRAY_DIR/scripts/ai-tray.py"
cp /mnt/programme/Local_Ai/Basic_Config/ai-monitor.py "$TRAY_DIR/scripts/ai-monitor.py"
cp ~/.local/bin/gpu-tray.py "$TRAY_DIR/bin/gpu-tray.py"

cd "$TRAY_DIR"
if [ -n "$(git status --porcelain)" ]; then
    echo "--> [2/4] Änderungen committen: '$MSG'"
    git add .
    git commit -m "$MSG"
    echo "--> [3/4] Auf GitHub (main) pushen..."
    git push origin main
else
    echo "--> [2-3/4] Keine neuen Dateiänderungen zum Committen."
fi

if [ -n "$VERSION" ]; then
    echo "--> [4/4] Release-Tag '$VERSION' erstellen & auf GitHub veröffentlichen..."
    git tag -a "$VERSION" -m "$VERSION: $MSG"
    git push origin "$VERSION"
    gh release create "$VERSION" --title "$VERSION" --notes "$MSG"
fi

echo "[OK] RTX_Linux_Tray Repository ist aktuell!"
