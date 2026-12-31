"""levels.py TRACK.mp3 ... : loudness (dB below full) every 5 seconds, to see the shape of a track at a glance"""
import sys,subprocess,numpy as np
for f in sys.argv[1:]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','11025','-'],capture_output=True).stdout,'f4'); n=11025*5; m=len(a)//n
    d=20*np.log10(np.sqrt((a[:m*n].reshape(m,n)**2).mean(1))+1e-5); print(f.split('/')[-1][:-4],'%.0fs'%(len(a)/11025),' '.join('%.0f'%-x for x in d))
