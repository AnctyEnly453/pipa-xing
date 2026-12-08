"""New passage: bowed pitch envelope, stopped courses, impacts and falling water."""
from scipy.io.wavfile import read,write
from scipy.ndimage import gaussian_filter1d,minimum_filter1d
import numpy as np
from timbre import time,noise,register,string,layer,room,rng
from movement import START,END,score
sr,studio=read('work/source.wav')
sr,prior=read('../two-voices/work/mix.wav')
sr,tail=read('../two-voices/work/add.wav')
offset=len(prior)
# Sample delay of the source used for the previous shot, measured by correlation.
base=np.roll(studio,162,axis=0)*.755
board=np.zeros_like(base[offset:])
air=board.copy()
def insert(track,stamp,wave,amount,pan=0.):
    layer(track,stamp-START,wave,amount,pan)
def effect(stamp,x,v,pan=0.):
    insert(air,stamp,x,v,pan)
def ease(x):
    u=np.clip(x,0.,1.)
    return u*u*(3.-2.*u)
for stamp,course,p,d,kind in score:
    bright=kind in ('glide','catch') or (kind=='run' and course>0)
    f=register(stamp,bright)
    if kind in ('burst','sweep'):
        root=register(113.98 if kind=='burst' else 126.8,False)
        f=root*[1.,1.498,1.997,2.996][course]
        bright=course>1
    if kind=='run' and f>550:f*=.5
    v={'glide':.365,'catch':.424,'burst':.305,'run':.281,'settle':.28,'sweep':.277}[kind]
    y=string(f,d,p,bright,kind)
    if kind=='catch':
        t=np.arange(len(y))/sr
        y+=.071*noise(t,690,4280)*np.exp(-t/.073)*np.sin(2*np.pi*f*t)
        if stamp>94 and stamp<99:y*=1.-.81*ease((t-.067)/.031)
    insert(board,stamp,y,v*p,-.19+.095*course)
room(board,.066,.051)
clock=np.arange(len(board))/sr+START
board*= (1.-ease((clock-99.548)/.017)+ease((clock-112.)/.20))[:,None]

# Two rising graces, the second turning back down just as the bird banks.
for stamp,length,pitch,up,v,pan in [(91.09,.145,1336,520,.053,-.52),(91.275,.221,1548,648,.042,-.32),
                                   (91.941,.293,1270,571,.052,.23)]:
    t=time(length)
    pos=t/length
    freq=pitch+up*np.sin(np.pi*pos*.92)+55*np.sin(10*pos)
    phase=2*np.pi*np.cumsum(freq)/sr
    effect(stamp,(np.sin(phase)+.17*np.sin(2*phase))*np.sin(np.pi*pos)**1.23,v,pan)

# Gurgles shorten as the channel freezes.
def bubble(at,level,pan):
    x=time(.071)
    freq=rng.uniform(420,1760)
    sweep=2*np.pi*freq*(x+.00125*(1.-np.exp(-x/.008)))
    effect(at,np.sin(sweep)*np.exp(-x/.011)*(1.-np.exp(-x/.0006)),level,pan)
for pan in (-.62,.62):
    t=time(3.39)
    g=ease(t/.22)*(1.-ease((t-1.39)/1.82))
    y=noise(t,630,4800)*(.65+.12*np.sin(15*t))+noise(t,175,620)*.43
    effect(92.48,y*g,.023,pan)
for j in range(143):
    dt=rng.uniform(0,2.89)
    bubble(92.59+dt,.045*(1-dt/3.3),rng.uniform(-.61,.61))
for stamp,v in [(94.298,.112),(95.004,.073),(95.41,.063),(96.351,.070),(97.35,.041)]:
    for dt,w in [(0,1.),(.028,.39),(.103,.26)]:
        t=time(.15)
        effect(stamp+dt,noise(t,860,7900)*np.exp(-t/.009)+.64*np.sin(2*np.pi*(605*t-400*t*t))*np.exp(-t/.051),w*v)
# Palm lands. Then the additional tracks leave space for the studio vocal.
t=time(.119)
effect(99.554,(noise(t,280,1370)*.46+.75*np.sin(2*np.pi*162*t))*np.exp(-t/.017),.088)
# The vessel resonates faintly in sympathy, then fractures.
t=time(1.2)
effect(112.385,(np.sin(t*2*np.pi*1253)+.46*np.sin(t*2*np.pi*2084))*np.exp(-t/.23),.036,-.24)
t=time(.19)
effect(113.966,(noise(t,550,8270)+.7*noise(t,110,380))*np.exp(-t/.018),.215)
for j in range(59):
    at=113.967+(rng.random()**2)*1.47
    t=time(.39)
    f=rng.uniform(909,5917)
    metallic=np.sin(2*np.pi*t*f)+.46*np.sin(2*np.pi*t*f*1.327)
    effect(at,metallic*np.exp(-t/rng.uniform(.018,.075)),.074*np.exp(-(at-113.96)*.93),rng.uniform(-.8,.8))
