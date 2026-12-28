#!/bin/bash
# Everything here is free. Safe to run again.
set -e
cd "$(dirname "$0")"
python3 -c "import cv2,soundfile,playwright" 2>/dev/null || pip install --break-system-packages -q opencv-python-headless soundfile playwright numpy
[ -d node_modules/@iconify-json/fluent-emoji ] || npm i --silent
python3 -c "import sherpa_onnx" 2>/dev/null || pip install --break-system-packages -q sherpa-onnx
mkdir -p /tmp/glow-models; B=https://github.com/k2-fsa/sherpa-onnx/releases/download   # the host's voice, and the listener that checks it
[ -d /tmp/glow-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11 ] || curl -sSfL $B/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2 | tar xj -C /tmp/glow-models
[ -d /tmp/glow-models/sherpa-onnx-whisper-base.en ] || curl -sSfL $B/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | tar xj -C /tmp/glow-models
which ffmpeg google-chrome && echo ready
