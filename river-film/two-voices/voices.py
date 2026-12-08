"""Two voices share one instrument. A stroke may set several courses in
motion. Their contact clocks are used for articulation and for the sound."""
from dataclasses import dataclass
from math import exp,sin
import numpy as np
from performance import step
from functools import lru_cache
@dataclass
class Stroke:
    t:float
    kind:str
    strength:float
    courses:tuple
    spread:float
strokes=[]
def bass(t,p=1.,reverse=False,count=3):
    ids=tuple(range(count))
    if reverse:ids=ids[::-1]
    strokes.append(Stroke(t,'bass',p,ids,.018))
def thin(t,p=.81,course=3):
    strokes.append(Stroke(t,'thin',p,(course,),0.))
def pair(t,p=.87,gap=.119):
    thin(t,p)
    thin(t+gap,p*.65,2)
# Two accented rakes on the two syllables of 嘈嘈. The subdivisions
# compress as the rain grows and stop at the entrance of the quiet string.
for t,p,d,n in [
    (.162,.76,0,2),(.50,.86,0,3),(.843,.58,1,2),(1.189,.85,1,3),(1.535,.50,0,2),
    (1.864,1.,0,3),(2.04,.53,1,2),(2.21,.68,0,2),
    (2.548,1.,1,3),(2.721,.55,0,2),(2.889,.66,1,2),(3.058,.53,0,2),
    (3.229,.97,0,3),(3.40,.64,1,2),(3.571,.91,0,3),(3.741,.64,1,2),
    (3.912,1.,0,4),(4.082,.56,1,2),(4.168,.37,0,2),(4.257,.75,0,3),(4.43,.68,1,3),
    (4.594,1.,0,4),(4.769,.52,1,2),(4.854,.35,0,2)]:
    bass(t,p,d,n)
pair(5.105,.81,.172)
pair(5.884,.99,.095)
pair(6.436,.88,.121)
thin(6.793,.44)
pair(7.322,.76,.158)
pair(8.002,.70,.17)
thin(8.685,.59,2)
thin(9.366,.37)
thin(10.047,.48,2)
pair(10.73,.48,.12)
# First the bass gesture returns, answered by the two small notes.
# At 错杂弹 each treble answer enters before the bass envelope can decay.
bass(11.413,.96);bass(11.755,.48,True,2)
bass(12.095,.91,True);thin(12.361,.45)
pair(12.773,.97,.117);thin(13.113,.47,2)
pair(13.450,.93,.102)
bass(13.817,.66,False,2);thin(13.952,.68)
bass(14.139,1.,False,2);pair(14.229,.90,.103)
bass(14.484,.74,True,2);thin(14.571,.88)
thin(14.741,.65,2);bass(14.818,.89,True,2)
thin(14.914,.91);bass(15.101,.80,False,2)
pair(15.190,.86,.097)
bass(15.50,.99,False,3);thin(15.633,.81)
thin(15.844,.47,2)
for t,k in [(16.016,3),(16.862,2),(17.551,0),(18.25,3),(18.914,3),(19.592,0),(20.267,2),(20.952,3),(21.636,3)]:
    thin(t,.64,k)
contacts=[]
for stroke in strokes:
    for j,i in enumerate(stroke.courses):
        contacts.append((stroke.t+stroke.spread*j,i,stroke.kind,stroke.strength*(1. if j==0 else .72 if j==1 else .57)))
def focus(s):
    return step(4.89,5.18,s)*(1.-step(11.23,11.38,s))
def storm(s):
    return (.18+.82*step(.28,4.30,s))*(1.-step(4.76,5.103,s))
@lru_cache(maxsize=20)
def activation(s):
    excursion=np.zeros(4)
    glint=np.zeros(4)
    elapsed=np.ones(4)*3.
    for t,i,kind,power in contacts:
        dt=s-t
        if 0<=dt<.9:
            decay=.247 if kind=='bass' else .164
            # The visible vibration is bounded to under 1 mm at a pluck.
            excursion[i]+=power*(.0039 if kind=='bass' else .0026)*sin(dt*(58.+5*i))*exp(-dt*8.4)
            glint[i]+=power*exp(-dt/decay)
            elapsed[i]=min(dt,elapsed[i])
        elif -.06<dt<0:
            excursion[i]-=.0029*power*step(-.06,0.,dt)
    return np.clip(excursion,-.004,.004),np.minimum(glint,1.15),elapsed
def motion(s):
    broad=0.;power=0.;hand=np.zeros(5)
    tap=0.;depth=0.
    mixed=step(11.2,11.46,s)
    for stroke in strokes:
        age=s-stroke.t
        if age<-.15 or age>.36:continue
        weight=stroke.strength
        if stroke.kind=='bass':
            direction=1 if stroke.courses[-1]>stroke.courses[0] else -1
            load=step(-.132,-.041,age)*(1.-step(-.027,.025,age))
            strike=step(-.010,.090,age)*(1.-step(.085,.252,age))
            arc=weight*(.52+.153*len(stroke.courses))
            broad+=direction*arc*(strike-.69*load)
            power+=arc*strike
            digit=0 if mixed>.5 or direction<0 else 1
            hand[digit]+=arc*(.19*load-.47*strike)
            hand[2]-=.32*arc*strike*(1.-mixed)
            hand[3]-=.23*arc*strike*(1.-mixed)
        else:
            release=step(-.021,.034,age)*(1.-step(.040,.138,age))
            load=step(-.077,-.024,age)*(1.-step(-.016,.025,age))
            digit=1 if stroke.courses[0]==3 else 2
            hand[digit]+=weight*(.18*load-.51*release)
            tap+=weight*(release-.45*load)
            depth+=weight*load
    return broad,power,hand,tap,depth
