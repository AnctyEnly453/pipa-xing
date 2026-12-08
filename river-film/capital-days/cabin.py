"""Lantern barge. The hanging rail fits sockets on the two forward bay posts."""
from models import Mesh
from landing import prism,lamp
from math import sin,cos,pi
import numpy as np
beam=(.362,.135,.061)
trim=(.60,.294,.128)
gold=(.867,.549,.241)
roof=(.23,.159,.116)
def box(m,p,s,c):prism(m,p,s,c,251)
def barge():
    m=Mesh()
    # 11.8 m overall, 3.25 m at the beam, 2.20 m of headroom amidships.
    def hull(x,t,s):
        u=(x+.55)/5.9
        z=s*1.62*max(.003,1-abs(u)**2.5)**.59*(.75+.25*t)
        return (x-u**5*.47*(1.-t),-.39+.84*t+.65*u**4+.084*u**3,z)
    xs=np.linspace(-6.443,5.345,100)
    for s in [-1,1]:
        for j in range(9):
            col=np.array(beam)*(.83+.17*sin(j*4.5))
            m.grid([[hull(x,u,s) for x in xs] for u in [j/9,(j+.99)/9]],col,251)
        for t,c in [(.68,trim),(.896,trim),(.99,trim),(.944,gold)]:
            m.tube([hull(x,t,s) for x in xs],.018 if t!=.944 else .006,c,251,6)
        for x in np.linspace(-5.83,4.94,43):
            px,py,pz=hull(x,.825,s)
            m.ellipsoid((px,py,pz),(.013,.013,.011),gold,251,4)
    m.grid([[hull(x,.953,s) for s in [-1,1]] for x in xs],(.39,.184,.086),250)
    # Posts, cross-ties, longitudinal purlins and pegged braces.
    for s in [-1,1]:
        z=s*.953
        for x in [-3.88,-2.29,-1.19,1.33,2.51]:
            box(m,(x,1.405,z),(.080,2.04,.078),beam)
            for h in [.551,2.259,2.31]:box(m,(x,h,z),(.087,.018,.087),trim)
            for direction in [-1,1]:
                m.tube([(x,1.975,z),(x+direction*.11,2.183,z),(x+direction*.28,2.31,z)],[.025,.028,.016],trim,251,8)
            if s==1:box(m,(x,2.415,0),(.088,.106,2.11),beam)
        box(m,(-.69,2.34,z),(6.56,.15,.106),beam)
        for a,b in [(-3.88,-2.29),(-2.29,-1.19),(1.33,2.51)]:
            box(m,((a+b)/2,.654,z),(b-a,.48,.030),beam)
            for y in [.87,.955,2.123,2.211]:box(m,((a+b)/2,y,z),(b-a,.043,.055),trim)
            for x in np.arange(a+.072,b-.037,.075):
                if a<-2.31:
                    box(m,(x,1.53,z),(.020,1.17,.028),trim)
                else:
                    box(m,(x,2.051,z),(.018,.28,.025),trim)
        box(m,(-.685,2.457,z),(6.83,.073,.082),trim)
        for a,b in [(-5.52,-4.08),(2.69,4.18)]:
            pts=[]
            for x in np.linspace(a,b,9):
                q=np.array(hull(x,1.,s));q[2]*=.91
                m.tube([q,q+[0,.265,0]],.021,beam,251,6)
                pts.append(q+[0,.263,0])
            m.tube(pts,.033,trim,251)
    # Shallow barrel roof, a woven mat under thin overlapping timber laths.
    def canopy(x,u):
        t=(x+.63)/3.5
        return (x,2.37+.418*(1.-u*u)+.089*abs(t)**4,1.31*u)
    m.grid([[canopy(x,u) for u in np.linspace(-1,1,28)] for x in np.linspace(-4.12,2.79,35)],roof,252)
    for x in np.linspace(-4.12,2.79,21):
        m.tube([canopy(x,u) for u in np.linspace(-1.,1.,26)],.019,trim,251,6)
    for z in [-1.,1.]:
        m.tube([canopy(x,z) for x in np.linspace(-4.12,2.79,21)],.032,beam,251)
    box(m,(-3.85,1.38,0),(.078,1.93,1.92),beam)
    # Rail at y=2.202, z=.916 spans the central bay. End brackets fixed to posts.
    m.tube([(-1.19,2.202,.916),(1.33,2.202,.916)],.014,trim,251,8)
    for x in [-1.187,1.328]:
        box(m,(x,2.209,.915),(.05,.104,.073),gold)
    for x,z in [(-1.28,.77),(1.413,-.763),(-3.32,.09)]:
        h=Mesh();lamp(h,0,0,0)
        b=h.array()
        b[:,:3]*=.79
        b[:,:3]+=[x,1.866,z]
        b[:,9]=np.where(b[:,9]==53,254,251)
        m.chunks.append(b)
        m.tube([(x,2.21,z),(x,2.53,z)],.009,trim,251)
    # A low table behind the open bay, with a rolled cushion at either end.
    for x in [-.20,.72]:box(m,(x,.55,-.68),(.06,.27,.11),beam)
    box(m,(.28,.70,-.64),(1.32,.06,.41),trim)
    return m

def curtains():
    m=Mesh()
    for i,s in enumerate([-1,1]):
        tag=255+i
        def place(u,h):
            x=(-1.16+1.19*u) if i==0 else (1.30-1.19*u)
            top=2.157-.018*sin(pi*10*u)**2
            return (x,top-(top-.53)*h,.915+.031*cos(20*pi*u)*(.82+.18*h))
        m.grid([[place(u,h) for u in np.linspace(0,1,101)] for h in np.linspace(0,1,24)],(.526,.147,.085),tag)
        for u in np.linspace(0,1,11):
            x,y,z=place(u,0)
            m.tube([(x,2.190+.028*cos(a),.916+.025*sin(a)) for a in np.linspace(0,2*pi,20)],.0036,gold,tag+2,5)
            m.tube([(x,2.17,.926),(x,y,z)],.0056,gold,tag+2,5)
    return m
