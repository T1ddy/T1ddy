#!/bin/bash
# Xuất clip: hình (4 phần song song) + tiếng -> muc-tieu-nam-moi.mp4
set -e
cd "$(dirname "$0")"; mkdir -p tmp ../meo-bat-luc/tmp; python3 -c "import clip; clip.load()"
pids=(); python3 am_clip.py & pids+=($!)
for i in 0 1 2 3; do python3 clip.py part $i 4 & pids+=($!); done
for p in "${pids[@]}"; do wait "$p"; done
for i in 0 1 2 3; do echo "file 'c$i.mp4'"; done > tmp/l.txt
ffmpeg -v error -y -f concat -safe 0 -i tmp/l.txt -i tmp/am.wav -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart muc-tieu-nam-moi.mp4
