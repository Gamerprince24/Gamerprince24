# the team: two renderers (even and odd pictures), one checker, one finisher. S=work folder; run13/ there is a frozen copy of film..film13 and of the timing
cd "${S:?work folder}"; . w13/env.sh; export WORK=$PWD/run13/W SAMPLES=1; N=$($PY -c "import json;print(int(json.load(open('$WORK/timing.json'))['end']*60))"); R=run13/film13; mkdir -p f13
$PY $R/check.py f13 $N > w13/check.log 2>&1 &
$PY $R/finisher.py f13 seg13 $N > w13/finisher.log 2>&1 &
for w in 0 1; do ( for i in $(seq 60); do $PY $R/film13.py render f13 $w $N 2 120 >> w13/r$w.log 2>&1 && break; sleep 2; done ) & P[$w]=$!; done; wait ${P[0]} ${P[1]}; echo DONE >> w13/r0.log; wait; echo TEAMDONE
