#!/bin/bash
# Soft white-of-the-eye fix (approved 21 Dec 2026). Usage: eyefix.sh in.mp4 out.mp4 [workdir]
# Band = where the eyes can be in the usual 1080x1920 framing: x 60-1020, y 600-1000 (taller would reach the mouth, which looks like an iris) (BX/BY/BW/BH to change).
set -e
IN="$1"; OUT="$2"; T="${3:-$(mktemp -d)}"; H="$(cd "$(dirname "$0")"; pwd)"; mkdir -p "$T"
BX=${BX:-60} BY=${BY:-600}; export BW=${BW:-960} BH=${BH:-400}; QW=$((BW/4)); QH=$((BH/4))
ffmpeg -nostdin -v error -y -i "$IN" -vf "crop=$BW:$BH:$BX:$BY,scale=$QW:$QH:flags=area,format=gray" -f rawvideo "$T/band.gray"
python3 "$H/track.py" "$T/band.gray" "$T/fwd.json" & REV=1 python3 "$H/track.py" "$T/band.gray" "$T/bwd.json"; wait
python3 "$H/merge.py" "$T/fwd.json" "$T/bwd.json" "$T/track.json"
python3 "$H/mask.py" "$T/track.json" "$T/ellipse.gray"
R=$(ffprobe -v error -select_streams v -show_entries stream=r_frame_rate -of csv=p=0 "$IN")
ffmpeg -nostdin -v error -y -i "$IN" -f rawvideo -pix_fmt gray -s ${QW}x${QH} -r $R -i "$T/ellipse.gray" -filter_complex "
[0:v]split[o][b];[b]crop=$BW:$BH:$BX:$BY,split[bc][bk];
[bc]hue=s=0.55,eq=brightness=0.02,format=yuva420p[cor];
[bk]format=gray,geq=lum='clip((lum(X,Y)-122)*8,0,255)'[key];
[1:v]scale=$BW:$BH:flags=bicubic,gblur=sigma=3,format=gray[el];
[key][el]blend=all_mode=multiply,gblur=sigma=1.2,format=gray[al];
[cor][al]alphamerge[ca];[o][ca]overlay=$BX:$BY:format=yuv420,setsar=1[v]" -map "[v]" -map 0:a? -c:v libx264 -preset medium -crf 14 -pix_fmt yuv420p -c:a copy "$OUT"
echo "track: $T/track.json"
