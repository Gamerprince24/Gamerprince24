"""Puts the skill pack together from this repository.   make_pack.py OUTFOLDER [folder with the hero .blend and pictures, from tools/hero_export.py] [finished practice film .mp4]"""
import sys,os,shutil,glob,subprocess
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K=R+'/skill_pack'; O=sys.argv[1]+'/KISHH_STUDIO'; shutil.rmtree(O,ignore_errors=True)
ig=shutil.ignore_patterns('__pycache__','*.blend','*.pyc'); os.makedirs(O)
for d in('guide','tools','voices'): shutil.copytree(f'{K}/{d}',f'{O}/{d}',ignore=shutil.ignore_patterns('__pycache__','env','models'))
for n in['film',*['film%d'%i for i in range(2,10)]]: shutil.copytree(f'{R}/{n}',f'{O}/code/{n}',ignore=ig)
shutil.copytree(K+'/film_new',O+'/code/film_new',ignore=ig)
import re; m=open(R+'/film4/moves.py').read(); m=m[m.index('PO=dict(')+8:m.index('def pose(')].rstrip().rstrip(')'); P=re.sub(r'^(\w+)=B\(',r"    '\1': pose_values(",m.strip(),flags=re.M); shutil.copytree(K+'/simple',O+'/code/simple')   # the hero's poses go into the one-file kit
p=O+'/code/simple/hero_scene.py'; s=open(p).read().replace('#POSES#',P+')'); open(p,'w').write(s); compile(s,p,'exec')
subprocess.run([sys.executable,K+'/tools/api.py',O+'/code',O+'/guide/19_API_REFERENCE.md'],check=True)
for f in('START_HERE.md','SKILL.md','AGENTS.md'): os.path.exists(f'{K}/{f}') and shutil.copy(f'{K}/{f}',O)
len(sys.argv)>2 and shutil.copytree(sys.argv[2],O+'/character')
if len(sys.argv)>3: shutil.copy(sys.argv[3],O+'/practice_film.mp4')
else: p=O+'/START_HERE.md'; s=open(p).read(); open(p,'w').write(''.join(l for l in s.splitlines(True) if 'practice_film.mp4' not in l))
G=sorted(glob.glob(O+'/guide/*.md'))
if os.path.exists(O+'/SKILL.md'): open(O+'/ALL_IN_ONE.md','w').write('\n\n'.join(['# KISHH STUDIO: everything in one file (SKILL.md and all guides, for an AI that only takes text)',*[f'\n\n<!-- FILE: {os.path.relpath(p,O)} -->\n\n'+open(p).read() for p in[O+'/SKILL.md',*G]],'\n\n<!-- FILE: code/simple/hero_scene.py -->\n\n# The one-file kit: the real hero in any Blender. Keep PART 1, rewrite PART 2\n\n```python\n'+open(O+'/code/simple/hero_scene.py').read()+'\n```\n']))
print(O,sum(os.path.getsize(p) for p in glob.glob(O+'/**',recursive=True) if os.path.isfile(p))>>20,'MB')
z=sys.argv[1]+'/Kishh_Clips_Studio_Skill_Pack'; os.path.exists(z+'.zip') and os.remove(z+'.zip'); shutil.make_archive(z,'zip',sys.argv[1],'KISHH_STUDIO'); print(z+'.zip',os.path.getsize(z+'.zip')>>20,'MB')
