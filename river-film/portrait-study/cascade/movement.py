import numpy as np
from scipy.interpolate import PchipInterpolator
from math import cos,sin,pi,exp
from models import unit
import json

from cascade.score import OPEN, PLAY, BOAT, END, flow, punch, dynamics
from cascade.gestures import spray,ending
rng=np.random.default_rng(430)
cloud=rng.random((650,6))
mist=rng.random((2600,6))
impact=np.array([-3.50,0.,6.])
dew=np.array([.031,-.58,.104])
PASS=8.68
RETURN=11.413
FALL=16.016
LAND=17.551
ECHO=18.914

def smooth(t):
    t=np.clip(t,0.,1.)
    return t*t*(3-2*t)

def curve(keys):
    data=np.asarray(keys,float)
    itp=PchipInterpolator(data[:,0],data[:,1:],axis=0)
    return lambda t:itp(np.clip(t,data[0,0],data[-1,0]))

last=curve([
 [16.016,-3.25,1.19,7.39,-3.50,1.24,6.,.018],
 [16.75,-3.09,.94,7.63,-3.50,.90,6.,.015],
 [17.31,-3.01,.51,7.93,-3.50,.43,6.,.010],
 [17.555,-2.98,.35,8.05,-3.50,.118,6.,.008],
 [17.94,-2.91,.37,8.28,-3.50,.17,6.,.007],
 [18.53,-2.79,.48,8.84,-3.18,.26,5.93,.006],
 [18.92,-2.31,.79,10.66,-2.70,.40,5.08,.003],
 [19.64,-1.23,1.36,13.52,-1.25,.99,2.0,.002],
 [20.33,-.20,1.62,15.1,-.20,1.26,.30,.002],
 [21.91,1.19,2.07,17.34,.70,1.55,0,.002]
])
def is_instrument(t):
    return t<PASS or RETURN<=t<FALL

def camera(t,stage):
    if stage:
        v=flow(OPEN if t<RETURN else PLAY,t)
        aim=v[:3]
        az,el,roll=np.radians(v[[3,4,6]])
        eye=aim+v[5]*np.array([sin(az)*cos(el),sin(el),cos(az)*cos(el)])
    else:
        if t<FALL:v=flow(BOAT,t)
        elif t<18.53:v=last(t)
        else:v=flow(END,t)
        eye=v[:3]
        aim=v[3:6]
        roll=0.
    ahead=unit(aim-eye)
    r=unit(np.cross(ahead,[0,1,0]))
    u=unit(np.cross(r,ahead))
    return dict(eye=eye,ahead=ahead,rightward=r*cos(roll)+u*sin(roll),
                upward=-r*sin(roll)+u*cos(roll),aperture=v[-1],
                focal=.25/(1.+(.028 if t<16.0 else .042)*punch(t)),focus=float(np.linalg.norm(aim-eye)))

def stream(points,radius,kind,phase=0):
    points=np.asarray(points).reshape(-1,3)
    return np.column_stack((points,np.broadcast_to(radius,len(points)),
                            np.full(len(points),kind),np.broadcast_to(phase,len(points))))

def instrument_particles(t):
    p=[]
    # Larger seeds stay attached in the quiet phrase.
    if t<RETURN:
        # Small deformations follow the string on which the lens rests.
        x=dynamics(t)[0][2]*.68*(1.-smooth((t-7.8)/.55))
        p.append(stream(dew+[x,0,0],.0175*(1.+.012*punch(t)),1))
    g=cloud[:215]
    y=g[:,1]*1.68-.89
    x=(np.floor(g[:,0]*4)-1.5)*.066*(1.-.61*(y+.90)/3.29)
    z=.087-.014*(y+.90)/3.29+.0013
    p.append(stream(np.column_stack((x,y,z)),.0008+.0038*g[:,2]**6,0))
    p.extend(spray(t))
    # Out-of-focus glints float beyond the instrument.
    if t>14.9:
        w=smooth((t-14.90)/1.09)
        pos=np.array([.031-.016*w,-.50+.011*w,.088+.063*w])
        p.append(stream(pos,.004+.027*w,0))
    pos=cloud[:,:3]*[5.,5.,2.7]-[2.5,1.7,2.36]
    pos[:,1]+=.15*np.sin(cloud[:,5]*30+t)
    p.append(stream(pos[:168],(.0018+.006*cloud[:,4]**5)[:168],5,cloud[:168,3]))
    g=cloud[:19]
    p.append(stream(np.column_stack([g[:,0]*4.2-2.1,g[:,1]*6.-2.1+.046*sin(t),g[:,2]*.025-.32]),.036+g[:,5]*.06,4,g[:,3]*56.+.34*t))
    return np.concatenate(p)

def water_particles(t):
    q=cloud[:21]
    x=np.mod(q[:,0]*19+t*.78,19)-9.5
    y=np.mod(q[:,1]*4-t*.39+.23*np.sin(t*1.53+q[:,4]*31),4)+.10
    p=[stream(np.column_stack((x,y,q[:,2]*15-3)),.028+q[:,3]*.065,4,q[:,4]*30+t*2.71)]
    if t<FALL:return p[0]
    p.append(ending(t))
    age=t-LAND
    if age<0:
        y=.056+1.19*(1-((t-FALL)/(LAND-FALL))**1.65)
        p.append(stream(impact+[.021*sin(age*2),y,0],.107,0))
    for k in range(26):
        g=cloud[k]
        loc=impact+np.array([(g[0]-.5)*2.55,0,(g[1]-.5)*1.86])
        dt=t-(LAND+.55*g[3]-.25)
        if dt<0:
            p.append(stream(loc+[dt*.06,-dt*(.68+.46*g[5]),0],.009+g[2]**3*.036,0))
    # A sheet breaks up into ballistic satellites, followed by the recoil jet.
    if 0<age<1.4:
        g=cloud[:112]
        dt=np.maximum(0,age-.058-.085*g[:,5])
        a=g[:,0]*6.283
        r=.092+(.39+.81*g[:,2])*dt
        y=(.68+1.76*g[:,1])*dt-2.52*dt*dt
        keep=y>.015
        pos=impact+np.column_stack([r*np.cos(a),y,r*np.sin(a)])
        p.append(stream(pos[keep],(.004+.018*g[:,3]**3)[keep],0))
        q=age-.42
        if 0<q<.7:p.append(stream(impact+[.018*q,1.26*q-1.89*q*q,0],.034,0))
    echo=np.array([-2.47,0,5.69])
    dt=t-ECHO
    if -.67<dt<0:
        p.append(stream(echo+[0,-dt*2.1,0],.099,0))
    if 0<dt<.8:
        g=cloud[:63]
        a=g[:,3]*6.283
        r=(.25+g[:,2]) * dt
        y=(.70+g[:,1]*1.19)*dt-2.72*dt**2
        pos=echo+np.column_stack([r*np.cos(a),y,r*np.sin(a)])
        p.append(stream(pos[y>0],(.010+.021*g[:,5])[y>0],0))
    return np.concatenate(p)

def raindrops(t):
    g=mist
    x=np.mod(g[:,0]*19-t*1.18,19)-9.5
    y=np.mod(g[:,1]*7.-t*5.13,7.)
    z=g[:,2]*28.-11.
    return stream(np.column_stack((x,y,z)),.045+g[:,4]*.088,3,g[:,3])
