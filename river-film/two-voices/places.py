from models import Mesh
from landing import lamp,prism,add
from player import skiff
from math import sin,cos,pi
import numpy as np
red=(.58,.092,.039)
ebony=(.168,.063,.029)
gold=(.90,.567,.21)
ink=(.134,.18,.246)
glow=(1.,.625,.194)
terra=(.46,.25,.106)
def box(m,p,s,c,tag=232):prism(m,p,s,c,tag)
def lantern(m,x,y,z,lit=True):
    m.ellipsoid((x,y,z),(.118,.167,.117),glow if lit else red,234 if lit else 232,9)
    m.tube([(x,y+.46,z),(x,y+.151,z)],.008,ebony,232,5)
    for s in [-1,1]:
        m.tube([(x,y+.137*s,z),(x,y+.181*s,z)],.061,ebony,232,8)
    m.tube([(x,y-.172,z),(x+.018,y-.33,z)],[.013,.006],red,232,4)
def pavilion(m,x,y,z,w,d,h,detail=True):
    # Swept tiled eaves, hooked gable finials and a stack of bracketwork.
    box(m,(x,y+.15,z),(w,.30,d),(.39,.30,.24))
    box(m,(x,y+h*.45,z),(w*.82,h*.75,d*.59),ebony)
    bays=5 if w>5 else 3
    for i,u in enumerate(np.linspace(-.43,.43,bays+1)):
        px=x+u*w
        m.tube([(px,y+.18,z+d*.38),(px,y+h*.79,z+d*.38)],.052*w/5,red,232,7)
        box(m,(px,y+h*.81,z+d*.4),(.33,.125,.24),red)
        if i<bays:
            mid=px+w*.44/bays
            box(m,(mid,y+h*.48,z+d*.304),(w*.59/bays,h*.42,.018),(.843,.38,.081),233)
            if detail and i%2==0:lantern(m,px,y+h*.622,z+d*.45)
    for side in [-1,1]:
        def roof(u,t):
            return (x+w*u*(.36+.27*t),y+h*(.797+.398*(1.-t)**1.5+.159*abs(u)**5*(.3+.7*t)),z+side*t*d*.66)
        m.grid([[roof(u,t) for t in np.linspace(.0,1.,10)] for u in np.linspace(-1,1,23)],ink,231)
        m.tube([roof(u,.998) for u in np.linspace(-1,1,23)],.050,terra,232,5)
        for u in [-1,1]:
            m.tube([roof(u,t) for t in np.linspace(.0,1.,10)],.043,ink,231,6)
    for s in [-1,1]:
        m.tube([(x+s*w*.31,y+h*1.19,z),(x+s*w*.383,y+h*1.24,z),(x+s*w*.41,y+h*1.38,z)],[.07,.079,.009],ink,231)
def city():
    m=Mesh()
    r=np.random.default_rng(2991)
    for j,z in enumerate([-43,-30,-20,-12]):
        x=-37.
        while x<36:
            w=r.uniform(4,8.6);h=r.uniform(2.1,4.1)
            y=.02
            for layer in range(r.choice([1,1,2,2,3])):
                pavilion(m,x,y,z+sin(x)*1.2,w*(1-layer*.12),4.6,h,False)
                y+=h*.94
            x+=w*1.09
    for x in [-14,-6,6,14]:pavilion(m,x,0.,-4.1,6.3,4,3.35)
    for i in range(5):pavilion(m,0,i*2.16,-16.,5.8-i*.75,5.7-i*.68,2.39)
    for z in [-2,2.7,7.6]:
        m.tube([(x,3.09+.018*x*x,z) for x in np.linspace(-8,8,22)],.009,ebony,232,4)
        for x in np.arange(-7,7,.95):lantern(m,x,2.73+.018*x*x,z)
    return m
def salon():
    m=Mesh()
    box(m,(0,.245,-.11),(14,.32,7),ebony,235)
    for x in np.arange(-7,7.1,.79):
        box(m,(x,1.85,-2.3),(.76,3.1,.04),(.505,.235,.073),233)
        box(m,(x+.38,1.88,-2.2),(.06,3.1,.10),red)
    for x in [-4.64,-2.63,2.63,4.64]:
        for z in [-1.86,.45]:
            m.tube([(x,.39,z),(x,3.38,z)],.107,red,232,18)
            for y in [.51,.56,.94,3.06]:m.tube([(x,y,z),(x,y+.017,z)],.109,gold,232)
    for i in range(13):
        x=(i-6)*.63
        lantern(m,x,2.52+.16*cos(i*2.1),-1.41)
    for s in [-1,1]:
        m.grid([[(s*(.328+.82*u+.624*sin(v*pi*.671)),3.55-v*3.05,-.42+.047*cos(22*u)) for u in np.linspace(0,1,36)] for v in np.linspace(0,1,37)],red,236)
    return m
