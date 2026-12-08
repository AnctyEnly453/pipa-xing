"""Swept hair, long side locks and a chased plum-blossom comb. Local X is forward."""
import numpy as np
from scipy.interpolate import CubicSpline
from math import sin,cos,pi
from models import Mesh,unit
gold=(.96,.62,.22)
pearl=(.98,.935,.80)
jade=(.11,.66,.59)
rose=(.81,.125,.154)
def lock(m,keys,width,depth,axis,seed):
    keys=np.array(keys)
    t=np.linspace(0,1,26)
    mid=CubicSpline(np.linspace(0,1,len(keys)),keys)(t)
    direction=np.gradient(mid,axis=0)
    direction/=np.linalg.norm(direction,axis=1,keepdims=True)
    across=[]
    n=np.array(axis,float)
    for tangent in direction:
        n=unit(n-tangent*np.dot(n,tangent))
        across.append(n)
    across=np.asarray(across)
    normal=np.cross(direction,across)
    u=np.linspace(-pi,pi,11)
    size=.004+(.27+.73*np.sin(pi*t)**.47)*(1.-t**5)
    q=mid[:,None,:]+size[:,None,None]*(across[:,None,:]*np.cos(u)[None,:,None]*width+normal[:,None,:]*np.sin(u)[None,:,None]*depth)
    # Material coordinates follow a strand around the lock.
    col=np.broadcast_to(np.array([u*width,np.zeros_like(u)+seed,np.zeros_like(u)]).T,(len(t),len(u),3)).copy()
    col[:,:,2]=t[:,None]
    m.grid(q,col,169)
def flower(m,center,radius,base,facing,phase=0):
    normal=unit(facing);ax=unit(np.cross(normal,[0,1,0]));ay=np.cross(normal,ax)
    for angle in np.arange(5)*2*pi/5+phase:
        along=ax*cos(angle)+ay*sin(angle)
        side=ay*cos(angle)-ax*sin(angle)
        angles=np.linspace(0,2*pi,17)
        middle=center+along*radius*.55
        outline=middle+radius*(along[None,:]*np.cos(angles)[:,None]*.48+side[None,:]*np.sin(angles)[:,None]*.35+normal[None,:]*(.22+.12*np.cos(angles))[:,None])
        cup=[middle*(1-t)+outline*t+normal*radius*.075*t*t for t in [.01,.45,.85,1.]]
        m.grid(cup,base,167)
        m.tube(outline,.00045,gold,167,4)
    for i in range(6):
        a=2.4*i;pt=center+normal*.004+(ax*sin(a)+ay*cos(a))*.002
        m.ellipsoid(pt,(.0012,)*3,gold,167,4)
def ornaments(m):
    root=np.array([.012,.215,.084])
    for k in range(7):
        tip=root+[-.069-.029*sin(k),.018+.010*k,.032+.013*cos(k)]
        branch=root+[-.038,.004+.006*k,.028]
        m.tube([root,branch,tip],[.0016,.0011,.0006],gold,167,6)
        m.ellipsoid(tip,(.0024,.0034,.0028),pearl,167,6)
        leaf=branch+[-.012,.02,.008]
        m.tube([branch,branch*.52+leaf*.48,leaf],[.0008,.004,.0003],gold if k%2 else jade,167,6)
    for i,(offset,r,c) in enumerate([([.003,.005,.014],.014,pearl),([-.015,.024,.020],.012,rose),([-.026,.002,.027],.008,jade),([.022,-.003,.012],.007,pearl),([-.034,.038,.023],.006,pearl)]):
        flower(m,root+offset,r,c,[.66,.3,1.],i)
    for i in range(3):
        top=root+[-.043-i*.011,.024+i*.003,.029+i*.003]
        length=[.091,.124,.063][i]
        m.tube([root,top],.00065,gold,167,6)
        m.tube([top,top-[0,length,0]],.00065,gold,310+i,6)
        for j in range(4):
            pivot=top-[0,length-j*.014,0]
            m.ellipsoid(pivot,(.0019,.0031,.0019),pearl,310+i,5)
        m.ellipsoid(top-[0,length+.008,0],(.0027,.006,.0027),jade if i==1 else rose,310+i,7)
    for s in [-1,1]:
        kind=313+int(s>0)
        root=np.array([-.010,.102,.068*s])
        m.ellipsoid(root,(.0035,)*3,gold,167,6)
        m.tube([root,root+[0,-.025,.002*s],root+[.002,-.050,.002*s]],.0008,gold,kind,5)
        for k in [1,2,3]:
            m.ellipsoid(root+[.001,-.012*k,.002*s],(.0018,.0027,.0018),pearl,kind,6)
        m.ellipsoid(root+[.002,-.052,.002*s],(.0038,.007,.0036),pearl,kind,8)
