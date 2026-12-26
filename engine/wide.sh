#!/bin/bash
# wide.sh in.mp4 out.mp4 : puts a vertical video in the middle of a 1920x1080 frame with its own blurred picture on the sides
ffmpeg -y -v error -i "$1" -filter_complex "[0:v]split[a][b];[a]scale=480:-2,crop=480:270,gblur=sigma=14,scale=1920:1080,eq=brightness=-0.12[bg];[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p" -c:v libx264 -crf 21 -preset veryfast -c:a copy -movflags +faststart "$2"
