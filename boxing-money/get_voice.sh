#!/bin/bash
# Tải bộ giọng Kokoro (Apache 2.0) vào ~/.cache/boxing-money, chỉ tải khi chưa có
set -e
d=~/.cache/boxing-money; u=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0; mkdir -p $d
[ -s $d/kokoro.onnx ] || { curl -fsSL -o $d/k.part $u/kokoro-v1.0.onnx && mv $d/k.part $d/kokoro.onnx; }
[ -s $d/voices.bin ] || { curl -fsSL -o $d/v.part $u/voices-v1.0.bin && mv $d/v.part $d/voices.bin; }