def styled():
    m=Mesh()
    # Main volume at the back of the head and two softly folded coils.
    for center,scale in [((-.055,.167,0),(.079,.107,.080)),((-.026,.211,0),(.084,.061,.072)),((-.086,.248,.021),(.057,.058,.056)),((-.122,.216,-.011),(.045,.047,.059))]:
        m.ellipsoid(center,scale,(0,.1,.5),169,24)
    for s in [-1,1]:
        for i in range(12):
            u=i/11
            lock(m,[(.056-.077*u,.215+.053*u,-.020),
                    (.072-.050*u,.201+.060*u,s*.021-.009),
                    (.056-.039*u,.181+.058*u-.011*s+.007*sin(i*1.3),s*(.060+.009*u)),
                    (.001-.036*u,.158+.057*u,s*(.080+.009*sin(u*pi))),
                    (-.082,.19+.053*u,s*.072),(-.106,.252,s*.027)],
                    .016,.008,[0,1,0],sin(i)*.81)
        for i in range(4):
            u=i/3
            lock(m,[(.043-.02*u,.206,.05*s),(.038-.021*u,.159,.066*s),
                    (.024-.028*u,.10,.068*s),(.021-.033*u,.073,.072*s),(-.042-.037*u,-.005-u*.095,.105*s)],
                    .0036,.0021,[0,0,1],u)
        # The few loose locks that break the outlined silhouette.
        for i in range(5):
            u=(i+1)/6
            # Sweep free of the forehead before curving inward at the cheek.
            path=[(.071,.215,-.017),(.080,.187+u*.018,s*.008-.009),
                  (.071+.004*cos(i),.165+.037*u,s*(.030+.008*u)),
                  (.060,.142+.035*u,s*(.054+.014*u)),(.020,.078+u*.084,s*(.065+.032*u))]
            lock(m,path,.00045+.0012*u,.00035,[0,1,0],u)
        for i in range(14):
            u=i/13
            path=[(.057,.214,-.015),(.070+.002*sin(i),.194+u*.011,s*.021-.008),
                  (.061+.006*cos(i),.168+.021*u,s*(.052+.009*u)),
                  (.048,.129+.032*u,s*(.059+.017*u)),(.026-.031*u,.059+u*.092,s*(.056+.038*u))]
            lock(m,path,.00028+.0011*(i%4==2),.00027,[0,1,0],u)
        for i in range(6):
            u=i/5
            lock(m,[(-.09,.19,s*.049),(-.118,.092,.046*s),(-.114,.009,.053*s),(-.167-.038*u,-.129,.047*s),(-.235-.08*u,-.26+.11*u,.077*s)],
                    .012,.009,[0,0,1],sin(i))
    for i in range(13):
        u=i/12
        lock(m,[(-.11,.219,-.023),(-.137,.242,.052-u*.087),(-.102,.292+.013*sin(pi*u),.066-u*.083),(-.061,.282,.063-u*.089),(-.044,.238,.057-u*.074)],
                 .014,.009,[0,0,1],cos(i*.6))
    ornaments(m)
    return m
