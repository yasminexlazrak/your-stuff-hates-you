#!/bin/bash
# Installs the free voice model and drawing library. Safe to run again.
set -e
pip install --break-system-packages -q kokoro-onnx cairocffi soundfile pillow
mkdir -p /tmp/ysh-models && cd /tmp/ysh-models
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s k.onnx ] || curl -sSfL -o k.onnx $B/kokoro-v1.0.int8.onnx
[ -s v.bin ] || curl -sSfL -o v.bin $B/voices-v1.0.bin
which ffmpeg && fc-list | grep -q Poppins && echo ready
