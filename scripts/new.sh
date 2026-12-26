#!/bin/bash
# Start a build folder. Usage: new.sh <build-dir> clip1.mp4 [clip2.mp4 ...]
# Clips are only linked (r1.mp4, r2.mp4, ...), so the raw files are never touched.
set -e
[ $# -ge 2 ] || { echo "usage: new.sh <build-dir> clip1 [clip2 ...]"; exit 1; }
K="$(cd "$(dirname "$0")/.." && pwd)"; D="$1"; shift
[ -e "$D/video.py" ] && { echo "$D already holds a build"; exit 1; }
mkdir -p "$D/seg"; i=0
for f in "$@"; do [ -f "$f" ] || { echo "not found: $f"; exit 1; }; i=$((i+1)); ln -sf "$(cd "$(dirname "$f")" && pwd)/$(basename "$f")" "$D/r$i.mp4"; echo "r$i.mp4 = $(basename "$f")"; done
cp "$K"/scripts/*.py "$K"/scripts/*.sh "$D/"; rm -f "$D/new.sh" "$D/setup.sh"; cp -R "$K/scripts/eyes" "$D/eyes"
cp -R "$K/assets/fonts" "$D/fonts"; cp "$K/assets/gsap.min.js" "$K/assets/style.css" "$K/assets/comic.css" "$D/"
mv "$D/video_start.py" "$D/video.py"; mv "$D/board_start.py" "$D/board.py"
for n in "$D"/r*.mp4; do echo "$(basename "$n") $(ffprobe -v error -select_streams v -show_entries stream=width,height,sample_aspect_ratio,r_frame_rate:format=duration -of csv=p=0 "$n" | tr '\n' ' ')"; done
echo "Next: python3 spans.py"
