# the team: two renderers (even and odd pictures), one checker, one finisher. S=work folder; run8/ there is a frozen copy of film..film8 and of the timing; AW=first picture of the awakening, drawn first because Heaven's mirror shows it
cd "${S:?work folder}"; . w8/env.sh; export WORK=$PWD/run8/W SAMPLES=1; AW=${AW:?}; N=$($PY -c "import json;print(int(json.load(open('$WORK/timing.json'))['end']*60))"); R=run8/film8
rend(){ for w in 0 1; do ( for i in $(seq 60); do $PY $R/film8.py render f8 $(($1+w)) $2 2 120 >> w8/r$w.log 2>&1 && break; sleep 2; done ) & P[$w]=$!; done; wait ${P[0]} ${P[1]}; }
$PY $R/check.py f8 $N > w8/check.log 2>&1 &
rend $((AW-16)) $((AW+524)); mkdir -p $WORK/mir; for n in $(seq $((AW-16)) 2 $((AW+522))); do f=$(printf %05d $n); [ -s $WORK/mir/$f.jpg ] || ffmpeg -v error -y -i f8/$f.jpg -vf scale=432:-2,eq=contrast=1.15:saturation=1.1 -q:v 3 $WORK/mir/$f.jpg </dev/null; done; echo MIRROR >> w8/r0.log
$PY $R/finisher.py f8 seg8 $N > w8/finisher.log 2>&1 &
rend 0 $N; echo DONE >> w8/r0.log; wait; echo TEAMDONE
