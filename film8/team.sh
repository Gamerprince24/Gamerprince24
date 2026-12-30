# the team: two renderers (even and odd pictures), one checker, one finisher. S=work folder; run8/ there is a frozen copy of film3..film8 and of the timing
cd "${S:?work folder}"; . w8/env.sh; export WORK=$PWD/run8/W SAMPLES=1; N=$($PY -c "import json;print(int(json.load(open('$WORK/timing.json'))['end']*60))"); R=run8/film8
$PY $R/check.py f8 $N > w8/check.log 2>&1 &
$PY $R/finisher.py f8 seg8 $N > w8/finisher.log 2>&1 &
for w in 0 1; do ( for i in $(seq 60); do $PY $R/film8.py render f8 $w $N 2 120 >> w8/r$w.log 2>&1 && break; sleep 2; done; echo DONE$w >> w8/r$w.log ) & done; wait; echo TEAMDONE
