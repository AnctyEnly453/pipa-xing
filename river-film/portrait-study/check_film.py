"""Check the complete deliverable using ffprobe and a full ffmpeg decode."""
from pathlib import Path
import subprocess,json,numpy as np
from assemble import out,chapters
from captions import lines
def probe(file,*flags):
    return json.loads(subprocess.check_output(['ffprobe','-loglevel','error','-of','json',*flags,file]))
def audio_hash(file):
    return subprocess.check_output(['ffmpeg','-loglevel','error','-i',file,'-map','0:a:0','-c:a','copy','-f','hash','-hash','sha256','-'])
def verify():
    info=probe(out,'-show_streams','-show_chapters')
    assert len(info['chapters'])==len(chapters)
    v,a=info['streams'][:2]
    assert v['nb_frames']=='20109' and (v['width'],v['height'])==(1920,864)
    assert abs(float(a['duration'])-335.147)<.02 and a['channels']==2
    packets=probe(out,'-select_streams','v:0','-show_entries','packet=pts_time')['packets']
    ts=np.sort([float(x['pts_time']) for x in packets])
    assert np.max(abs(ts-np.arange(20109)/60.))<.00015
    assert audio_hash(out)==audio_hash('assets/voice.m4a')
    timing=[v for _,ts in lines for v in ts]
    assert all(x<y for x,y in zip(timing,timing[1:]))
    print('timestamps and intact audio verified. Checking full picture and sound.',flush=True)
    subprocess.run(['ffmpeg','-loglevel','error','-xerror','-hwaccel','cuda','-hwaccel_output_format','cuda','-i',out,
                    '-map','0:v:0','-map','0:a:0','-f','null','-'],check=True)
    print('Complete',len(ts),len(lines),'lyrics',len(chapters),'chapters',flush=True)
if __name__=='__main__':verify()
