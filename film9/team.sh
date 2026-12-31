# the team: two renderers (even and odd pictures), one checker, one finisher. S=work folder; run9/ there is a frozen copy of film..film9 and of the timing
cd "${S:?work folder}"; . w9/env.sh; export WORK=$PWD/run9/W SAMPLES=1; N=$($PY -c "import json;print(int(json.load(open('$WORK/timing.json'))['end']*60))"); R=run9/film9; mkdir -p f9
$PY $R/check.py f9 $N > w9/check.log 2>&1 &
$PY $R/finisher.py f9 seg9 $N > w9/finisher.log 2>&1 &
for w in 0 1; do ( for i in $(seq 60); do $PY $R/film9.py render f9 $w $N 2 120 >> w9/r$w.log 2>&1 && break; sleep 2; done ) & P[$w]=$!; done; wait ${P[0]} ${P[1]}; echo DONE >> w9/r0.log; wait; echo TEAMDONE
