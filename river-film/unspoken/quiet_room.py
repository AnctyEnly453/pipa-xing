"""Foley for the interrupted greeting and the passer-by outside the door."""
import numpy as np
from scipy.io.wavfile import read,write
from scipy.ndimage import gaussian_filter1d,minimum_filter1d
from timbre import time,noise,rng,layer,room
from table_scene import START,END
sr,studio=read('work/source.wav')
tables=np.zeros_like(studio)
outside=np.zeros_like(studio)
close=np.zeros_like(studio)
pi=np.pi
def add(when,x,v,pan=0.,track=close):
    layer(track,when-START,x,v,pan)
def rub(at,length,level,pan=0.):
    t=time(length)
    shape=np.sin(pi*t/length)**1.31
    sound=(.59*noise(t,487,1893)+.65*noise(t,1591,6291))*(.85+.13*np.cos(t*37.))
    add(at,sound*shape,level,pan)
def tap(at,v,f=263,pan=0.):
    t=time(.14)
    sound=np.sin(2*pi*f*t)*np.exp(-t/.031)+.62*noise(t,679,3297)*np.exp(-t/.013)
    add(at,sound,v,pan)
def glass(at,v,pan,ring=.108):
    t=time(.81)
    sound=np.zeros_like(t)
    for a,f in zip([1,.71,.34,.22],[1127,1636,2541,3982]):
        sound+=a*np.sin(2*pi*f*t)*np.exp(-t/(ring*1358/f))
    add(at,sound+.51*noise(t,820,7724)*np.exp(-t/.008),v,pan,tables)
# The tables stay occupied. A few isolated claps and cup contacts remain
# behind the scene, without a synchronized round of applause on her entrance.
for start in [166.52,169.78,173.54,177.13]:
    for j in range(38):
        t=time(.13)
        y=noise(t,820,3851)*np.exp(-t/.013)+.35*noise(t,310,720)*np.exp(-t/.024)
        add(start+rng.uniform(.01,1.27),y,.011+rng.random()*.009,rng.uniform(-.73,.73),tables)
for at,v,pan in [(166.62,.036,-.6),(167.07,.025,.54),(169.9,.023,-.4),(171.925,.051,.53),(172.66,.042,.36),
                 (173.398,.050,.23),(173.765,.049,.18),(176.78,.023,-.41),(178.48,.019,.51)]:
    glass(at,v,pan,.036 if at==173.765 else .12)
# The chair shifts, and the second sleeve cuts across the interrupted inhalation.
tap(167.13,.072,193,.19)
rub(167.03,.39,.039,.28)
rub(167.77,.276,.023,.19)
for at,v in [(167.72,.069),(168.04,.091),(168.32,.095)]:tap(at,v,165,.44)
rub(168.03,.427,.073,.30)
rub(168.254,.342,.047,-.20)
rub(168.74,.294,.031,-.24)
rub(170.07,.591,.032,-.23)
rub(171.57,.38,.033,-.04)
for at in (174.26,174.96,175.84,176.52,177.13):rub(at,.512,.022,-.20)
for pan in [-.42,.42]:
    t=time(3.43)
    wind=(.57*noise(t,448,2087)+.42*noise(t,206,717))*np.sin(pi*t/3.43)**.68
    add(179.31,wind,.015,pan,outside)
rub(180.54,.62,.023)
glass(181.18,.022,-.15)
for j,at in enumerate([182.86,183.18,183.52,183.84,184.17,184.48]):
    tap(at,.096*np.exp(-j*.23),158+j*7,-.43)
rub(185.93,.59,.018)
# Behind a paper door, the footfalls peak at the moment the silhouette passes,
# while the first and last are low and distant.
for stride in range(9):
    for k,off in enumerate([.0,.113,.327,.416]):
        at=187.41+.651*stride+off
        t=time(.32)
        dist=at-190.371
        power=1./(1.+.83*dist**2)
        pan=.77*np.tanh(dist*1.01)
        thud=np.sin(2*pi*(100+11*k)*(t+.010*(1.-np.exp(-t/.013))))*np.exp(-t/.065)
        rim=(np.sin(2*pi*347*t)+.48*np.sin(2*pi*571*t))*np.exp(-t/.029)
        click=noise(t,478,1233+1800*power)*np.exp(-t/.012)
        add(at,(thud+.72*rim+.59*click)*(1.-np.exp(-t/.0018)),[.217,.141,.188,.095][k]*power,pan,outside)
tap(189.597,.079,287,-.22)
rub(189.28,.33,.022)
rub(192.04,.54,.023)
room(tables,.111,.14)
room(outside,.085,.109)
room(close,.034,.034)
fx=close+outside+tables
def limit(x):
    block=240
    y=np.pad(x,((0,(-len(x))%block),(0,0)))
    peak=np.max(np.abs(y.reshape(-1,block,2)),axis=(1,2))
    v=gaussian_filter1d(minimum_filter1d(np.minimum(1.,.875/np.maximum(peak,.0001)),11),1.7)
    return x*np.interp(np.arange(len(x)),np.arange(len(peak))*block,v)[:,None]
mixed=limit(studio*.755+fx).astype('f4')
assert len(mixed)==round((END-START)*sr)
mixed[-6473:]*=np.linspace(1,0,6473)[:,None]
_,prior=read('../capital-days/work/rawmix.wav')
n=(9989-8678)*800
combined=np.concatenate((prior[:n],mixed))
k=np.linspace(0,1,1632)[:,None]
combined[n:n+len(k)]=k*mixed[:len(k)]+(1.-k)*prior[n:n+len(k)]
combined[:576]*=np.linspace(0,1,576)[:,None]
write('work/extended.wav',sr,combined)
mixed[:576]*=np.linspace(0,1,576)[:,None]
write('work/mix.wav',sr,mixed)
write('work/add.wav',sr,fx)
