"""Rebuild the city film in sequential passes to bound GPU and system memory."""
import os
from pathlib import Path
import subprocess
import sys
from deliver import parts,assemble,verify
os.chdir(Path(__file__).resolve().parent)
def run(*cmd):
    subprocess.run(cmd,check=True)
def prepare():
    import numpy as np
    import player,anatomy
    Path('work').mkdir(exist_ok=True)
    for name,fn in [('woman',player.woman),('actor',anatomy.actor)]:
        np.save('work/'+name+'.npy',fn().array())
if __name__=='__main__':
    prepare()
    run(sys.executable,'company.py')
    for name,first,last in parts:
        run(sys.executable,'film.py','--samples','3','--from-sec',str(first/60),'--to-sec',str(last/60),'--out','work/'+name+'.mp4')
    run('ffmpeg','-v','error','-y','-i','assets/voice.m4a','-af',
        'aresample=48000,atrim=start_sample=6942238:end_sample=8519038,asetpts=PTS-STARTPTS','-ac','2','-c:a','pcm_f32le','work/source.wav')
    run(sys.executable,'city_sound.py')
    assemble()
    verify()
