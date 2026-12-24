#!/bin/bash
# Word timings. Usage: transcribe.sh in.(mp4|mov|wav) outdir   -> outdir/transcript.json
set -e
mkdir -p "$2"; ffmpeg -nostdin -v error -y -i "$1" -vn -ac 1 -ar 16000 -af aresample=async=1:first_pts=0 "$2/a.wav"
hyperframes transcribe "$2/a.wav" -e parakeet -d "$2" >"$2/log.txt" 2>&1 || hyperframes transcribe "$2/a.wav" -d "$2" >"$2/log.txt" 2>&1 || { tail -5 "$2/log.txt"; exit 1; }
python3 - "$2" <<'P'
import json,sys
d=json.load(open(sys.argv[1]+'/transcript.json'));W=d if isinstance(d,list) else d['words']
print(len(W),'words');line=[]
for i,w in enumerate(W):
    if not line: t=w['start']
    line.append(w.get('text',w.get('word')).strip())
    if len(line)>=12 or i==len(W)-1 or W[i+1]['start']-w['end']>.6: print(f'{t:7.2f}  '+' '.join(line));line=[]
P
