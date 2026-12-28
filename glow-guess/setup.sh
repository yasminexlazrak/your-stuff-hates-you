#!/bin/bash
# Everything here is free. Safe to run again.
set -e
cd "$(dirname "$0")"
python3 -c "import cv2,soundfile,playwright" 2>/dev/null || pip install --break-system-packages -q opencv-python-headless soundfile playwright numpy
[ -d node_modules/@iconify-json/fluent-emoji ] || npm i --silent
bash ../read-at-307/setup.sh   # the free voice engine
which ffmpeg google-chrome && echo ready
