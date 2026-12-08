from pathlib import Path
import subprocess
import json

clip='琵琶行-从莺语到秋月白.mp4'
long='琵琶行-从急雨到秋月白.mp4'
solo='莺语到秋月白-单听音效.mp4'
ff=['ffmpeg','-y','-v','error']

def mux(track,out,joined=False):
    picture=['-f','concat','-safe','0','-i','work/sequence.ffconcat'] if joined else ['-i','work/picture.mp4']
    subprocess.run(ff+picture+['-i','work/'+track+'.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','320k','-movflags','+faststart',out],check=True)

def verify(path,frames):
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',path]))
    video,audio=info['streams']
    assert video['r_frame_rate']=='60/1' and int(video['nb_frames'])==frames
    assert (video['width'],video['height'])==(1920,864)
    assert int(audio['sample_rate'])==48000 and audio['channels']==2
    for media in (audio,video):
        assert abs(float(media['duration'])-frames/60)<.002 and float(media['start_time'])==0.
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',path,'-map','0:v','-map','0:a','-f','null','-'],check=True)
    print(frames,video['duration'],audio['duration'],Path(path).stat().st_size,flush=True)

if __name__=='__main__':
    Path('work/sequence.ffconcat').write_text("ffconcat version 1.0\nfile '../../two-voices/work/picture.mp4'\nduration 21.900000000\nfile 'picture.mp4'\n",encoding='ascii')
    mux('mix',clip)
    mux('combined',long,True)
    mux('fx',solo)
    for path,frames in [(clip,3292),(long,4606),(solo,3292)]:
        verify(path,frames)