def gate():
    m=Mesh()
    for s in [-1,1]:
        tag=237 if s<0 else 238
        box(m,(s*.91,1.95,-.15),(1.815,3.9,.14),red,tag)
        for x in np.linspace(.21,1.66,6):
            for y in np.linspace(.33,3.6,8):
                m.ellipsoid((x*s,y,-.072),(.027,.027,.012),gold,tag,4)
        px=.315*s
        m.ellipsoid((px,1.49,-.015),(.102,.126,.077),terra,tag,12)
        m.tube([(px+.12*cos(t),1.356+.121*sin(t),.082) for t in np.linspace(0,2*pi,35)],.014,gold,tag)
        box(m,(s*3.8,1.84,-.19),(3.92,3.68,.38),(.489,.293,.192))
        lantern(m,s*2.13,2.21,.33)
    box(m,(0,.035,.015),(5,.069,.79),(.43,.31,.247))
    return m
def bamboo():
    m=Mesh()
    r=np.random.default_rng(909)
    for x,z in [(-2.95,1.2),(3.41,.21),(-4.73,-1.73),(2.21,-3.91)]:
        for k in range(13):
            base=np.array([x+r.uniform(-.8,.8),.0,z+r.uniform(-.54,.55)])
            direction=np.array([r.uniform(-.147,.158),1.,r.uniform(-.11,.1)])
            c=(.267,.386,.193)
            for i in range(11):
                p=base+direction*.445*i
                m.tube([p,p+.034*direction,p+.434*direction,p+.443*direction],[.041,.026,.027,.037],c,239,6)
                if i<2 or r.random()<.62:continue
                sign=r.choice([-1,1])
                d=np.array([sign*r.uniform(.38,.74),r.uniform(.17,.48),r.uniform(-.17,.17)])
                m.tube([p,p+d*.5+[0,.07,0],p+d],[.009,.006,.001],c,239,4)
                for j in range(6):
                    at=p+d*r.uniform(.36,1.)
                    v=np.array([r.uniform(-.18,.23)+sign*.15,r.uniform(-.39,.115),r.uniform(-.15,.15)])
                    m.grid([[at+t*v+[w*.024*sin(pi*t),.054*sin(pi*t),0] for w in [-1,1]] for t in np.linspace(.01,.999,5)],c,239)
    return m
def cottage():
    m=Mesh()
    pavilion(m,0,.02,-1.8,4.,3.0,2.17)
    for i in range(3):
        box(m,(0,.1+i*.092,-.04-i*.32),(2.15,.16,.35),(.43,.372,.29))
    return m
def merchant():
    m=Mesh()
    a=skiff().array()
    a=a[(a[:,1]<.51) | ((a[:,0]>1.02)|(a[:,0]<-3.7))].copy()
    a[:,0]+=1.01
    a[:,9]=240
    m.chunks.append(a)
    m.tube([(-.31,.379,0),(-.42,5.24,0)],[.063,.024],ebony,240,9)
    # Ribbed fan sail, halyards and lashed tea chests.
    def point(t,u):
        return (-1.82+.61*t+u*(2.77-.60*t),1.58+t*(2.15+u*1.51)+u*.092,.22*sin(pi*u)+.043*sin(8*pi*t))
    m.grid([[point(t,u) for u in np.linspace(0,1,20)] for t in np.linspace(0,1,44)],(.87,.606,.302),241)
    for t in np.linspace(0,1,9):
        m.tube([point(t,u) for u in np.linspace(0,1,13)],.018,ebony,240)
        m.tube([point(t,0),(-2.52,.57,.17)],.006,terra,240,4)
    for j in range(8):
        x=.34+(j%3)*.47
        y=.66+.376*(j//3)
        box(m,(x,y,.06),(.453,.364,.603),(.44,.25,.109),242)
        for dy in [-.10,.099]:box(m,(x,y+dy,.06),(.458,.027,.605),ebony,240)
        box(m,(x,y,.366),(.102,.13,.006),(.71,.244,.10),243)
    from extras import guest
    add(m,guest(True),(-1.71,.889,0),tag=246)
    return m
def flotilla():
    m=Mesh()
    b=skiff().array();b=b[::1]
    for x,z,k in [(-10,-5,.82),(11,-4,.91),(-14,-17,.78),(8.3,-19,.76),(-4.3,-24,.79),(17,-27,.89)]:
        small=b.copy()
        small[:,:3]=small[:,:3]*k+[x,0,z]
        m.chunks.append(small)
    return m
