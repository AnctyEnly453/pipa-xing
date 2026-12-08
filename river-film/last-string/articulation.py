"""Synthesize and mix two contrasting plucks, with a shared resonating body."""
from pathlib import Path
from math import pi
import numpy as np
from scipy.signal import sosfilt,butter,fftconvolve
from scipy.ndimage import minimum_filter1d,gaussian_filter1d
from scipy.io.wavfile import read,write
import voices
from drumming import wet
sr,original=read('work/original.wav')
rate,melody=read('../../work/other.wav')
rng=np.random.default_rng(692)
tracks={k:np.zeros_like(original,dtype='f8') for k in ['bass','thin','rain']}
def time(duration):
    return np.arange(round(duration*sr))/sr
def noise(t,low,high):
    x=sosfilt(butter(2,[low,high],btype='bandpass',fs=sr,output='sos'),rng.normal(size=len(t)))
    return x/(np.std(x)+1.e-8)
def room(x,decay=.092,amount=.087):
    t=time(decay*4.)
    for c in (0,1):
        ir=noise(t,384,6209)*np.exp(-t/decay)
        ir[:round(.023*sr)]=0
        x[:,c]+=amount*fftconvolve(x[:,c],ir/np.linalg.norm(ir))[:len(x)]
def layer(track,at,note,weight,position):
    k=round(at*sr)
    n=min(len(note),len(track)-k)
    if n>0:
        track[k:k+n]+=weight*note[:n,None]*np.sqrt([1.-position,1.+position])
def register(t,bright):
    # Pick a pitch already present in this part of the arrangement; use the
    # harmonic sum, to avoid triggering on drums or a single high overtone.
    k=round(rate*(t+.005))
    samples=melody[k:k+round(.21*rate)]
    spec=np.abs(np.fft.rfft(samples*np.hanning(len(samples)),65536))
    hz=np.fft.rfftfreq(65536,1/rate)
    pitches=np.arange(66,81) if bright else np.arange(50,63)
    pitches=pitches[np.isin(pitches%12,[1,2,4,6,8,9,11])]
    freqs=440.*2.**((pitches-69)/12.)
    weights=np.zeros_like(freqs)
    for j,f in enumerate(freqs):
        for h in range(1,6):
            peak=spec[abs(hz-h*f)<max(6,h*f*.018)].max()
            weights[j]+=peak*[1,.72,.45,.32,.19][h-1]
        if bright:
            weights[j]*=min(1.,f/441.)
        else:
            weights[j]*=np.exp(-.5*(np.log(f/193.)/.49)**2)
    return freqs[weights.argmax()]
def string(f,decay,dynamic,thin,grace=False):
    t=time(decay*5.1)
    contact=.5*np.pi*(.125 if thin else .29)
    phase=2*pi*f*(t+.00033*(1.-np.exp(-t/.018)))
    signal=np.zeros_like(t)
    for n in range(1,23):
        hz=n*f
        if hz>14200:break
        # The low strings have the bite of a rapidly damped comb of upper
        # partials. A gentler nail contact yields a rounded high note.
        soundboard=.70+1.05*np.exp(-((hz-617.)/475.)**2)+.83*np.exp(-((hz-1530)/871)**2)
        stiffness=.000112 if thin else .000233
        period=phase*n*(1.+stiffness*n*n)
        texture=(.69+.35*dynamic) if n>1 else .95
        amp=np.sin(contact*n)*texture*soundboard/n**(.81 if thin else .70)
        dur=decay/(1+.185*(n-1))
        gain=.14 if thin else .42
        blend=(1.-gain)+gain*np.exp(-t/.040)
        signal+=amp*blend*np.sin(period+.059*n)*np.exp(-t/dur)
    signal/=np.max(abs(signal))+.0001
    pat=noise(t,1570,6840)
    if thin:
        signal+=.044*pat*np.exp(-t/.0045)
        signal+=.104*np.sin(phase)*np.exp(-t/decay)
    else:
        signal+=.082*pat*np.exp(-t/.008)
        signal+=.17*np.sin(phase)*np.exp(-t/decay)
        # Brief rasp between string and fret on hard strokes only.
        signal+=.049*dynamic*noise(t,540,3083)*np.sin(phase*2.0)*np.exp(-t/.034)
    return signal*(1.-np.exp(-t/(.00135 if thin else .00082)))
