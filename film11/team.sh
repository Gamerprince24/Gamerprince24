# the team: two renderers (even and odd pictures), one checker, one finisher. S=work folder; run11/ there is a frozen copy of film..film11 and of the timing
cd "${S:?work folder}"; . w11/env.sh; export WORK=$PWD/run11/W SAMPLES=1; N=$($PY -c "import json;print(int(json.load(open('$WORK/timing.json'))['end']*60))"); R=run11/film11; mkdir -p f11
$PY $R/check.py f11 $N > w11/check.log 2>&1 &
$PY $R/finisher.py f11 seg11 $N > w11/finisher.log 2>&1 &
for w in 0 1; do ( for i in $(seq 60); do $PY $R/film11.py render f11 $w $N 2 120 >> w11/r$w.log 2>&1 && break; sleep 2; done ) & P[$w]=$!; done; wait ${P[0]} ${P[1]}; echo DONE >> w11/r0.log; wait; echo TEAMDONE
