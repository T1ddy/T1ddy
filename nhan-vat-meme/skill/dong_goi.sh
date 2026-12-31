#!/bin/bash
# Đóng gói skill thành plugin: bash dong_goi.sh <thư mục ra>
set -e; cd "$(dirname "$0")/.."; P="$1/clip-anh-mat"; K="$P/skills/clip-anh-mat"; mkdir -p "$P/.claude-plugin" "$K/code"
echo '{"name":"clip-anh-mat","version":"1.1.0","description":"Clip dọc ngắn kiểu meme vẽ tay, nhân vật trắng đen diễn bằng ánh mắt trên nền màu, vẽ bằng Python."}' > "$P/.claude-plugin/plugin.json"
cp skill/SKILL.md "$K/"; cp ve.py thu_net.py mat_to.py cho_net_heo.py canh_net.py meo_cam.py meo_sua.py cho_bam.py cho-bam-goc.png tra_da.py lop.py cho_may.py meo_gao.py tran_chau.py "$K/code/"
ffmpeg -v error -y -i lop.mp4 -vf "select='eq(n,20)+eq(n,60)+eq(n,92)+eq(n,135)+eq(n,212)',scale=270:-2,tile=5x1" -frames:v 1 "$K/mau.jpg"
