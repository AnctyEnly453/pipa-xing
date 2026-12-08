"""The four movements of the hand, the stopped phrase and the final stroke."""
import numpy as np
from math import sin
from performance import turn,tilt,transform,step,bell,chain
from glance import curve
A=np.array
# The first gesture runs up the neck; the two strokes of the right hand
# cross the strings in opposite directions at 64.29 and 64.65.
necking=curve([[62.6,.146,.0],[62.96,.197,.003],[63.30,.237,.011],
               [63.67,.163,-.008],[63.95,.153,.007],[64.06,.154,.001],[65.22,.178,.0]])
def flourish(t):
    stroke=step(64.17,64.40,t)-1.36*step(64.55,64.77,t)+.36*step(64.83,65.08,t)
    h,x=necking(np.clip(t,62.6,65.22))
    return [(A([-.130+.086*stroke,-.088-.057*stroke,.070+.013*abs(stroke)]),tilt(.56+.33*stroke)@turn(-.07)),
            (A([.108+x,h,.068]),tilt(-2.59+x*11)@turn(-.06))]
def quiet(t):
    out=step(100.03,101.12,t)
    returning=step(108.76,111.73,t)
    air=.066*out-.052*returning
    return [(A([-.143-.021*out+.031*returning,-.068+.048*out,.069+air]),tilt(.54-.39*out+.37*returning)),
            (A([.108,.108-.06*step(99.2,100.34,t),.067]),tilt(-2.52))]
def finish(t):
    wait=step(124.83,126.27,t)
    # Pick passes across all four strings on the sung 画.
    slash=step(126.69,126.94,t)
    recoil=step(127.19,128.43,t)
    return [(A([-.118-.061*wait+.204*slash-.043*recoil,-.064+.118*wait-.172*slash,.068+.021*wait+.028*recoil]),tilt(.46-.23*wait+.70*slash-.21*recoil)),
            (A([.104,.138+.014*wait,.064]),tilt(-2.55))]
# t, head yaw and pitch, body pitch, roll and height of the instrument
phrases=curve([
[98.2,1.32,.29,.12,.48,.27],[99.34,1.40,.37,.15,.42,.28],
[100.15,1.42,.36,.138,.40,.29],[101.62,1.33,.32,.109,.42,.28],
[102.38,1.32,.297,.101,.43,.28],[103.38,1.16,.176,.059,.45,.28],
[104.62,.996,.092,.042,.46,.28],[105.62,1.005,.123,.054,.46,.28],
[108.82,1.25,.24,.101,.45,.27],[111.74,1.41,.33,.122,.427,.27],
[122.55,1.30,.225,.12,.52,.278],[124.73,1.41,.35,.144,.54,.29],
[126.56,1.24,.214,.069,.352,.304],[126.85,1.21,.175,.045,.35,.30],
[127.17,1.47,.373,.171,.528,.263],[127.63,1.39,.31,.13,.506,.273],
[129.79,1.32,.283,.107,.51,.27]])
def build(t,angles,contacts,pelvis=None,offset=None,bodyYaw=1.27,cant=0.):
    yaw,nod,pitch,roll,py=angles
    if pelvis is None:pelvis=A([.01,.73+.018*sin(t*1.39),.005])
    body=turn(bodyYaw)@tilt(pitch)
    head=turn(yaw)@tilt(nod)
    neck=pelvis+body@A([-.021,.492,0])
    pivot=A([-.026,.067,0.])
    neck+=(turn(yaw)@tilt(pitch)-head)@pivot
    orient=turn(-.06)@tilt(roll)
    root=pelvis+(A([.12,py,.195]) if offset is None else offset)
    bones=[transform(body,pelvis),transform(head,neck),transform(orient*.248,root)]
    for j,(at,rot) in enumerate(contacts):
        shoulder=pelvis+body@A([-.008,.405,.133*(1 if j==0 else -1)])
        if isinstance(at, tuple):
            wrist=pelvis+A(at);hand=rot
        else:
            wrist=root+orient@at;hand=orient@rot
        pole=A([-.59,-1.24,-.31]) if j==0 else A([.59,-1.24,-.29])
        upper,lower,_=chain(shoulder,wrist,pole,.243,.234,A([0,0,1.]))
        bones.extend([upper,lower,transform(hand,wrist)])
    return np.asarray(bones,'f4')
def performance(t,scene):
    if scene=='flourish':
        return build(t,(1.33,.32,.108,.49,.277),flourish(t))
    return build(t,phrases(t),quiet(t) if scene in ('silence','hover','release') else finish(t))
def blink(t,clocks):
    return sum(step(c-.068,c,t)*(1.-step(c+.034,c+.197,t)) for c in clocks)
def eyes(t,name):
    if name in ('silence','release','hover'):
        glance=step(102.65,102.81,t)*(1-step(105.03,105.39,t))
        pull=bell(104.54,1.54,t)
        return ((-.0024*glance,-.0037+.0040*glance,.45-.292*glance,blink(t,[99.85,102.29,105.23,109.03])),
                (.46+.43*pull,.35*pull,.59*bell(105.6,.86,t),.45*pull))
    return ((-.0012,-.0028,.31,blink(t,[62.16,66.41,124.54,126.99,136.4])),(.37,.08,.27,0.))
