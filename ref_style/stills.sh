#!/bin/bash
# quick look: stills.sh <story> "<shot[:fraction]> ..."  -> build/<story>/stills/<shot>_<frame>.png
cd "$(dirname "$0")"; S=$1; O=build/$S/stills; mkdir -p $O
one(){ n=${1%%:*}; fr=${1#*:}; [ "$fr" = "$1" ] && fr=.6; k=$(python3 -c "import $2.shots as s; print(int((s.SHOTS['$n']['frames']-1)*$fr))"); blender -b --python scene.py -- $n --story $2 --res 324x576 --samples 4 --only $k-$k --force --out $O/t_$n > $O/$n.log 2>&1; f=$O/t_$n/$(printf %04d $k).png; [ -f $f ] && mv $f $O/${n}_$(printf %03d $k).png || { echo "FAILED $n"; grep -E "Error|error" $O/$n.log | tail -2; }; rm -rf $O/t_$n; }
export -f one; export O; echo $2 | tr ' ' '\n' | xargs -P 3 -I{} bash -c "one {} $S"
