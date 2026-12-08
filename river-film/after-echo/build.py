"""Rebuild the recital continuation using the adjacent studio assets and prior mix."""
import os
import sys
import subprocess
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
Path('work').mkdir(exist_ok=True)
def run(*cmd):
    subprocess.run(cmd,check=True)
if __name__=='__main__':
    run('ffmpeg','-v','error','-y','-i','assets/voice.m4a','-af',
        'aresample=48000,atrim=start_sample=3257600:end_sample=6942400,asetpts=PTS-STARTPTS',
        '-ac','2','-c:a','pcm_f32le','work/source.wav')
    run(sys.executable,'film.py','--samples','3','--out','work/picture.mp4')
    run(sys.executable,'sound_next.py')
    run(sys.executable,'deliver.py')
