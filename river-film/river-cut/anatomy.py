from functools import lru_cache
import numpy as np
from models import Mesh
from math import sin,cos,pi
from performance import step,transform,turn,tilt
from story import hits
from phrasing import tests,release
A=np.array
parts=np.load('assets/anatomy/actor.npz')
joints=parts['joints']
def actor():
    m=Mesh()
    m.chunks=[parts['mesh']]
    return m

notes=[]
for t,w,drum in hits:
    if drum or w<.32 or (notes and t-notes[-1][0]<.107):continue
    notes.append([t,min(1.,w)])
notes=np.array(notes)
def attack(t):
    pos=notes[:,0].searchsorted(t+.009)
    group=notes[max(0,pos-3):pos+1]
    return [(pos-len(group)+j,t-v,w) for j,(v,w) in enumerate(group) if -.09<t-v<.37]
def rest(t):
    return (26.49<t<40.98 or 100.14<t<111.76 or 133<t<155.42 or 209<t<223.6 or 230<t<266.6 or 275.86<t<287.54 or 309.59<t)
def shape(t):
    pulses=np.zeros(5)
    hand=0.
    pattern=[1,0,1,2,1,0,3,1]
    roll=(62.75<t<64.08 or 287.63<t<291.52)
    if not rest(t):
        for idx,dt,w in attack(t):
            finger=pattern[idx%8]
            # Curl to catch the string; release sharply outward and let the tip recoil.
            curl=step(-.072,-.019,dt)-step(-.017,.044,dt)
            free=step(-.017,.051,dt)*(1.-step(.058,.247,dt))
            f=(.51+.49*w)*(curl*.55-free)
            pulses[finger]+=f
            hand+=w*free*(-1 if finger==0 else 1)
        if roll:
            for k in range(5):pulses[k]-=.73*(max(0,cos(t*18.6+k*1.257))**5)
    return pulses,hand

@lru_cache(maxsize=16)
def fingers(index,scene=''):
    t=index/60
    strength,w=shape(t)
    out=[]
    for j in range(2):
        out.append(np.eye(4))
        for i in range(5):
            if j==0:
                total=np.radians([7,48,65,74,69][i])+strength[i]*.79
                drift=.04*strength[i]
            else:
                free=.5+.5*cos(t*8.6+i*2.14)
                total=np.radians([42,37,43,44,49][i])-.27*free**2
                drift=(2-i)*.041
            if scene=='arrival':
                total=np.radians([27,38,43,47,55][i] if j==0 else [29,47,51,46,42][i])
                drift=0.
            elif scene in ('adjust','testNotes','heldBreath'):
                if j==1:
                    total=np.radians([6,81,99,106,109][i])-.28*step(47.05,47.43,t)
                else:
                    total=np.radians([22,60,63,66,66][i])
                    for digit,clock in zip([1,0,1],tests):
                        if i==digit:total-=.99*release(t-clock)
                    total-=.34*step(48.31,48.89,t)
                drift=0.
            elif scene in ('shutOut','leftBehind','silkDance','bride','sail','waiting','winterBoat','awaken','weep','threshold'):
                total=np.radians([9,13,23,27,32][i])+.22*step(55.84,57.13,t)*(scene=='shutOut')
                drift=.037*(i-2)
            if scene in ('smooth','speak','attend','reply') and j==0:
                total=np.radians([18,24,29,30,32][i])
            if scene in ('release','silence','hover'):
                off=step(100.06,101.31,t)*(1.-step(109.20,111.56,t))
                if j==0:total=np.radians([24,44,58,68,74][i])-(.31 if i==1 else .06)*off
                else:total=np.radians([26,41,51,56,55][i])
                drift=0.
            elif scene in ('gather','stroke','sheathe') and j==0:
                total=np.radians([12,74,81,66,71][i])
            elif scene=='flourish':
                if j==1:
                    flex=step(63.04,63.32,t)*(1-step(63.73,64.14,t))
                    total=np.radians([17,39,47,52,55][i]) +.37*flex*(i==1)
                else:
                    total=np.radians([16,50,59,68,70][i])-.83*(release(t-64.29)*(i==1)+release(t-64.65)*(i==0))
            r=np.eye(4)
            for n,pivot in enumerate(joints[j,i,:3]):
                angle=total*[.26,.48,.26][n]
                # Positive flexion bends towards the palm (-Z).
                spread=0.
                if scene and n==0:
                    spread=(1 if j or t>59.67 else -1)*[.39,.29,.01,-.18,-.31][i]
                rot=tilt(spread)@turn(-angle)@tilt(drift)
                m=transform(rot,pivot-rot@pivot)
                r=r@m
                out.append(r)
    return np.array(out,dtype='f4').transpose(0,2,1).tobytes()
def hands(t,root,orient,cover,pause):
    pulses,w=shape(t)
    arm=[]
    # The index rests at the middle course, thumb above it; forearm moves only for a sweep.
    roll=.58+.075*sin(1.41*t)+.12*w
    r=orient@tilt(roll)@turn(-.086)
    pos=root+orient@A([-.132+.011*w,-.048+.012*sin(1.37*t),.087+.012*pause])
    arm.append((pos,r))
    # The left thumb braces the far edge; staggered fingertips reach around from the treble side.
    h=.196+.063*sin(t*.91)+.043*sin(2.08*t)-.084*cover
    h+=.183*np.exp(-((t-46.45)/.82)**2)
    l=orient@tilt(-2.42)@turn(-.081)
    pos=root+orient@A([.109,h-.073,.077])
    arm.append((pos,l))
    return arm
