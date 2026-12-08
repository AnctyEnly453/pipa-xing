"""Synchronized foley and music. The picture's actions supply all contact times."""
import numpy as np
from scipy.io.wavfile import read,write
from scipy.ndimage import gaussian_filter1d,minimum_filter1d
from timbre import time,layer,room,string,register,noise,rng
from blocking_days import START,END,lessonHits,finishHits,take,strikes
pi=np.pi
sr,studio=read('work/source.wav')
air=np.zeros_like(studio)
stage=np.zeros_like(studio)
def fx(at,wave,level,pan=0.,track=None):
    layer(air if track is None else track,at-START,wave,level,pan)
def rustle(at,d,v,pan=0):
    t=time(d)
    rub=noise(t,1050,6122)*.83+.41*noise(t,335,1050)
    env=np.sin(pi*t/d)**1.4*(.66+.34*np.sin(t*74.)**2)
    fx(at,rub*env,v,pan)
def wood(at,v,frequency=465,pan=0):
    t=time(.186)
    tap=noise(t,780,3810)*.59*np.exp(-t/.011)
    tap+=np.sin(2*pi*frequency*t)*np.exp(-t/.025)+.61*np.sin(2*pi*frequency*1.78*t)*np.exp(-t/.014)
    fx(at,tap,v,pan)
def pluck(at,v,d=.22,bright=True):
    f=register(at,bright)
    fx(at,string(f,d,.8,bright),v,.14,track=stage)
def ring(at,v,cut=1.,pan=0.):
    t=time(.8)
    y=0.
    for f,a in [(1175,.53),(1649,1.),(2423,.45),(3394,.31),(4560,.14)]:
        y=y+np.sin(2*pi*f*t)*a*np.exp(-t/(.146*cut*(1900/f)**.61))
    fx(at,y+.48*noise(t,1850,7511)*np.exp(-t/.004),v,pan)
# Pick nestles against the strings, then the soft drag of a sleeve.
rustle(146.19,.33,.023)
pluck(146.52,.098,.08)
rustle(147.79,.57,.015)
rustle(148.61,.36,.015)
# Hooped wheel rolling over the joints in the lane, and quick shoes on stone.
for k in range(28):
    stamp=150.76+.119*k
    q=np.exp(-((stamp-152.25)/.69)**2)
    wood(stamp,.056*q,116+62*rng.random(),np.clip(.32-(stamp-152.1),-.7,.7))
for at in [150.72,150.98,151.23,151.49,151.76,152.02,152.34,152.67,152.93,153.19,153.46,153.74,154.07]:
    wood(at,.062,184)
    rustle(at,.084,.016)
for pan in [-.64,.61]:
    t=time(3.72)
    fx(150.64,noise(t,118,620)*np.sin(pi*t/3.72)**.53,.011,pan)
rustle(154.52,.42,.021)
for at in lessonHits[:2]:wood(at,.151,481,-.29)
for at in lessonHits[2:]:pluck(at,.259)
rustle(158.4,1.18,.044,-.47)
rustle(158.48,.89,.034,.47)
for i,at in enumerate(finishHits):
    pluck(at,.187 if i<7 else .236,.19 if i<7 else .5,i%4!=0)
# Applause begins around the teacher's nod, as individual palms then a wash.
for start,duration,count,level in [(162.92,1.25,123,.054),(166.67,4.31,197,.029)]:
    for k in range(count):
        u=rng.random()
        t=time(.126)
        y=(noise(t,840,5019)+.54*noise(t,315,861))*np.exp(-t/.016)
        fx(start+u*duration,y,level*(1.06-u)**.62,rng.uniform(-.83,.83),track=stage)
wood(162.94,.081,481)
rustle(165.60,.34,.034)
for i,at in enumerate(take):
    rustle(at-.33,.51,.043,(-.45,.46,-.18)[i])
    wood(at,.053,215)
for j,at in enumerate(strikes):
    ring(at,[.081,.095,.104,.107][j],cut=.9 if j<3 else .32)
t=time(.113)
fx(173.765,noise(t,920,7261)*np.exp(-t/.014),.152)
ring(174.064,.052,.49,-.19)
rustle(175.13,.38,.044)
ring(175.452,.077,.55,.15)
# The lip starts to pour at 175.52. Droplets reach the fabric ~0.2 seconds later.
for pan in [-.41,.36]:
    t=time(.576)
    wet=(.77*noise(t,690,4511)+.48*noise(t,239,689))*np.sin(pi*t/.576)**1.19
    fx(175.512,wet,.047,pan)
for j in range(44):
    t=time(.06)
    f=rng.uniform(430,1563)
    drop=np.sin(2*pi*f*(t+2.6*t*t))*np.exp(-t/.013)
    fx(175.63+rng.random()*.55,drop,.046,rng.uniform(-.64,.64))
for t,p in [(176.21,.069),(176.36,.036),(176.44,.021)]:ring(t,p,.61,.33)
room(air,.053,.048)
room(stage,.15,.101)
added=air+stage
def limit(x):
    block=240
    padded=np.pad(x,((0,(-len(x))%block),(0,0)))
    peak=np.max(abs(padded.reshape(-1,block,2)),axis=(1,2))
    gain=gaussian_filter1d(minimum_filter1d(np.minimum(1.,.875/np.maximum(peak,.0001)),11),1.7)
    return x*np.interp(np.arange(len(x)),np.arange(len(peak))*block,gain)[:,None]
mixed=limit(studio*.755+added)
write('work/rawmix.wav',sr,mixed.astype('f4'))
mixed[:800]*=np.linspace(0,1,800)[:,None]
mixed[-8160:]*=np.linspace(1,0,8160)[:,None]
write('work/add.wav',sr,added.astype('f4'))
write('work/mix.wav',sr,mixed.astype('f4'))
assert len(mixed)==round((END-START)*sr)
