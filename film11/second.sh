# The second computer: draws finished 600-picture parts from the end of the film backwards and hands each one back, locked, on this branch.
# usage: KEY=... [A=5400] bash film11/second.sh     log: ../second/log    ends with ALLDONE, or STOP and the reason
R=$(cd "$(dirname "$0")/.." && pwd); H=$R/../second; : "${KEY:?the key}"; export KEY; mkdir -p $H/f $H/seg $H/W $R/handback; cd $H; exec >>log 2>&1
stop(){ echo "STOP $*"; exit 1; }; PY="$H/env/bin/python -W ignore"
[ -d env ] || python3 -m venv env; env/bin/pip install -q bpy==5.3.1 numpy==2.5.5 scipy==1.18.1 pillow==13.0.0 opencv-python-headless==5.1.0.95 soundfile imageio-ffmpeg==0.8.2 || stop packages
ldconfig -p | grep -q libEGL_mesa || (apt-get update -q; apt-get install -y -q libegl1 libegl-mesa0 mesa-vulkan-drivers) >apt.log 2>&1 || stop mesa
command -v ffmpeg >/dev/null || ln -s $(env/bin/python -c 'import imageio_ffmpeg as i;print(i.get_ffmpeg_exe())') /usr/local/bin/ffmpeg
sysctl -qw vm.max_map_count=16000000
openssl enc -d -aes-256-cbc -pbkdf2 -pass env:KEY -in $R/film11/kit.enc | tar xz || stop kit
export WORK=$H/W SAMPLES=1 FPS=60; N=$($PY -c "import json;print(int(json.load(open('$WORK/timing.json'))['end']*60))")
# the same two pictures as the first computer, or nothing
for n in 4000 6800; do $PY $R/film11/film11.py render ref $n $((n+1)) 1 120 >ref.log 2>&1; done
$PY - <<'P' || stop "pictures differ from the first computer"
import cv2,numpy as np,sys
for n in(4000,6800):
    a,b=[cv2.imread(f'{d}/{n:05d}.jpg') for d in('kit','ref')]; d=99 if b is None or a.shape!=b.shape else np.abs(a.astype(float)-b).mean(); print('SAME?',n,round(float(d),3)); d<1.5 or sys.exit(1)
P
for a in $(seq 10200 -600 ${A:-5400}); do b=$((a+600)); [ $b -gt $N ] && b=$N; p=$(printf %05d $a); [ -f $R/handback/$p.enc ] && continue
    for w in 0 1; do ( for i in $(seq 12); do $PY $R/film11/film11.py render f $((a+w)) $b 2 120 >>r$w.log 2>&1 && break; sleep 2; done ) & done; wait
    for n in $(seq -f %05g $a $((b-1))); do [ -s f/$n.jpg ] && [ -s f/$n.json ] || stop "picture $n missing"; done
    $PY $R/film11/finish.py f seg/$p.mp4 - $a $b >finish.log 2>&1 || stop "finish $a"
    openssl enc -aes-256-cbc -pbkdf2 -pass env:KEY -in seg/$p.mp4 -out $R/handback/$p.enc
    cd $R; git add handback/$p.enc; git commit -qm "Episode 6: part $a"; for i in 1 2 3 4 5; do git push -q origin HEAD && break; sleep 15; done || stop "push $a"; cd $H; echo "PART $a $(date +%H:%M)"
done; echo ALLDONE
