# the team: two renderers (even and odd pictures), one checker, one finisher. S=work folder; run12/ there is a frozen copy of film..film12 and of the timing
cd "${S:?work folder}"; . w12/env.sh; export WORK=$PWD/run12/W SAMPLES=1; N=$($PY -c "import json;print(int(json.load(open('$WORK/timing.json'))['end']*60))"); R=run12/film12; mkdir -p f12
$PY $R/check.py f12 $N > w12/check.log 2>&1 &
$PY $R/finisher.py f12 seg12 $N > w12/finisher.log 2>&1 &
for w in 0 1; do ( for i in $(seq 60); do $PY $R/film12.py render f12 $w $N 2 120 >> w12/r$w.log 2>&1 && break; sleep 2; done ) & P[$w]=$!; done; wait ${P[0]} ${P[1]}; echo DONE >> w12/r0.log; wait; echo TEAMDONE
