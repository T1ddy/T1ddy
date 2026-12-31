#!/bin/bash
# Xuất phim: hình (4 phần song song) + tiếng -> bat-luc-lookbook.mp4
set -e
cd "$(dirname "$0")"; mkdir -p tmp ../meo-bat-luc/tmp; python3 -c "import look; look.k.load()"
pids=(); python3 am_look.py & pids+=($!)
for i in 0 1 2 3; do python3 look.py part $i 4 & pids+=($!); done
for p in "${pids[@]}"; do wait "$p"; done
for i in 0 1 2 3; do echo "file 'k$i.mp4'"; done > tmp/l.txt
ffmpeg -v error -y -f concat -safe 0 -i tmp/l.txt -i tmp/am.wav -c:v libx264 -preset fast -crf 23 -maxrate 14M -bufsize 28M -pix_fmt yuv420p -af loudnorm=I=-15:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.75:level=false -ar 48000 -c:a aac -b:a 256k -shortest -movflags +faststart bat-luc-lookbook.mp4
