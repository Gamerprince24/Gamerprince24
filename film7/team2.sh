# two renderers, one checker. first the sampling and the firework frames must be in (S=work folder with w7/ scripts, run7/ frozen copy, f7/ frames)
cd "${S:?work folder}"; . w7/env.sh; export WORK=$PWD/run7/W SAMPLES=1
bl/bin/python w7/check.py > check.log 2>&1 &
r(){ while ! grep -q CHECKED check.log; do timeout 1500 $PY w7/arm.py arm 0 0 1 $(tr , '\n' < w7/arm.lst | awk "NR%2==$1" | while read n; do [ -e arm/$(printf %05d $n).json ] || echo $n; done | head -300 | paste -sd,) >> arm.w$1.log 2>&1; sleep 3; done; }
r 0 & r 1 & wait; echo TEAMDONE
