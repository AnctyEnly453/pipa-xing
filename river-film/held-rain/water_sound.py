"""Sound for the hand, the weather outside the cabin, and the two impacts."""
from pathlib import Path
import subprocess
import numpy as np
from scipy.signal import fftconvolve,sosfilt,butter
from scipy.ndimage import minimum_filter1d,gaussian_filter1d
from scipy.io.wavfile import read,write
from accents import HITS
from maple import LAND,ECHO,FALL
sr,original=read('work/original.wav')
source_rate,stem=read('../../work/other.wav')
fx=np.zeros_like(original,dtype=float)
rng=np.random.default_rng(42135)
def clock(length):return np.arange(int(sr*length))/sr
def speck(t,low,high):
    x=sosfilt(butter(2,[low,high],fs=sr,btype='bandpass',output='sos'),rng.normal(size=len(t)))
    return x/(np.std(x)+1e-7)
def mix(where,signal,vol,pan):
    k=int(round(where*sr))
    size=min(len(signal),len(fx)-k)
    if size>0:
        fx[k:k+size]+=signal[:size,None]*vol*np.sqrt([1.-pan,1.+pan])
def partial(at):
    x=stem[round((at+.014)*source_rate):round((at+.181)*source_rate)]
    spec=abs(np.fft.rfft(x*np.hanning(len(x)),32768))
    hz=np.fft.rfftfreq(32768,1/source_rate)
    ok=(hz>206)&(hz<1147)
    return hz[ok][spec[ok].argmax()]
def string(f,soft):
    t=clock(.87)
    # An initial nail click, followed by the body ringing on partials of the music.
    a=2*np.pi*f*(t+.00031*(1-np.exp(-t/.022)))
    x=np.zeros_like(t)
    decay=.13 if soft else .084
    for j,g in enumerate([.68,.54,.39,.212,.092,.057,.131,.084,.051],1):
        x+=g*np.sin(j*a*(1+j*j*.00011))*np.exp(-t*(.91+.21*j)/decay)
    x+=speck(t,1450,5420)*np.exp(-t/.007)*(.049 if soft else .195)
    return x*(1.-np.exp(-t/.0011))
for i,(at,kind,power,start,d,count) in enumerate(HITS):
    if 6.64<at<9.38 or 15.53<at<19.54:continue
    soft=4.56<at<11.39
    f=partial(at)
    if soft and f<330:f*=2.
    mix(at,string(f,soft),(.088 if soft else .111)*power,-.151)
    if count>=3 and power>.85:mix(at+.017,string(f*1.998,True),.034,.08)
def bubble(start,f,end,life,amp,pan,contact=0.):
    t=clock(life*6+.12)
    tau=.023
    phase=2*np.pi*(end*t-(end-f)*tau*(1.-np.exp(-t/tau)))
    ring=(np.sin(phase)+.132*np.sin(phase*1.684)*np.exp(-t/.021))*np.exp(-t/life)
    x=ring+speck(t,1250,5250)*np.exp(-t/.008)*contact
    mix(start,x*(1.-np.exp(-t/.0013)),amp,pan)
# Only at the leaf tip does the soft shower come forward in the mix.
for start,end,level in [(6.48,8.68,.76),(15.48,16.18,.62),(18.41,20.27,.29)]:
    dur=end-start
    t=clock(dur)
    vol=np.sin(np.pi*t/dur)**.83
    for channel in [-.87,.87]:
        mix(start,speck(t,650,6880)*vol,.0082*level,channel)
    for i in range(int(dur*17)):
        at=rng.uniform(start,end)
        f=rng.uniform(1280,2950)
        bubble(at,f,1.24*f,.006,.028*level,rng.uniform(-.7,.7),.36)
# A near, round note at the match from the string to the leaf.
f=partial(6.64)
mix(6.64,string(f,True),.115,.12)
mix(6.64+.015,string(f*2,True),.054,-.15)
# Necking of the drop. The space between separation and impact is left clear.
bubble(FALL+.006,1190,1635,.017,.147,.00,.15)
def splash(start,scale,pan):
    t=clock(.48)
    # Surface contact, then cavity closure and the ringing entrained bubble.
    air=speck(t,340,3450)
    pressure=(1.-np.exp(-t/.001))*np.exp(-t/.023)
    mix(start,air*pressure,.135*scale,pan)
    mix(start,np.sin(2*np.pi*t*(244.-212*t))*np.exp(-t/.044),.235*scale,pan)
    hz=1./np.sqrt(scale)
    bubble(start+.012,681*hz,869*hz,.065,.381*scale,pan,.10)
    bubble(start+.036,1109*hz,1372*hz,.036,.146*scale,pan-.09)
    for i in [-1,1]:
        fine=speck(t,1723,7570)
        flutter=.58+.20*np.sin(t*110)+.17*np.cos(t*75)
        mix(start+.027,fine*(1.-np.exp(-t/.022))*np.exp(-t/.145)*flutter,.053*scale,pan+i*.36)
    for j,dt in enumerate([.068,.137,.224,.288,.382,.511]):
        f=[1737,1281,2311,1912,1155,1507][j]*hz
        bubble(start+dt,f,f*1.16,.012,[.062,.097,.061,.045,.081,.046][j]*scale,pan+.29*np.cos(j*4.),.10)
splash(LAND,1.,-.11)
splash(ECHO,.70,.18)
ir_time=clock(.47)
for j in range(2):
    ir=speck(ir_time,420,5900)*np.exp(-ir_time/.094)
    ir[:1109]=0.
    ir/=np.linalg.norm(ir)
    fx[:,j]+=fftconvolve(fx[:,j],ir)[:len(fx)]*.12
base=.80*original
comb=base+fx
windows=abs(comb).reshape(-1,240,2).max(axis=(1,2))
gain=gaussian_filter1d(minimum_filter1d(np.minimum(1.,.87/np.maximum(windows,.00001)),9),1.4)
mixdown=comb*np.interp(np.arange(len(fx)),np.arange(len(gain))*240,gain)[:,None]
write('work/mix.wav',sr,mixdown.astype('f4'))
write('work/dry.wav',sr,base.astype('f4'))
write('work/wet.wav',sr,fx.astype('f4'))
for a,b in [(0,4.6),(4.6,6.64),(6.64,8.68),(16.016,17.55),(17.551,17.85),(18.914,19.24)]:
    select=slice(round(a*sr),round(b*sr))
    print(a,round(20*np.log10(np.linalg.norm(fx[select])/np.linalg.norm(base[select])),1))
