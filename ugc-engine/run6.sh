#!/bin/sh
cd /home/claude/ugc/work
for n in "$@"; do
  python3 audio5.py $n
  python3 render5.py $n full 0 2 &
  python3 render5.py $n full 1 2 &
  wait
  ./enc.sh $n
  echo done $n
done