for pan in [-.71,.71]:
    t=time(2.84)
    env=(1.-np.exp(-t/.064))*np.exp(-t/.92)
    splash=.49*noise(t,186,850)+noise(t,921,5890)*(.73+.18*np.sin(t*19.1))
    effect(114.037,splash*env,.057,pan)
for j in range(367):
    dt=rng.uniform(.21,2.71)
    bubble(114.03+dt,rng.uniform(.016,.059)*(1.-dt*.203),rng.uniform(-.84,.84))

# Each hoof shares the leg plant clock with the spray simulation.
for stride in range(10):
    for k,phase in enumerate([0,.12,.44,.56]):
        at=116.814+(.682*(stride+phase))
        t=time(.34)
        f=[89,118,98,137][k]
        body=np.sin(2*np.pi*f*(t+.008*(1.-np.exp(-t/.013))))*np.exp(-t/.064)
        knock=(np.sin(2*np.pi*379*t)+.56*np.sin(2*np.pi*616*t))*.63*np.exp(-t/.025)
        clack=.64*noise(t,540,3077)*np.exp(-t/.014)+.24*noise(t,1110,5479)*np.exp(-t/.053)
        v=[.207,.116,.164,.099][k]
        v*=1.-.62*ease((at-118.71)/.25)*(1.-ease((at-120.57)/.27))
        v*=1.-ease((at-122.76)/.77)
        effect(at,(body+knock+clack)*(1.-np.exp(-t/.0009)),v,[-.21,.15,-.44,.27][k])
# Nail rasp travels from the bottom to the top course in one pass.
t=time(.171)
effect(126.774,noise(t,1210,7111)*ease(t/.009)*(1.-ease((t-.056)/.061)),.049,-.05)
# The threads release in a succession of increasingly sparse, dry snaps.
for pan in [-.53,.53]:
    t=time(.51)
    wave=.73*noise(t,1054,6987)+.37*noise(t,244,980)
    teeth=.38+.62*np.sin(2*np.pi*(41*t-19*t*t))**2
    env=ease(t/.008)*(1.-ease((t-.17)/.27))
    effect(129.408,wave*env*teeth,.090,pan)
for j,dt in enumerate(np.sort(rng.random(54)**1.27)*.42):
    t=time(.043)
    effect(129.410+dt,noise(t,700,5237)*np.exp(-t/.0047),.101*(1.-dt*1.47),rng.uniform(-.75,.75))
room(air,.084,.037)
# Quiet, irregular laps beneath the reflected light. No further plucked notes.
for at in [134.67,137.23,139.32,142.09]:
    t=time(1.83)
    effect(at,(noise(t,185,624)+.37*noise(t,858,2977))*np.sin(np.pi*t/1.83)**2,.009,rng.uniform(-.65,.65))
accent=1.-.23*ease((clock-113.75)/.15)*(1.-ease((clock-114.67)/.57))-.26*ease((clock-126.48)/.21)*(1.-ease((clock-127.71)/1.00))
added=(board+air)*accent[:,None]

def limit(signal,ceiling=.89):
    block=240
    blocks=np.pad(signal,((0,(-len(signal))%block),(0,0))).reshape(-1,block,2)
    peak=np.max(np.abs(blocks),axis=(1,2))
    envelope=np.minimum(1.,ceiling/np.maximum(peak,.00001))
    envelope=gaussian_filter1d(minimum_filter1d(envelope,11),1.7)
    return signal*np.interp(np.arange(len(signal)),np.arange(len(peak))*block,envelope)[:,None]
def pcm(path,y):
    write('work/'+path+'.wav',sr,y.astype('f4'))
mixed=limit(base+np.concatenate((tail,added)))
# Keep the approved mix through its final decay, then join the aligned studio source.
ramp=int(.094*sr)
f=ease(np.arange(ramp)/ramp)[:,None]
mixed[:offset-ramp]=prior[:-ramp]
mixed[offset-ramp:offset]=prior[-ramp:]*(1-f)+mixed[offset-ramp:offset]*f
ramp=int(.22*sr)
mixed[-ramp:]*=ease(np.arange(ramp)[::-1]/ramp)[:,None]
pcm('combined',mixed)
clip=mixed[offset:].copy()
clip[:576]*=np.linspace(0,1,576)[:,None]
pcm('mix',clip)
pcm('add',added)
pcm('fx',limit(1.54*added))
for a,b in [(90.1,92.4),(92.58,95.6),(95.7,99.56),(100,111.8),(113.96,114.9),(116.8,118.9),(119,120.72),(126.77,127.4),(129.41,129.85),(135,144)]:
    ids=slice(round(sr*(a-START)),round(sr*(b-START)))
    ratio=np.sqrt(np.mean(added[ids]**2)/np.mean(base[offset:][ids]**2))
    print(a,round(20*np.log10(max(1.e-9,ratio)),1))
