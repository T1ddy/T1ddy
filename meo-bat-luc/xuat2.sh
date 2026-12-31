#!/bin/bash
# Xuất bản bựa: hình (4 phần song song) + tiếng -> to-mi-cuoi-bua.mp4
set -e
cd "$(dirname "$0")"; mkdir -p tmp; python3 -c "import rig, nen; rig.load(); nen.load()"
pids=(); python3 am2.py & pids+=($!)
for i in 0 1 2 3; do python3 phim2.py part $i 4 & pids+=($!); done
for p in "${pids[@]}"; do wait "$p"; done
for i in 0 1 2 3; do echo "file 'q$i.mp4'"; done > tmp/l2.txt
ffmpeg -v error -y -f concat -safe 0 -i tmp/l2.txt -i tmp/am2.wav -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart to-mi-cuoi-bua.mp4
