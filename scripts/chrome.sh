#!/bin/bash
# Screenshot a local page. Usage: chrome.sh page.html out.png WIDTH HEIGHT
C=$(find "$HOME/.cache/hyperframes/chrome" -type f \( -name chrome-headless-shell -o -name chrome-headless-shell.exe \) 2>/dev/null | sort | tail -1)
[ -n "$C" ] || { echo "No headless Chrome yet: run 'hyperframes doctor'"; exit 1; }
P="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
"$C" --allow-file-access-from-files --hide-scrollbars --window-size=$3,$4 --virtual-time-budget=8000 --screenshot="$2" "file://$P" 2>/dev/null
[ -s "$2" ]
