#!/bin/bash
# Xuất clip: hình + tiếng -> le-pov.mp4
cd "$(dirname "$0")" && python3 sound_le.py && python3 le.py && ffmpeg -v error -y -i tmp/cam.mp4 -i tmp/am.wav -c:v copy -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart le-pov.mp4
