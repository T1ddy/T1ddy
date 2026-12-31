#!/bin/bash
# Xuất phim: hình (4 phần song song) + tiếng -> to-mi-cuoi.mp4
set -e
cd "$(dirname "$0")"; python3 -c "import rig; rig.load()"
pids=(); python3 am.py & pids+=($!)
for i in 0 1 2 3; do python3 phim.py part $i 4 & pids+=($!); done
for p in "${pids[@]}"; do wait "$p"; done
for i in 0 1 2 3; do echo "file 'p$i.mp4'"; done > tmp/l.txt
ffmpeg -v error -y -f concat -safe 0 -i tmp/l.txt -i tmp/am.wav -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart to-mi-cuoi.mp4
