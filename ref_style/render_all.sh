#!/bin/bash
# full-quality render of every shot, two at a time (re-run to resume: finished frames are kept)
cd "$(dirname "$0")"
go(){ for s in "$@"; do blender -b --python scene.py -- $s --res 1080x1920 --samples 5 > build/log_$s.txt 2>&1; done; }
go s1 s3 s5 s7 s9 & go s6 s4 s2 s8 & wait
