from anatomy import hands
"""The player in boat and court. The lute and both arms share contact targets."""
import numpy as np
from math import sin, cos, pi
from models import Mesh,pipa,boat
from landing import profile,add
from wardrobe import glove
from performance import turn,tilt,transform,chain,frame_down,step,bell
from scipy.interpolate import PchipInterpolator
A=np.array
rouge=(.633,.073,.054)
madder=(.425,.036,.034)
binding=(.94,.691,.31)
flesh=(.843,.539,.392)
ink=(.061,.036,.028)
def woman():
    m=Mesh()
    profile(m, [(-.30,.08,.35,.232),(-.21,.17,.26,.231),(-.08,.167,.24,.223),(.03,.086,.189,.205),(.087,.006,.138,.157),(.203,-.013,.092,.125),
                (.30,-.007,.121,.145),(.394,-.014,.126,.163),(.471,-.021,.087,.161),(.505,-.019,.061,.067)],rouge,160,74,.013)
    profile(m,[(.226,-.013,.117,.137),(.272,-.011,.120,.145)],madder,160,52,.03)
    for s in [-1,1]:
        m.grid([[(-.079-.53*u,.328-.33*u+.072*sin(8*u+s)+v*.026,.104*s+.228*u+.087*sin(5*u)+.036*v*sin(10*u)) for v in [-1,0,1]] for u in np.linspace(0,1,40)],(.81,.149,.055),162)
    for j in range(2):
        profile(m,[(-.458,.004,.079,.061),(-.434,-.006,.074,.063),(-.339,-.019,.092,.070),(-.228,-.013,.082,.074),(-.11,-.012,.073,.06),(.012,0,.058,.058),(.054,0,.005,.005)],rouge,163+j,42,.066)
        profile(m,[(-.456,.004,.080,.063),(-.448,.002,.081,.062)],binding,163+j,42,.065)
        profile(m,[(-.484,0,.026,.024),(-.467,.002,.038,.032),(-.412,.004,.047,.044)],(.85,.73,.56),163+j,46,.023)
        profile(m,[(-.457,.004,.078,.060),(-.447,.003,.071,.055),(-.411,0,.019,.019)],(.27,.051,.027),163+j,42,.064)
    profile(m,[(.453,-.017,.062,.080),(.495,-.017,.054,.058),(.518,-.017,.049,.048)],(.87,.67,.57),160,64,.004)
    return m
def lute():
    a=pipa().array()
    a[:,9]+=170
    m=Mesh();m.chunks=[a]
    return m
def skiff():
    m=Mesh()
    a=boat().array()
    a=a[a[:,9]<24].copy()
    a[:,0]-=1.01
    m.chunks=[a]
    return m
def visitorBoat():
    a=skiff().array()
    a[:,0]*=-1;a[:,3]*=-1
    a[:,9]+=175
    m=Mesh();m.chunks=[a]
    return m
def veil():
    m=Mesh()
    m.tube([(-1.06,1.782,.399),(-.61,1.95,.40),(.66,1.943,.4)],[.018,.016,.010],(.34,.184,.073),193)
    m.tube([(.72,.42,.41),(.66,1.95,.40)],.013,(.30,.177,.092),193)
    for k in range(2):
        m.grid([[(-.51+.38*k+.41*u,1.936-1.45*v,.40+.019*cos(u*18.)) for u in np.linspace(0,1,53)] for v in np.linspace(0,1,31)],(.47,.062,.037),194+k)
    return m

def rig(t,pulse,phase,solo,mode):
    # Shoulder girdle and head turn independently while finger targets travel on the neck.
    still=(26.4<t<34.9 or 99.9<t<111.7 or 132.5<t<155.6 or 209<t<270 or 282<t<286)
    force=.10 if still else (.88 if 287<t<305 else .68)
    cover=step(40.75,43.22,t)*(1.-step(44.83,46.47,t))
    pause=step(26.36,26.67,t)*(1-step(39.2,41.1,t))
    gaze=bell(49.53,1.22,t)+bell(54.21,1.37,t)+bell(150.54,2.22,t)+bell(275.84,2.6,t)
    yaw=1.12+.091*sin(t*.53)-.36*gaze
    nod=.12+.085*cos(t*1.32)+.018*pulse*force+.082*cover-.16*gaze
    bob=.0 if mode in (5,6,8) else .018*sin(1.39*t)
    pelvis=A([.01,.73+bob,.005])
    rise=step(146.93,149.28,t)*(1.-step(152.6,155.2,t))+.94*step(280.81,282.83,t)*(1.-step(285.19,286.56,t))
    if not solo:pelvis[1]+=.50*rise
    body=turn(yaw)@tilt(.105+.061*sin(t*1.57)+.011*pulse*force)
    head=turn(.93+.157*sin(.72*t)-.28*gaze+.09*pause)@tilt(nod)
    neck=pelvis+body@A([-.021,.492,0])
    roll=.352+.109*sin(t*.97)+.008*pulse*force-.23*cover
    orient=turn(-.12+.12*cos(t*.56))@tilt(roll)
    root=pelvis+A([.125+.038*cover,.265+.225*cover,.214])
    if solo: root=A([.08,1.04,.21])
    instrument=transform(orient*.248,root)
    bones=[transform(body,pelvis),transform(head,neck),instrument]
    contacts=hands(t,root,orient,cover,pause)
    for j,side in enumerate([1,-1]):
        shoulder=pelvis+body@A([-.01,.412,side*.132])
        wrist,handrot=contacts[j]
        pole=A([-.8,-1.2,.69]) if j==0 else A([.8,-1.2,-.15])
        upper,lower,elbow=chain(shoulder,wrist,pole,.243,.234,A([0.,0.,1.]))
        bones.extend([upper,lower,transform(handrot,wrist)])
    return np.array(bones,'f4')
def unitvec(v):
    q=A(v);return q/np.linalg.norm(q)
