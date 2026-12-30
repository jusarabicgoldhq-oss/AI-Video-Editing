#!/bin/bash
# sheet.sh <video> <seconds between frames> <columns> <out.jpg>
ffmpeg -v error -y -i "$1" -vf "fps=1/$2,scale=${5:-150}:-2,tile=$3:padding=3" -frames:v 1 "$4"
