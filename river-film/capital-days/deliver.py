"""Assemble the contiguous renders and audit the resulting MP4 timestamps."""
import json
import subprocess
from pathlib import Path
clip='琵琶行-京城少年事.mp4'
parts=[('entry',8678,9494),('hall',9494,9666),('mentor',9666,9928),('tail',9928,10649)]
def probe(path):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',path]))['streams']
def assemble():
    lines=['ffconcat version 1.0']
    for name,first,last in parts:
        assert int(probe('work/'+name+'.mp4')[0]['nb_frames'])==last-first
        lines.extend([f"file '{name}.mp4'",f"duration {(last-first)/60:.9f}"])
    Path('work/sequence.ffconcat').write_text('\n'.join(lines)+'\n',encoding='ascii')
    cmd=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','work/sequence.ffconcat','-i','work/mix.wav',
         '-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','320k','-movflags','+faststart',clip]
    subprocess.run(cmd,check=True)
def verify():
    v,a=probe(clip)
    assert (v['width'],v['height'],v['r_frame_rate'])==(1920,864,'60/1')
    assert a['sample_rate']=='48000' and a['channels']==2
    assert float(v['duration'])==32.85 and abs(float(a['duration'])-32.85)<.001
    packets=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_packets','-show_entries','packet=pts_time','-of','json',clip]))
    pts=sorted(float(p['pts_time']) for p in packets['packets'])
    assert len(pts)==1971 and all(abs(t-i/60)<.000001 for i,t in enumerate(pts))
    subprocess.run(['ffmpeg','-v','error','-xerror','-threads','3','-i',clip,'-map','0:v','-map','0:a','-f','null','-'],check=True)
    print('Verified 1971 frames, 32.85 s, stereo.',flush=True)
if __name__=='__main__':
    assemble()
    verify()
