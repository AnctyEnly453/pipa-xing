"""Performance in song time. Attacks also drive the sound mix."""
from functools import lru_cache
from math import sin,exp
import numpy as np
from embrace import digit,angles,spread,indexTip,leftTip
from recital import build,blink,curve
from performance import turn,tilt,step,bell
START=5386/60
END=8678/60

# (time, string, dynamic, note length, articulation)
score=[]
def pluck(t,i,p,length,kind):
    score.append((t,i,p,length,kind))
for t,p,d in [(90.199,.9,.45),(90.632,.48,.24),(90.911,.84,.39),
              (91.567,.70,.31),(91.966,.96,.52)]:
    pluck(t,2,p,d,'glide')
for t,p,d in [(92.587,.72,.43),(93.279,.86,.27),(93.781,.6,.26),(94.298,.8,.21),
              (95.004,.52,.16),(95.66,.89,.27),(96.351,.84,.19),(96.777,.42,.10),
              (97.35,.66,.12),(98.041,.74,.11),(98.453,.35,.06),(99.068,.69,.39)]:
    pluck(t,2,p,d,'catch')
for j in range(4):pluck(113.965+j*.015,j,1.06-.1*j,.45,'burst')
# A galloping figure in groups with short spaces for the wrist to turn.
beats=[116.814,117.477,118.015,118.679,119.363,120.050,120.732,121.409,122.122,122.618]
for n,t in enumerate(beats):
    offset=[0,.167,.257,.346] if n<7 else [0,.09,.172,.25,.338]
    for j,dt in enumerate(offset):
        pluck(t+dt,[0,2,2,2,3][j],[1,.59,.69,.83,.50][j],.16,'run')
pluck(123.288,0,.77,.44,'settle')
for j in range(4):pluck(126.777+.021*j,j,[1.18,.91,.88,.97][j],1.12,'sweep')
posture=curve([
[START,1.14,.163,.072,.482,.28],[90.71,1.32,.23,.103,.42,.298],
[92.19,1.06,.13,.065,.398,.295],[95.31,1.38,.26,.092,.448,.29],
[96.57,1.45,.34,.156,.522,.274],[97.34,1.31,.284,.135,.467,.292],
[99.64,1.41,.37,.154,.438,.28],[101.18,1.37,.34,.146,.431,.279],
[102.78,1.32,.269,.095,.419,.288],[104.17,1.08,.123,.068,.441,.287],
[105.36,1.075,.134,.07,.448,.289],[107.13,1.32,.30,.115,.462,.279],
[110.8,1.38,.311,.12,.48,.277],[113.70,1.19,.19,.065,.375,.311],
[114.19,1.49,.395,.18,.514,.263],[115.92,1.26,.239,.093,.441,.293],
[118.28,1.45,.338,.14,.52,.27],[119.81,1.18,.192,.081,.386,.30],
[121.75,1.38,.316,.139,.478,.28],[123.56,1.48,.367,.148,.505,.276],
[125.52,1.23,.18,.07,.382,.302],[126.69,1.15,.134,.049,.339,.315],
[127.11,1.47,.381,.18,.528,.264],[127.96,1.39,.314,.135,.47,.282],
[131.27,1.41,.332,.126,.461,.283],[133.43,1.23,.236,.089,.435,.28],
[136.55,1.16,.168,.077,.432,.28],[140.14,1.26,.236,.092,.443,.28],
[145,1.29,.24,.098,.456,.28]])
neck=curve([[START,.142],[90.21,.188],[91.12,.238],[92.35,.153],[95.30,.196],
            [96.34,.184],[97.30,.161],[98.26,.173],[99.75,.156],[103.39,.127],
            [110,.138],[114,.198],[116.74,.25],[118.44,.208],[119.32,.13],
            [120.12,.144],[120.51,.236],[122.48,.187],[123.6,.152],[145,.148]])
def window(t,a,b,c,d):
    return step(a,b,t)*(1.-step(c,d,t))
