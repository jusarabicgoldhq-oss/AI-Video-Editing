#!/bin/bash
# run.sh <slug> [final] - cut list, audio, base picture (4 parallel parts) and page for one video
cd "$(dirname "$0")"; n=$1; PY=${PY:-python3}
$PY edl.py $n && $PY audio.py $n && $PY build.py $n $2 || exit 1
for p in 0 1 2 3; do $PY bake.py $n $p 4 $2 & done; wait
for p in 0 1 2 3; do echo "file 'p$p.mp4'"; done > work/$n/parts.txt
ffmpeg -v error -y -f concat -safe 0 -i work/$n/parts.txt -c copy $n/assets/base.mp4
want=$($PY -c "import json;print(json.load(open('work/$n/edl.json'))['frames'])"); got=$(ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $n/assets/base.mp4); echo "$n frames want $want got $got"
