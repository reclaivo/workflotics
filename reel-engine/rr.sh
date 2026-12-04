#!/bin/sh
# usage: rr.sh <dir name> <port> <spec json> <out mp4>
cd /tmp/w
python3 mkreel2.py $1 $2 $3 >/dev/null 2>&1 || { echo FAIL mk $1; exit 1; }
(cd $1 && python3 mix.py >/dev/null 2>&1; rm -rf fr; mkdir fr)
(cd $1 && python3 -m http.server $2 --bind 127.0.0.1 >/dev/null 2>&1 & echo $! > srv.pid)
sleep 1
(cd $1 && python3 render.py 0 2 & cd $1 && python3 render.py 1 2 & wait)
kill $(cat $1/srv.pid) 2>/dev/null
ffmpeg -y -loglevel error -framerate 25 -i $1/fr/f%05d.jpg -i $1/mix.wav -vf "scale=1080:608,pad=1080:1920:0:656:black" -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart $4
rm -rf $1/fr
echo done $4
