#!/bin/bash
# Records every line of a film.  tools/voice/record.sh FILM [seeds, default "23 37 11"]      (run it in the background: about 1 minute per line and seed without a graphics card)
# 1 ACT: each line is acted from its description, once per seed.  2 SAME PERSON: every take is laid onto that character's ONE recording in voices/.  3 CHOOSE: the best take goes to code/FILM/takes
# Which recording belongs to whom: voices/voices.json. Never run this beside a renderer on a 16 GB machine: the memory runs out and one of them is killed.
set -e; cd "$(dirname "$0")/../.."; R=$PWD; F=$1; W=$R/work/$F/voice; mkdir -p "$W"; PY="${VPY:-$R/tools/voice/env/bin/python} -W ignore"; export CB=${CB:-$R/tools/voice/models/chatterbox} N=${N:-4} OMP_NUM_THREADS=${N:-4}
python3 "$R/code/$F/script.py" lines "$W/lines.json"
for s in ${2:-23 37 11}; do
  [ "$(ls "$W/act$s" 2>/dev/null | wc -l)" -ge "$($PY -c "import json;print(len(json.load(open('$W/lines.json'))))")" ] || SEED=$s $PY tools/voice/act.py "$W/lines.json" "$W/act$s"
done
$PY - "$F" "$W" ${2:-23 37 11} <<'P'
import sys,os,json,subprocess; R=os.getcwd(); F,W,*S=sys.argv[1:]; sys.path.insert(0,f'{R}/code/{F}'); from script import LINES; V=json.load(open(R+'/voices/voices.json')); by={}
for l in LINES: by.setdefault(V[l[1]]['recording'],[]).append(l[0])      # KeyError here: give the new character a recording first, see guide/11_VOICE.md
for ref,ids in by.items():
    for s in S:
        todo=[f'{W}/act{s}/{i}.wav' for i in ids if not os.path.exists(f'{W}/same{s}/{i}.wav')]
        if todo: subprocess.run([sys.executable,'-W','ignore',R+'/tools/voice/same_voice.py',R+'/voices/'+ref,f'{W}/same{s}',*todo],check=True)
    json.dump([l for l in json.load(open(W+'/lines.json')) if l[0] in ids],open(W+'/part.json','w')); subprocess.run([sys.executable,'-W','ignore',R+'/tools/voice/choose.py',W+'/part.json',R+'/voices/'+ref,*[f'{W}/same{s}' for s in S],'--into',f'{R}/code/{F}/takes'],check=True)
P
echo VOICES DONE
