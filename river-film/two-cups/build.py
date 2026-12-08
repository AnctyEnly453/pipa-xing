from pathlib import Path
import os,shutil,sys,subprocess
from deliver import parts,compose
os.chdir(Path(__file__).resolve().parent)
def run(*cmd):
    subprocess.run(cmd,check=True)
if __name__=='__main__':
    Path('work').mkdir(exist_ok=True)
    for key in ('player','aunt','guest','scholar','traveller'):
        name=f'person_{key}.npy'
        shutil.copy2(Path('../unspoken/work')/name,Path('work')/name)
    for key in ('styled','skiff'):
        name=key+'.npy'
        shutil.copy2(Path('../river-cut/work')/name,Path('work')/name)
    run(sys.executable,'river_people.py')
    for key,first,last in parts:
        run(sys.executable,'film.py','--samples','4' if key=='veil' else '3',
            '--from-sec',str(first/60),'--to-sec',str(last/60),'--out','work/'+key+'.mp4')
    run('ffmpeg','-v','error','-y','-i','assets/voice.m4a','-af',
        'aresample=48000,atrim=start_sample=7991038:end_sample=11700638,asetpts=PTS-STARTPTS',
        '-ac','2','-c:a','pcm_f32le','work/source.wav')
    run(sys.executable,'river_sound.py')
    compose()
