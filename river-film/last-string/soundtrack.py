"""Lay the existing foley stems and the new ending under one continuous vocal."""
from assembly import FF,run
from timbre import sr,time,noise,room,layer,register,string
from scipy.io.wavfile import read,write
from scipy.ndimage import minimum_filter1d,gaussian_filter1d
from ending_cast import notes
import numpy as np

first=14626*800
end=20109*800
pi=np.pi
effects=np.zeros((end-first,2),'f4')
def put(at,wave,weight,pan=0):
    layer(effects,at-first/sr,wave,weight,pan)
def movement(at,d,amount,pan=0,low=518,high=3472):
    t=time(d)
    touch=noise(t,low,high)*np.sin(pi*t/d)**1.7*(.59+.41*np.cos(21*t)**2)
    put(at,touch,amount,pan)
def wood(at,amount,pan):
    t=time(.26)
    tap=noise(t,164,1907)*np.exp(-t/.017)
    tap+=.59*np.sin(t*2*pi*253)*np.exp(-t/.063)
    put(at,tap,amount,pan)
def lap(at,amount,pan):
    t=time(1.43)
    sig=(.69*noise(t,122,638)+.25*noise(t,696,3104))*np.sin(pi*t/1.43)**1.4
    put(at,sig,amount,pan)
def memory():
    movement(246.59,.73,.011,-.31)
    # A stem brushes the paper, then the lower edge of the window detaches.
    for at,d,v in [(248.52,.38,.019),(249.56,.51,.019),(250.23,.37,.012),(252.27,.51,.017)]:
        movement(at,d,v,.38,961,5430)
    wood(252.78,.041,.42)
    t=time(1.19)
    sig=np.sin(2*pi*(207*t+33*t*t+.082*np.sin(8*t)))+.47*noise(t,461,1956)
    put(252.82,sig*np.sin(pi*t/1.19)**2,.017,.40)
    movement(253.13,3.68,.008,.42,203,2697)
    for at,hz in [(256.28,726),(256.53,588)]:
        t=time(.27)
        sig=np.sin(2*pi*(hz*t-121*t*t))*np.sin(pi*t/.27)**1.91
        put(at,sig,.032,.18)
    for j in range(4):movement(257.3+.25*j,.197,.023/(1+j*.42),.21-j*.19,295,2284)
    wood(260.34,.029,-.2)
def answer():
    movement(269.84,1.01,.021,-.31,429,3180)
    wood(271.57,.064,-.30)
    movement(271.88,.386,.017,-.31)
    lap(280.10,.014,.15)
    lap(283.1,.011,-.38)
    movement(286.89,.45,.013,-.23)
    movement(287.49,.84,.020,-.35)
    wood(288.45,.061,-.27)
    # Short sympathetic strokes in the rapid passage, following the notes
    # in the backing track. Leave space for the last sustained vocal.
    for i,(stamp,value) in enumerate(notes):
        quick=stamp<294.1 or 322.77<stamp<324.84
        if not quick and 298.5<stamp<322.77:continue
        bright=i%3==1
        note=string(register(stamp,bright),.092 if quick else .221,value,bright)
        amount=(.073 if stamp<294.1 else .044)*value
        put(stamp,note,amount,-.21)
    movement(299.34,.73,.013,.21)
    movement(301.81,.56,.013,-.12)
    movement(319.84,1.74,.011,.27)
    movement(325.82,.45,.008,-.19,483,2687)
    # Ripples fade out before the end of the recording.
    for at,v,pan in [(326.11,.007,.27),(327.88,.009,-.52),(329.29,.006,.18),(330.64,.004,-.14),(332.7,.002,.21)]:
        lap(at,v,pan)
def mix():
    run(*FF,'-i','assets/voice.m4a','-af',f'aresample=48000,apad,atrim=end_sample={end}','-ac','2','-c:a','pcm_f32le','work/song.wav')
    rate,song=read('work/song.wav')
    assert rate==sr and len(song)==end
    song*=.755
    entry=[(4072,5386,'two-voices'),(5386,8678,'after-echo'),(8678,9989,'capital-days'),(9989,11592,'unspoken'),(11592,14626,'two-cups')]
    # Remove excerpt fades; fade the ambience alone at an edit.
    ramp=np.linspace(0,1,480)[:,None]
    for a,b,folder in entry:
        rate,added=read('../'+folder+'/work/add.wav')
        size=800*(b-a)
        assert rate==sr and len(added)>=size
        added=added[:size]
        added[:480]*=ramp
        added[-480:]*=ramp[::-1]
        song[a*800:b*800]+=added
    memory()
    answer()
    room(effects,.043,.049)
    song[first:]+=effects
    write('work/ending-effects.wav',sr,effects)
    block=240
    peak=np.abs(song).reshape(-1,block,2).max(axis=(1,2))
    gain=gaussian_filter1d(minimum_filter1d(np.minimum(1.,.86/np.maximum(.00001,peak)),11),1.7)
    song*=np.interp(np.arange(end),np.arange(len(gain))*block,gain)[:,None]
    write('work/complete.wav',sr,song)
    tail=song[first:]
    tail[:480]*=ramp
    write('work/tail.wav',sr,tail)
if __name__=='__main__':mix()

