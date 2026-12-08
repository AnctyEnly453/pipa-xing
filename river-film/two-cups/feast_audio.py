"""Overlapping palms, fabric and cups. Keep the ears with the singer as she moves
through the room, leaving each group behind. No literal spill or crash."""
from annual_actors import START,END,metal
import numpy as np
from scipy.io.wavfile import read,write
from scipy.ndimage import gaussian_filter1d,minimum_filter1d
from timbre import time,noise,rng,layer,room
pi=np.pi
sr,studio=read('work/source.wav')
close=np.zeros_like(studio)
hall=np.zeros_like(studio)
def event(on,y,v,pan=0,near=False):
    layer(close if near else hall,on-START,y,v,pan)
def rustle(stamp,dur,v,pan,near=False):
    t=time(dur)
    wave=noise(t,520,3170)*(.39+.21*np.sin(t*19.)**2)+noise(t,1450,7020)*.54
    z=np.sin(pi*t/dur)**1.6*(.65+.35*np.cos(t*24))
    event(stamp,wave*z,v,pan,near)
def clapping(at,d,n,v,pan):
    # Independent palms arrive in loose trains around the aisle.
    for j in range(n):
        start=at+rng.uniform(.008,d*.37)
        loc=np.clip(pan+.21*rng.normal(),-.85,.85)
        period=rng.uniform(.188,.344)
        for k in range(rng.integers(3,8)):
            dt=start-at+period*k+rng.uniform(-.007,.021)
            if dt>d:break
            t=time(.107)
            slap=.71*noise(t,rng.uniform(600,960),4536)+.49*noise(t,380,853)
            slap*=np.exp(-t/rng.uniform(.009,.021))
            slap+=.36*np.sin(2*pi*rng.uniform(452,583)*t)*np.exp(-t/.018)
            event(at+dt,slap,v*rng.uniform(.68,1.)*(1.-dt/d)**.68,loc)
def chink(at,p,cut,pan):
    t=time(.584)
    s=np.zeros_like(t)
    for a,b in [(1201,.74),(1774,1.),(2695,.52),(4057,.21)]:
        s+=b*np.sin(2*pi*a*t)*np.exp(-t/(cut*.102)*(a/1667)**.66)
    event(at,s+.34*noise(t,1287,6590)*np.exp(-t/.005),p,pan)
# The left and right sides respond separately to the entrance.
clapping(166.54,2.53,29,.042,-.49)
clapping(166.935,3.30,31,.039,.49)
clapping(169.32,2.15,24,.031,.22)
clapping(171.01,1.83,15,.019,-.46)
for stamp,dur,v,pan in [(166.81,.45,.049,-.32),(167.19,.38,.047,.28),(167.91,.57,.034,-.43),(168.96,.53,.084,.36),(169.27,.38,.057,.34),(169.90,.53,.049,-.47)]:
    rustle(stamp,dur,v,pan)
chink(167.961,.035,.73,.32)
chink(170.29,.021,.44,-.41)
for j,stamp in enumerate(metal):
    chink(stamp,[.061,.059,.067,.062][j],1.16 if j<3 else .27,.46-.19*j)
# The last beat is short and dry. The camera keeps following her.
rustle(174.839,.81,.034,-.04,True)
rustle(175.682,.396,.026,-.11,True)
rustle(176.64,.473,.028,.216,True)
# A companion's sleeve brushes hers. Hold off on applause until the new garden.
rustle(177.12,.39,.021,.24,True)
for pan in (-.48,.47):
    t=time(3.69)
    breeze=(.68*noise(t,462,2382)+.41*noise(t,203,494))
    breeze*=np.sin(pi*t/3.69)**1.18
    event(179.02,breeze,.012,pan)
clapping(179.62,2.30,17,.026,.28)
rustle(180.197,.469,.027,-.61)
rustle(181.095,.543,.024,.53)
room(hall,.128,.132)
room(close,.043,.028)
fx=hall+close
def limit(x):
    pad=np.pad(x,((0,(-len(x))%240),(0,0)))
    peak=np.max(np.abs(pad.reshape(-1,240,2)),axis=(1,2))
    gain=gaussian_filter1d(minimum_filter1d(np.minimum(1.,.875/np.maximum(peak,.0001)),11),1.7)
    return x*np.interp(np.arange(len(x)),np.arange(len(peak))*240,gain)[:,None]
mixed=limit(studio*.755+fx).astype('f4')
assert len(mixed)==int(round((END-START)*sr))
mixed[-8064:]*=np.linspace(1,0,8064)[:,None]
_,before=read('../capital-days/work/rawmix.wav')
n=(9989-8678)*800
extended=np.concatenate((before[:n],mixed))
# Crossfade just the end of the earlier room's reverberation on the same sample clock.
u=np.linspace(0,1,1632)[:,None]
extended[n:n+len(u)]=u*mixed[:len(u)]+(1-u)*before[n:n+len(u)]
extended[:576]*=np.linspace(0,1,576)[:,None]
write('work/extended.wav',sr,extended)
mixed[:576]*=np.linspace(0,1,576)[:,None]
write('work/add.wav',sr,fx)
write('work/mix.wav',sr,mixed)
print(len(mixed),len(extended))
