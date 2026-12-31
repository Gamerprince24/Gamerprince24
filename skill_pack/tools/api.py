"""Writes guide/19_API_REFERENCE.md: every function and class of the studio with its arguments and first comment.   api.py CODEFOLDER OUT.md"""
import ast,sys,os,re
G=[('Characters: meshes, faces, skeleton','film/chars.py film/pose.py film2/cast2.py film3/cast3.py film4/cast4.py film5/cast5.py film6/cast6.py film7/cast7.py film8/cast8.py film9/cast9.py'),('Creatures','film3/beast3.py'),
('Stage: time, shaders, camera, light, 3D effects','film4/stage.py'),('Poses, timing, blows','film4/moves.py'),('Helpers and effects of the later films','film5/film5.py film6/film6.py film7/film7.py film8/film8.py film9/film9.py film9/moods9.py'),
('Places and building parts','film2/town2.py film3/town3.py film4/world4.py film5/world5.py film6/world6.py film7/world7.py film8/world8.py film9/world9.py film_new/world.py'),('Magic circles','film4/signs.py film5/signs5.py film8/signs8.py film9/signs9.py'),
('Sound kit','film/synth.py film3/kit.py film5/sound.py film6/sound.py film7/sound.py film8/sound.py film9/sound.py'),('Finishing','film6/finish.py film9/finish.py')]
C,O=sys.argv[1:]; o=['# 19. Reference: every function in the studio','','Made automatically from the code. `name(arguments)`: what the comment in the code says. Read the function itself before using it for the first time.']; n=0
for h,fs in G:
    o+=['','## '+h]
    for f in fs.split():
        p=f'{C}/{f}'
        if not os.path.exists(p): continue
        s=open(p).read(); L=s.split('\n'); T=ast.parse(s); d=(ast.get_docstring(T) or '').split('\n')[0]; q=[]
        def one(x,pre=''):
            a=ast.unparse(x.args); a=re.sub(r'^self(, )?|^s(, |$)','',a) if pre else a; c=L[x.lineno-1]; c=c.split('   # ',1)[1].strip() if '   # ' in c else (ast.get_docstring(x) or '').split('\n')[0]; return f"`{pre}{x.name}({a})`"+(f': {c}' if c else '')
        for x in T.body:
            if isinstance(x,ast.FunctionDef) and not any('sh(' in ast.unparse(k) for k in x.decorator_list): q.append(one(x))
            if isinstance(x,ast.ClassDef):
                c=L[x.lineno-1]; c=c.split('   # ',1)[1] if '   # ' in c else (ast.get_docstring(x) or '').split('\n')[0]; q.append(f'**class {x.name}** {c}'.strip()); q+=[('  - '+one(m,x.name+'.')) for m in x.body if isinstance(m,ast.FunctionDef) and (m.name=='__init__' or m.name[0]!='_')]
        if q: o+=['',f'### {f}',*([d] if d else []),*[(z if z[:3]=='  -' else '- '+z) for z in q]]; n+=len(q)
open(O,'w').write('\n'.join(o)+'\n'); print(n,'entries',os.path.getsize(O)>>10,'KB')
