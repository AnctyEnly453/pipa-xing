from frames import contact
from pathlib import Path
import subprocess,sys,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from assemble import out
from exports import episodes
from check_film import verify,probe
import av
def inrange(file,start,stop):
    # Decoded frames are compared so container metadata differences are immaterial.
    data=[]
    with av.open(str(file)) as f:
        v=f.streams.video[0]
        v.thread_type='AUTO'
        f.seek(round((start/60.)/v.time_base),stream=v)
        for f0 in f.decode(v):
            idx=round(f0.time*60.)
            if idx<start:continue
            if idx>=stop:break
            data.append(hashlib.blake2s(f0.to_ndarray(format='yuv420p')).digest())
    return data
contact(out,[236.1,239.11,241.17,246.22,264.58,269.19,280.89,283.42,285.87,287.75,290.39,295.76,300.36,302.64,306.86,308.67,310.26,311.47,313.62,315.86,319.75,323.19,328.82,334.76],'answer-final')
verify()
for _,name,start,end,_ in episodes:
    info=probe(name+'.mp4','-show_entries','stream=nb_frames,duration')['streams']
    assert int(info[0]['nb_frames'])==end-start
    stop=min(end/60.,float(probe('assets/voice.m4a','-show_entries','stream=duration')['streams'][0]['duration']))
    assert abs(float(info[1]['duration'])-(stop-start/60.))<.002
print('Episode durations agree.',flush=True)
a=inrange('../glance-study/琵琶女-欲语还休.mp4',0,1142)
b=inrange(out,2438,3580)
assert len(a)==len(b)==1142 and a==b
print('Every frame from the approved take is preserved.',flush=True)

