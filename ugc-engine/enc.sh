#!/bin/sh
cd /home/claude/ugc/work
for n in "$@"; do ffmpeg -v error -y -framerate 25 -i fr5_$n/f%05d.jpg -i mix5_$n.wav -vf "vignette=PI/7,noise=alls=5:allf=t,unsharp=5:5:0.4:5:5:0.0,format=yuv420p" -r 25 -c:v libx264 -preset veryfast -crf 23 -c:a aac -b:a 192k -shortest -movflags +faststart S-$n.mp4; N=$(echo $n | sed "s/[^0-9]//g" | sed "s/^0*//"); mv S-$n.mp4 S-$n.orig.mp4; python3 broll.py S-$n.orig.mp4 S-$n.mp4 $N; echo enc $n; done