@lru_cache(maxsize=12)
def playing(t):
    bend=0.
    taps=np.zeros(5)
    shakes=np.zeros(4)
    light=np.zeros(4)
    age=np.full(4,4.)
    for k,(stamp,course,p,d,kind) in enumerate(score):
        u=t-stamp
        if u<-.13 or u>3.:continue
        if kind=='glide':
            bend+=.013*p*window(u,-.02,.24,.26,.48)
        if kind=='catch':
            bend+=.009*p*window(u,-.013,.091,.113,.251)
        finger=(0 if course==0 else 1+(k%3)) if kind=='run' else 1
        taps[finger]+=p*(window(u,-.022,.031,.046,.146)-.44*window(u,-.087,-.027,-.025,.012))
        if u>=0:
            env=p*exp(-u/(d*.81))
            if kind=='catch':env*=1.-step(99.53,99.57,t)
            shakes[course]+=.003*env*sin((54+course*4)*u)
            light[course]+=env
            age[course]=min(age[course],u)
    return bend,taps,shakes,np.minimum(1.15,light),age
# trajectory of the index tip, relative to the soundboard. The hand arrests
# the final short note, rises clear, then hangs in the air before returning.
right=curve([
[START,-.003,-.102,.027,.52],[90.15,.008,-.09,.026,.53],[95,.007,-.089,.027,.47],
[98.85,.006,-.131,.026,.52],[99.31,-.003,-.113,.052,.31],
[99.57,.030,-.092,.023,.20],[100.69,.030,-.092,.023,.20],
[102.60,.011,-.073,.086,.25],[107.46,.010,-.088,.075,.32],
[111.80,-.02,-.115,.030,.56],[113.66,-.072,-.051,.06,.36],
[113.91,-.056,-.073,.033,.43],[114.08,.078,-.148,.047,.76],
[115.53,-.019,-.09,.033,.46],[116.73,.01,-.103,.026,.39],
[122.78,.012,-.093,.026,.41],[123.30,-.023,-.107,.025,.55],
[124.31,-.040,-.09,.063,.42],[126.46,-.091,.012,.079,.20],
[126.71,-.058,-.015,.034,.30],[126.777,-.023,-.046,.025,.42],
[126.84,.024,-.084,.027,.60],[127.06,.093,-.173,.065,.85],
[128.14,.071,-.186,.047,.74],[131.72,.04,-.166,.04,.64],
[134.46,-.032,-.179,.038,.63],[145,-.046,-.161,.041,.54]])
@lru_cache(maxsize=12)
def frame(n):
    t=n/60.
    bend,taps,*_=playing(t)
    damp=window(t,99.31,99.57,100.67,102.16)
    final=window(t,124.11,126.23,127.10,128.68)
    pose=posture(t)
    nod=sum(bell(v+.11,.155,t) for v in beats)
    pose[2]+=.031*nod
    pose[3]+=.016*nod
    digits=[]
    for hand in (0,1):
        digits.append(np.eye(4))
        for k in range(5):
            curl=angles[hand][k]
            if hand:
                curl+=.06*sin(3.9*t+1.52*k)+bend*6
            else:
                curl-=.60*min(1.,taps[k])*(1.-final)
                curl-=damp*.52*(k>0)+.12*(k==0)
                curl+=final*(.15 if k>1 else -.19)
            mats,_=digit(hand,k,curl,spread[k]*(1.-.61*damp))
            digits.extend(mats)
    x,y,z,roll=right(t)
    rot=tilt(roll+.061*nod)@turn(-.033)
    tip=np.array([x+.005*min(1.,sum(taps))+.018*nod,y-.016*nod,z])
    lr=tilt(-2.77+bend*7.)@turn(.08)
    left=np.array([.005+bend,neck(t)[0],.023])
    contacts=[(tip-rot@indexTip,rot),(left-lr@leftTip,lr)]
    rig=build(t,pose,contacts,offset=np.array([.106,pose[4],.172]))
    return rig,np.asarray(digits,'f4').transpose(0,2,1).tobytes()
def eyes(t):
    lifted=window(t,103.36,103.62,105.11,105.37)+window(t,133.25,133.62,136.37,137.07)
    shut=window(t,105.55,105.91,106.26,106.72)*.86
    breath=window(t,102.64,104.04,104.61,105.98)
    blinked=blink(t,[90.64,96.72,100.77,103.18,111.22,119.31,124.65,126.96,132.54,136.32])
    return ((-.0021*lifted,-.0036+.004*lifted,.38-.18*lifted,max(shut,blinked)),
            (.24+.36*breath,.10+.23*breath,.27,.06))