for idx,e in enumerate(voices.strokes):
    if 15.80<e.t<19.4:continue
    if e.kind=='bass':
        root=register(e.t,False)
        long=e.t>11.4
        decay=(.35 if long else .156)+.042*e.strength
        # Strummed notes occupy a narrow band of stereo space.
        for j,course in enumerate(e.courses):
            f=root*[1.,1.997,2.996,3.991][course]
            envelope=decay*[1.0,.63,.51,.44][course]
            pan=-.196+.056*course
            note=string(f,envelope,e.strength,False)
            v=.335*[1.,.71,.47,.31][course]*(e.strength**.91)
            layer(tracks['bass'],e.t+.018*j,note,v,pan)
    else:
        f=register(e.t,True)
        if e.courses[0]==2:
            # Pair mates are short, tucked quietly behind the initial note.
            if f>500.:f=f*.5
        v=e.strength*(.383 if e.t<8.49 else .345)
        if e.t>=19.40:v*=.48
        decay=.184 if e.courses[0]==3 else .118
        layer(tracks['thin'],e.t,string(f,decay,e.strength,True),v,.185)
for k in ('bass','thin'):
    room(tracks[k],.082 if k=='bass' else .052,.067 if k=='bass' else .031)
# The burst has a diffuse field and a group of short, wooden impacts.
rain=tracks['rain']
t=time(5.42)
weather=np.interp(t,[0.,1.31,2.73,3.24,4.18,4.91,5.10,5.24,5.42],[0,.06,.19,.74,1.,1.,.41,.039,0])
for c in (0,1):
    rain[:len(t),c]+=(.84*noise(t,590,3850)+.314*noise(t,2580,9726))*.032*weather
for at,x,w,_ in wet:
    t=time(.104)
    center=(-.752+1.38*np.clip((at-3.17)/1.948,0,1))*.82
    pan=.76*np.tanh((x-center)*3.)
    f=rng.uniform(718,2150)
    attack=(1.-np.exp(-t/.00056))
    ping=np.sin(2*pi*f*t*(1+.073*(1.-np.exp(-t/.009))))*np.exp(-t/.009)
    pat=noise(t,930,5895)*np.exp(-t/.0065)
    tick=(.75*ping+.48*pat)*attack
    layer(rain,at,tick,.214*w,pan)
for k in range(190):
    at=rng.uniform(1.98,5.12)
    t=time(.040)
    pat=noise(t,1670,6640)*np.exp(-t/.0047)
    layer(rain,at,pat,.038*np.clip((at-1.9)*.7,0.,1.),rng.uniform(-.8,.8))
room(rain,.073,.106)
# Preserve the two water impacts in the leaf ending.
_,water=read('../held-rain/work/wet.wav')
start=round(15.86*sr)
end=round(19.53*sr)
rain[start:end]+=water[start:end]
# Reserve headroom before mixing. Both versions use the same original level.
def limit(signal,ceiling=.86):
    t=np.arange(len(signal))
    block=240
    peak=np.max(abs(signal.reshape(-1,block,2)),axis=(1,2))
    envelope=np.minimum(1.,ceiling/np.maximum(peak,.00001))
    envelope=gaussian_filter1d(minimum_filter1d(envelope,11),1.7)
    return signal*np.interp(t,np.arange(len(peak))*block,envelope)[:,None]
base=.77*original
added=tracks['bass']+tracks['thin']+rain
def pcm(path,x):
    write('work/'+path+'.wav',sr,x.astype('f4'))
pcm('mix',limit(base+added))
pcm('fx',limit(1.88*added))
pcm('dry',base)
pcm('add',added)
for name,x in tracks.items():pcm(name,x)
for a,b in [(1.2,3.2),(3.2,5.1),(5.1,7.32),(7.32,11.4),(11.4,12.77),(12.77,13.81),(13.81,15.74)]:
    span=slice(round(a*sr),round(b*sr))
    def db(x):
        return round(20*np.log10(np.linalg.norm(x[span])/np.linalg.norm(base[span])+1.e-6),1)
    print(a,*(db(x) for x in tracks.values()))

