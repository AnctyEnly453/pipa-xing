from pathlib import Path
import subprocess,json
parts=[('interrupt',9989,10404),('friends',10404,10759),('memory',10759,11592)]
solo='琵琶行-话到唇边.mp4'
full='琵琶行-京城到门前.mp4'
old=Path('../capital-days/琵琶行-京城少年事.mp4')
ff=['ffmpeg','-v','error','-y']
def probe(path):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(path)]))['streams']
def mux(pieces,track,name):
    lines=['ffconcat version 1.0']
    for key,first,last in pieces:
        assert int(probe('work/'+key+'.mp4')[0]['nb_frames'])==last-first
        lines.extend([f"file '{key}.mp4'",f'duration {(last-first)/60:.9f}'])
    path=Path('work/'+track+'.ffconcat')
    path.write_text('\n'.join(lines)+'\n',encoding='ascii')
    subprocess.run(ff+['-f','concat','-safe','0','-i',str(path),'-i','work/'+track+'.wav','-map','0:v','-map','1:a','-c:v','copy',
                       '-c:a','aac','-b:a','320k','-movflags','+faststart',name],check=True)
def verify(name,frames):
    v,a=probe(name)
    assert (v['width'],v['height'],v['r_frame_rate'])==(1920,864,'60/1')
    assert a['sample_rate']=='48000' and a['channels']==2
    assert abs(float(v['duration'])-frames/60)<.00001 and abs(float(a['duration'])-frames/60)<.001
    pk=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_packets','-show_entries','packet=pts_time','-of','json',name]))
    pts=sorted(float(k['pts_time']) for k in pk['packets'])
    assert len(pts)==frames and all(abs(t-i/60)<.000001 for i,t in enumerate(pts))
    subprocess.run(ff+['-xerror','-threads','3','-i',name,'-map','0:v','-map','0:a','-f','null','-'],check=True)
    print(name,frames,frames/60,flush=True)
def compose():
    mux(parts,'mix',solo)
    subprocess.run(ff+['-threads','3','-i',str(old),'-an','-frames:v','1311','-c:v','h264_nvenc','-preset','p5','-cq','18','-b:v','0','-g','120','-bf','2','work/before.mp4'],check=True)
    mux([('before',8678,9989),*parts],'extended',full)
    verify(solo,1603)
    verify(full,2914)
if __name__=='__main__':compose()
