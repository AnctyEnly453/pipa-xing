"""Check encoded playback, frame continuity and alignment to the studio master."""
from assembly import *
import cv2
import numpy as np
from scipy.signal import correlate
from scipy.io.wavfile import read
from screening import sheet

def playback(file,count,fps,size,audio_duration):
    video,audio=probe(file)[:2]
    assert (video['width'],video['height'])==size
    assert video['r_frame_rate']==str(fps)+'/1'
    assert int(video['nb_frames'])==count,(file,video['nb_frames'])
    assert abs(float(video['duration'])-count/fps)<.001
    assert abs(float(audio['duration'])-audio_duration)<.002,(file,audio['duration'])
    assert audio['sample_rate']=='48000' and audio['channels']==2
    data=subprocess.check_output(['ffprobe','-v','error','-show_packets','-select_streams','v',
                                  '-show_entries','packet=pts_time','-of','json',file])
    pts=np.sort([float(p['pts_time']) for p in json.loads(data)['packets']])
    assert np.max(np.abs(pts-np.arange(count)/fps))<.000001
    run(*FF,'-xerror','-threads','6','-i',file,'-map','0:v','-map','0:a','-f','null','-')
    return dict(file=file,frames=count,seconds=float(video['duration']),audio_seconds=float(audio['duration']),fps=fps,
                bytes=Path(file).stat().st_size)
def get_frame(stream,n):
    stream.set(cv2.CAP_PROP_POS_FRAMES,n)
    ok,img=stream.read()
    assert ok
    return img
def joins():
    stream=cv2.VideoCapture(FULL)
    for (start,path),(end,_) in zip(EDITS,EDITS[1:]):
        clip=cv2.VideoCapture(path)
        for index in (start,end-1):
            expected=get_frame(clip,index-start)
            actual=get_frame(stream,index)
            assert np.array_equal(actual,expected),index
        clip.release()
    stream.release()
    points=[i/60 for x,_ in EDITS[1:-1] for i in (x-1,x)]
    sheet('edits-final',points,True)
def samples(file):
    pcm=subprocess.check_output([*FF,'-i',file,'-map','0:a:0','-f','f32le','-'])
    return np.frombuffer(pcm,dtype='<f4').reshape(-1,2)
def studio_alignment():
    master=samples(FULL)
    _,original=read('work/song.wav',mmap=True)
    ages=[.75,10.34,41.88,69.25,89.76,113.99,144.64,171.,193.2,232.33,243.76,253.,262.7,279.52,289.,299.1,312.1,322.79,329.13]
    lags=[]
    for at in ages:
        center=round(at*48000)
        clip=master[center-12000:center+12000,0]
        ref=original[center-15000:center+15000,0]
        # Normalize for changing energy, especially the rising opening note.
        power=np.r_[0.,np.cumsum(ref.astype('f8')**2)]
        gain=np.sqrt(np.maximum(1.e-25,power[len(clip):]-power[:-len(clip)]))
        similarity=correlate(ref,clip,mode='valid',method='fft')/gain
        lag=similarity.argmax()-3000
        lags.append(int(lag))
    assert np.max(np.abs(lags))<96,lags
    peak=float(np.max(np.abs(master)))
    assert peak<1.,peak
    return dict(max_time_offset_ms=max(abs(i) for i in lags)/48,studio_windows=len(ages),peak_dBFS=20*np.log10(peak))
def verify():
    status=[]
    for spec in [(FULL,20109,60,(1920,864),335.15),(TAIL,5483,60,(1920,864),5483/60),(LIGHT,10055,30,(1280,576),335.15)]:
        row=playback(*spec)
        print(row,flush=True)
        status.append(row)
    joins()
    result=dict(outputs=status,audio=studio_alignment())
    sheet('end-final',[262.62,263.45,271.74,272.97,274.15,282.16,285.6,288.05,298.73,299.53,300.89,302.72,306.2,311.22,313.62,320.97,323.1,325.82,328.41,332.17],True)
    print(result,flush=True)
    Path('work/delivery.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),'utf8')
if __name__=='__main__':verify()


