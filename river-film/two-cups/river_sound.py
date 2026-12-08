"""Foley: silk, folded paper, two passing hulls and porcelain on wood."""
import numpy as np
from scipy.io.wavfile import read,write
from scipy.ndimage import minimum_filter1d,gaussian_filter1d
from timbre import time,noise,room,layer,rng
from currents import START,END
sr,track=read('work/source.wav')
offset=(11592-9989)*800
original=track[offset:]
close=np.zeros_like(original)
water=np.zeros_like(close)
roomtone=np.zeros_like(close)
pi=np.pi
def add(at,sig,level,pan=.0,dest=close):
    layer(dest,at-START,sig,level,pan)
def smooth(v):
    v=np.clip(v,0,1)
    return v*v*(3-2*v)
def textile(at,d,v,pan=.0,paper=False):
    t=time(d)
    if paper:
        shape=np.sin(pi*t/d)**1.75*(.45+.55*np.cos(t*31.)**2)
        y=noise(t,714,3520)*.51+noise(t,2071,8382)*.61
    else:
        shape=np.sin(pi*t/d)**1.39*(.63+.37*np.sin(t*29.)**2)
        y=noise(t,467,1847)*.47+noise(t,1186,5782)*.65
    add(at,y*shape,v,pan)
def porcelain(at,v,pan):
    t=time(.7)
    sig=noise(t,310,4090)*.64*np.exp(-t/.008)
    for f,a,d in [(1190,.56,.083),(1876,.70,.114),(3121,.24,.044),(4234,.091,.032)]:
        sig+=a*np.sin(2*pi*t*f)*np.exp(-t/d)
    add(at,sig,v,pan)
def knock(at,v,pan=.0):
    t=time(.26)
    y=np.sin(2*pi*(181*t+.73*(1.-np.exp(-t/.021))))*np.exp(-t/.055)
    y+=.41*noise(t,284,1664)*np.exp(-t/.021)
    add(at,y,v,pan)
def creak(at,d,v,pan):
    t=time(d)
    pitch=167.+31*np.sin(5.7*t)-42*t/d+5*np.sin(t*53.)
    phase=np.cumsum(pitch)*2*pi/sr
    sig=(np.sin(phase)+.51*np.sin(phase*2.04)+.22*np.sin(phase*4.18))*(.55+.45*np.cos(t*18.))
    add(at,sig*np.sin(pi*t/d)**1.52,v,pan,roomtone)
def tiny(at,v,pan):
    t=time(.067)
    f=rng.uniform(443,1231)
    sig=np.sin(2*pi*f*(t+.00151*(1.-np.exp(-t/.013))))*np.exp(-t/.014)*(1.-np.exp(-t/.0006))
    add(at,sig,v,pan,water)
def tide(at,d,v,pan):
    t=time(d)
    env=np.sin(pi*t/d)**1.83*(.84+.16*np.sin(t*23.)**2)
    y=.58*noise(t,162,592)+.44*noise(t,687,3347)+.22*noise(t,1832,4835)
    add(at,env*y,v,pan,water)
    for j in range(31):
        dt=rng.uniform(.3,.86)*d
        tiny(at+dt,v*rng.uniform(.65,1.38),pan)
# Silk folds back; the same texture carries us across to her tying his belt.
textile(193.65,1.471,.035,-.26)
textile(195.47,.726,.028,-.20)
textile(197.04,.421,.019,.10)
for at,d in [(198.95,.47),(199.62,.36),(200.81,.31)]:textile(at,d,.033)
# Paper and the chest have a drier spectrum than the soft cloth.
knock(200.68,.063,.44)
textile(201.23,.482,.041,.46,True)
textile(202.339,.31,.058,.25,True)
textile(203.18,.411,.048,.14,True)
textile(204.14,.403,.044,-.1,True)
knock(205.52,.087,.37)
creak(205.85,1.37,.043,.18)
for at,d,v,p in [(205.57,1.95,.031,-.46),(206.68,2.174,.068,-.24),(207.33,2.33,.052,.41),
                 (208.77,1.63,.048,.63),(209.5,1.26,.017,-.33),
                 (213.471,2.38,.023,-.69),(214.64,2.26,.031,-.23),(215.57,2.85,.032,.58),
                 (217.23,1.97,.012,.66),(218.88,1.49,.009,.44),
                 (226.72,2.76,.013,-.54),(229.42,2.68,.010,.44),
                 (232.29,2.591,.015,-.42),(234.34,2.66,.017,.44),(239.97,3.71,.014,-.42)]:
    tide(at,d,v,p)
creak(209.22,.63,.016,.49)
# Friction under the foot of a cup, with two small porcelain contacts at the ends.
porcelain(211.887,.061,-.11)
t=time(1.99)
rub=(.57*noise(t,613,2148)+.34*noise(t,205,487))*(.77+.23*np.sin(t*38)**2)
add(211.906,rub*np.sin(pi*t/1.99)**1.18,.026)
porcelain(214.05,.071,.26)
creak(214.31,.51,.026,-.38)
creak(216.37,.631,.015,.56)
textile(218.21,.54,.021,-.13)
# In the garden the air softens; there is only a very light movement of the shawl.
textile(222.02,.483,.018,-.45)
textile(224.29,.471,.018,-.29)
textile(225.84,.307,.03)
textile(227.017,.662,.019)
textile(230.46,.781,.013)
textile(232.34,.461,.015)
textile(235.48,.753,.018,.3)
knock(236.8,.059,.17)
room(close,.038,.059)
room(water,.073,.066)
fx=close+water+roomtone
def limit(x):
    n=240
    block=np.pad(x,((0,(-len(x))%n),(0,0))).reshape(-1,n,2)
    peak=np.max(np.abs(block),axis=(1,2))
    gain=gaussian_filter1d(minimum_filter1d(np.minimum(1.,.88/np.maximum(peak,.0001)),11),1.7)
    return x*np.interp(np.arange(len(x)),np.arange(len(gain))*n,gain)[:,None]
assert len(fx)==3034*800
_,before=read('../unspoken/work/extended.wav')
_,earlier=read('../unspoken/work/add.wav')
ramp=13200
opening=track[offset-ramp:offset]*.755+earlier[-ramp:]
alltracks=limit(np.concatenate((opening,original*.755+fx))).astype('f4')
k=smooth(np.linspace(0,1,ramp)*2.)[:,None]
before[-ramp:]=before[-ramp:]*(1-k)+alltracks[:ramp]*k
mix=alltracks[ramp:].copy()
write('work/rawmix.wav',sr,mix)
mix[-3264:]*=np.linspace(1,0,3264)[:,None]
write('work/extended.wav',sr,np.concatenate((before,mix)))
mix[:816]*=np.linspace(0,1,816)[:,None]
write('work/mix.wav',sr,mix)
write('work/add.wav',sr,fx)
print(len(fx),np.max(abs(mix)))
