#!/bin/bash
# Render both graphic layers, make the sounds, join everything. Usage: render.sh [out.mp4]   -> cut.mp4
set -e
O=${1:-cut.mp4}; N=$(python3 -c "import json;print(json.load(open('keep.json'))['N'])")
rm -f ovb.mov ovf.mov; python3 sfx.py & P=$!
for n in ovb ovf; do (cd $n && hyperframes render . -f 60 --format mov -q looks --quiet -o ../$n.mov >../r_$n.log 2>&1) & done; wait $P; wait
for n in ovb ovf; do [ -s $n.mov ] || { echo "$n did not render:"; tail -15 r_$n.log; exit 1; }; done
END=$(python3 -c "print(round($N/60-.28,3))")
ffmpeg -nostdin -v error -y -i seg/base.mov -i ovb.mov -i ovf.mov -i sfx.wav -filter_complex "
[0:v]setpts=N/60/TB[a];[1:v]setpts=N/60/TB[ob];[2:v]setpts=N/60/TB[of];
[a][ob]overlay=format=yuv444[x];[x][of]overlay=format=yuv444,format=yuv420p,setsar=1[v];
[3:a]aformat=channel_layouts=stereo[s];[0:a]aformat=channel_layouts=stereo[w];[w][s]amix=inputs=2:normalize=0,afade=t=out:st=$END:d=0.28,alimiter=limit=0.8:level=0[o]" \
 -map "[v]" -map "[o]" -r 60 -frames:v $N -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$O"
echo "$O done"
