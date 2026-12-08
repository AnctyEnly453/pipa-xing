from pathlib import Path
import subprocess,json
parts=[('veil',11592,11927),('ledger',11927,12635),('alone',12635,13557),('answer',13557,14626)]
solo='琵琶行-两盏茶.mp4'
full='琵琶行-从京城到天涯.mp4'
old=Path('../unspoken/琵琶行-京城到门前.mp4')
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
    subprocess.run(ff+['-i',str(old),'-map','0:v:0','-c:v','copy','work/before.mp4'],check=True)
    mux([('before',8678,11592),*parts],'extended',full)
    verify(solo,3034)
    verify(full,5948)
if __name__=='__main__':compose()
