from pathlib import Path
import os,sys,subprocess,shutil
from deliver import parts,compose
os.chdir(Path(__file__).resolve().parent)
def run(*cmd):
    subprocess.run(cmd,check=True)
if __name__=='__main__':
    Path('work').mkdir(exist_ok=True)
    for mask in ['person_*.npy','extra_*.npy']:
        for asset in Path('../capital-days/work').glob(mask):
            shutil.copy2(asset,Path('work')/asset.name)
    run(sys.executable,'sculpt_guests.py')
    run(sys.executable,'secondary.py')
    for key,first,last in parts:
        run(sys.executable,'film.py','--samples','3','--from-sec',str(first/60),'--to-sec',str(last/60),'--out','work/'+key+'.mp4')
    run('ffmpeg','-v','error','-y','-i','assets/voice.m4a','-af',
        'aresample=48000,atrim=start_sample=7991038:end_sample=9273438,asetpts=PTS-STARTPTS','-ac','2','-c:a','pcm_f32le','work/source.wav')
    run(sys.executable,'quiet_room.py')
    compose()
