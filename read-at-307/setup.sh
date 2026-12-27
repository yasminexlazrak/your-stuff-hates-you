#!/bin/bash
# Free voice engine, listener and tools. Safe to run again.
set -e
cd "$(dirname "$0")"; H=$PWD
python3 -c "import sherpa_onnx,cv2,soundfile,playwright" 2>/dev/null || pip install --break-system-packages -q sherpa-onnx opencv-python-headless soundfile playwright numpy
mkdir -p /tmp/r307-models music && cd /tmp/r307-models; B=https://github.com/k2-fsa/sherpa-onnx/releases/download
[ -d sherpa-onnx-pocket-tts-int8-2026-01-26 ] || curl -sSfL $B/tts-models/sherpa-onnx-pocket-tts-int8-2026-01-26.tar.bz2 | tar xj
[ -d sherpa-onnx-whisper-base.en ] || curl -sSfL $B/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | tar xj
cd "$H"; [ -s music/tense.wav ] || python3 music.py; echo ready
