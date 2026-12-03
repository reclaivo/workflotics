#!/bin/sh
# Rebuild the whole UGC render workspace from this repo in a fresh container (about 50 min, mostly cutout masks).
set -e
R=/home/claude/ugc; W=$R/work; E=/home/claude/workflotics/ugc-engine
mkdir -p $W/img $R/vo
cp $E/*.py $E/*.sh $E/*.html $E/*.js $E/*.json $W/ ; cp $E/img/*.webp $W/img/; mkdir -p $W/broll; cp $E/vid/*.mp4 $W/broll/; for c in $W/broll/*.mp4; do b=$(basename $c .mp4); mkdir -p $W/vframes/$b; ffmpeg -v error -y -i $c -vf "fps=25,scale=720:-2" -q:v 4 $W/vframes/$b/f%04d.jpg; done
for f in $E/vo/*.mp3; do ffmpeg -v error -y -i $f -ar 44100 -ac 1 $R/vo/$(basename $f .mp3).wav; done
pip install rembg soundfile scipy onnxruntime opencv-python-headless --break-system-packages -q || true
cd $W && npm install three@0.160.0 @fontsource/space-grotesk --silent
sed -i "s#/home/claude/ugc/work#$W#" run6.sh
python3 mkframes.py       # frames, audio, masks, cutouts (slow)
python3 build5.py
(pgrep -f "http.server 8765" >/dev/null || (setsid nohup python3 -m http.server 8765 --bind 127.0.0.1 >/dev/null 2>&1 &))
echo bootstrap done
