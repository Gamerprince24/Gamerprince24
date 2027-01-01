# the team: two renderers (even and odd pictures), one checker, one finisher. S=work folder; run10/ there is a frozen copy of film..film10 and of the timing
cd "${S:?work folder}"; . w10/env.sh; export WORK=$PWD/run10/W SAMPLES=1; N=$($PY -c "import json;print(int(json.load(open('$WORK/timing.json'))['end']*60))"); R=run10/film10; mkdir -p f10
$PY $R/check.py f10 $N > w10/check.log 2>&1 &
$PY $R/finisher.py f10 seg10 $N > w10/finisher.log 2>&1 &
for w in 0 1; do ( for i in $(seq 60); do $PY $R/film10.py render f10 $w $N 2 120 >> w10/r$w.log 2>&1 && break; sleep 2; done ) & P[$w]=$!; done; wait ${P[0]} ${P[1]}; echo DONE >> w10/r0.log; wait; echo TEAMDONE
