#!/bin/sh
# Rebuild the render workspace in /tmp/w from this folder. Run once per session: sh reel-engine/setup.sh
set -e
R=$(cd "$(dirname "$0")" && pwd)
mkdir -p /tmp/w/hero2 /tmp/w/specs /home/claude/ugc/vo /home/claude/ugc/work/vframes
cp $R/template/* /tmp/w/hero2/
cp $R/mkreel2.py $R/gen_bank.py $R/rr.sh $R/broll.js /tmp/w/; chmod +x /tmp/w/rr.sh
cp -r $R/specs/. /tmp/w/specs/
cp $R/bank.json /home/claude/ugc/work/bank.json
cp $R/vo/*.wav /home/claude/ugc/vo/
mkdir -p /tmp/w/site/site3; rm -rf /tmp/w/site/site3/assets; cp -r $R/assets /tmp/w/site/site3/assets
ln -sfn /tmp/w/site/site3/assets /tmp/w/hero2/assets
ln -sfn /home/claude/ugc/work/vframes /tmp/w/hero2/vframes
for n in 2 3 4 5; do mkdir -p /tmp/w/hero2/pf$n; [ -f /tmp/w/hero2/pf$n/f0001.jpg ] || ffmpeg -v error -y -i $R/frames/pf$n.mp4 -q:v 3 /tmp/w/hero2/pf$n/f%04d.jpg; done
mkdir -p /tmp/w/bank
pip install -q --break-system-packages scipy numpy 2>/dev/null || true
echo setup-ok
