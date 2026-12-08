"""A wet maple leaf just above the water beside the moored boat.
The drop detaches from the central lobe; the wet instrument stays out of the rain."""
import numpy as np
from math import pi,sin,cos
from models import Mesh
from performance import step
A=np.array
tip=A([-1.42,.214,5.84])
radius=.00465
FALL=16.016
LAND=17.551
ECHO=18.914
second=tip+[.064,-.214,-.019]
def breeze(t):
    return A([.0013*sin(t*1.71),.0016*cos(1.02*t)+.00046*sin(t*5.7),0.])
def drop(t):
    u=step(15.25,FALL,t)
    center=tip+breeze(min(t,FALL))+A([.00005,-.0056-.0021*u,0.])
    age=max(0.,(t-FALL)/(LAND-FALL))
    center[1]-=(center[1]-.0023)*age*age
    center[0]+=.0041*age
    return center
pool=drop(LAND)
pool[1]=0.
def leaf():
    m=Mesh()
    forward=A([.826,-.563,.037])
    side=A([.52,.792,.311])
    stem=tip-.103*forward
    for i in range(-3,4):
        theta=i*.71
        ax=forward*cos(theta)+side*sin(theta)
        az=-forward*sin(theta)+side*cos(theta)
        length=[.103,.084,.067,.038][abs(i)]
        def line(u,v):
            tooth=1.-.25*((u*13)%1)
            r=.183*length*(.57+.51*sin(pi*u))*(1.-u)**.72*tooth
            return stem+ax*length*u+az*v*r+A([0,0,.0067*sin(pi*u)-v*v*.0028*sin(pi*u)])
        for j,u in enumerate([.293,.481,.62,.737,.851,.899]):
            v=.43*np.cos(j+i*2)
            site=line(u,v)
            r=(.00038+.00081*(.51+.49*np.sin(j*16+i))) * (1.-.44*u)
            m.ellipsoid(site+[0,0,r*.44],(r,r*.86,r*.815),(.5,.7,.8),375,7)
        m.grid([[line(u,v) for v in np.linspace(-1.,1.,7)] for u in np.linspace(.001,.999,105)],(.62,.07,.024),370)
        m.tube([line(u,0)+[0,0,.00009] for u in np.linspace(0.,.989,22)],np.linspace(.00034,.000085,22),(.92,.365,.16),372,5)
        for n in range(10):
            u=n*.075+.09
            for s in (-1,1):
                m.tube([line(u+h*.073,h*s)+[0,0,.00007] for h in [0,.29,.62,.92]],[.00013,.000082,.000055,.000009],(.91,.30,.095),372,4)
    m.tube([stem,stem+[-.043,.022,-.009],stem+[-.073,.056,-.004],stem+[-.29,.13,-.058],stem+[-.85,.43,-.22]],[.0013,.0011,.0037,.0051,.0106],(.32,.075,.029),372)
    return m
def hanging():
    m=Mesh();m.ellipsoid((0,0,0),(1,1,1),(.75,.89,.93),371,40)
    return m
def crowns():
    m=Mesh()
    for tag in (373,374):
        a=np.linspace(0,2*pi,242)
        m.grid([[(cos(x),h,sin(x)) for x in a] for h in np.linspace(0,1,14)],(.8,.88,1.),tag)
    return m
rng=np.random.default_rng(106)
scatter=rng.random((62,4))
streaks=rng.random((1090,5))
def rain(t):
    g=streaks
    # Always outside the cabin, on its far side.
    x=np.mod(g[:,0]*9.-t*.76,9.)-4.5
    y=np.mod(g[:,1]*4.-t*(2.53+g[:,4]),4.)
    z=-1.9-g[:,2]*4.5
    return np.column_stack([x,y,z,.021+g[:,3]*.034,np.full(len(g),3.),g[:,3]])
def spray(t):
    result=[]
    if ECHO-.62<t<ECHO:
        dt=(t-(ECHO-.62))/.62
        p=second+A([.0016*(1.-dt),.036*(1.-dt*dt)+.001,0.])
        result.append([*p,.0031,0.,0.])
    for i,at in enumerate((LAND,ECHO)):
        scale=.66 if i else 1.
        center=second if i else pool
        dt=t-at
        if 0<dt<1.02:
            g=scatter
            time=(dt-.18*g[:,3])*.14
            a=2*pi*g[:,0]
            r=(.005+.24*time*(.5+.82*g[:,2]))*scale
            h=(.24+.53*g[:,1])*time-4.90*time*time
            for j in np.flatnonzero((time>0)&(h>0)):
                pos=center+[cos(a[j])*r[j],h[j]*scale,sin(a[j])*r[j]]
                result.append([*pos,(.00025+.0009*g[j,3]**3)*scale,0.,0.])
            u=(dt-.41)*.14
            h=.46*u-4.91*u*u
            if u>0 and h>0:result.append([*(center+[0,h,0]),.00155,0.,0.])
    return np.array(result) if result else None
