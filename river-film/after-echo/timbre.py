"""Synthesize and mix two contrasting plucks, with a shared resonating body."""
from pathlib import Path
from math import pi
import numpy as np
from scipy.signal import sosfilt,butter,fftconvolve
from scipy.ndimage import minimum_filter1d,gaussian_filter1d
from scipy.io.wavfile import read,write
sr=48000
rate,melody=read('../work/other.wav',mmap=True)
rng=np.random.default_rng(692)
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
    if grace=='glide':
        u=np.clip(t/.215,0.,1.)
        pitch=2.**((-1.85+1.85*u*u*(3.-2.*u)+.075*np.sin(33.*t))/12.)
        phase=2*pi*f*np.cumsum(pitch)/sr
    elif grace=='catch':
        pitch=2.**((-.49*np.exp(-t/.045)+.13*np.sin(59.*t))/12.)
        phase=2*pi*f*np.cumsum(pitch)/sr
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
