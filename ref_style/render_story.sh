#!/bin/bash
# render_story.sh <story> draft|final   draws every shot, 3 at a time. Run again to resume: finished pictures are kept, finished shots skipped.
cd "$(dirname "$0")"; S=$1; if [ "$2" = draft ]; then O=draft; Q="--res 270x480 --samples 2 --step 2"; else O=frames; Q="--res 1080x1920 --samples 5"; fi
mkdir -p build/$S/$O build/$S/log; export S O Q
one(){ d=build/$S/$O/$1; [ -f $d/ok ] && exit; find $d -name '*.png' -size -2k -delete 2>/dev/null
  blender -b --python scene.py -- $1 --story $S $Q --out $d > build/$S/log/$O_$1.txt 2>&1; n=$(ls $d/*.png 2>/dev/null | wc -l); [ "$O" = draft ] && w=$((($2+1)/2)) || w=$2
  if [ $n -ge $w ]; then touch $d/ok; echo "$1 ok $n"; else echo "$1 FAILED $n of $w"; fi; }
export -f one
python3 -c "import $S.shots as s
for n in s.ORDER: print(n, s.SHOTS[n]['frames'])" | xargs -P 3 -L 1 bash -c 'one $0 $1'
echo finished: $(ls build/$S/$O/*/ok | wc -l) shots
