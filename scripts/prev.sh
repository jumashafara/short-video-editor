#!/bin/bash
# Quick stills before rendering. Usage: bash prev.sh out.png 0.5,3,7.2
out=$1; ts=$2
for n in ovb ovf; do rm -rf $n/.hyperframes; (cd $n; hyperframes snapshot . --at $ts >../snap_$n.log 2>&1) & done; wait
rm -rf pv; mkdir pv; i=0
for t in ${ts//,/ }; do k=$(printf %02d $i)
b=$(ls ovb/.hyperframes/artifacts/snapshots/*/frame-$k-at-*.png | tail -1); f=$(ls ovf/.hyperframes/artifacts/snapshots/*/frame-$k-at-*.png | tail -1)
ffmpeg -nostdin -v error -y -ss $t -i seg/base.mov -i "$b" -i "$f" -filter_complex "[0][1]overlay[x];[x][2]overlay,scale=400:-1,setsar=1" -frames:v 1 pv/$k.png
i=$((i+1)); done
ffmpeg -nostdin -v error -y -framerate 1 -i pv/%02d.png -vf "tile=8x$(( (i+7)/8 )):padding=6" -frames:v 1 $out
