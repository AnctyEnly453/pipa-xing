import numpy as np
import math
import random
from math import sin,cos,pi
from scipy.interpolate import PchipInterpolator

def unit(x):
    v=np.asarray(x,float)
    return v/max(np.linalg.norm(v),1e-9)

class Mesh:
    def __init__(self):
        self.chunks=[]
    def grid(self,points,color,kind=0):
        p=np.asarray(points,float)
        a,b=p.shape[:2]
        n=np.cross(np.gradient(p,axis=0),np.gradient(p,axis=1))
        n/=np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-8)
        v=np.empty((a,b,10),np.float32)
        v[:,:,:3]=p
        v[:,:,3:6]=n
        v[:,:,6:9]=color
        v[:,:,9]=kind
        self.chunks.append(np.stack([v[:-1,:-1],v[1:,:-1],v[1:,1:],v[:-1,:-1],v[1:,1:],v[:-1,1:]],axis=2).reshape(-1,10))
    def tube(self,points,r,color,kind=0,sides=8):
        p=np.array(points,float)
        t=np.gradient(p,axis=0)
        t/=np.maximum(np.linalg.norm(t,axis=1)[:,None],1e-8)
        u=np.cross(t,[0,0,1] if abs(t[0,2])<.95 else [0,1,0])
        u/=np.maximum(np.linalg.norm(u,axis=1)[:,None],1e-8)
        v=np.cross(t,u)
        angle=np.linspace(0,2*pi,sides+1)[None,:,None]
        q=p[:,None,:]+np.asarray(r).reshape(-1,1,1)*(u[:,None,:]*np.cos(angle)+v[:,None,:]*np.sin(angle))
        self.grid(q,color,kind)
    def ellipsoid(self,center,scale,color,kind=0,res=14):
        a=np.linspace(.003,pi-.003,res)[:,None]
        b=np.linspace(0,2*pi,2*res)[None,:]
        p=np.stack(np.broadcast_arrays(np.sin(a)*np.cos(b),np.cos(a),np.sin(a)*np.sin(b)),axis=-1)
        self.grid(p*scale+center,color,kind)
    def array(self):
        return np.concatenate(self.chunks)

gold=(.88,.56,.21)
ivory=(.92,.79,.53)
lacquer=(.19,.053,.028)
def pipa():
    m=Mesh()
    contour=PchipInterpolator([-1.26,-1.23,-1.14,-.94,-.65,-.42,-.14,.17,.55,.91,1.32,1.65,2.36,2.50],
                              [.012,.22,.419,.565,.615,.60,.54,.411,.25,.14,.079,.070,.062,.079])
    y=np.linspace(-1.26,2.50,130)
    w=contour(y)
    a=np.linspace(0,pi,38)
    m.grid([[(r*cos(u),v,-.02-.53*r*sin(u)) for u in a] for v,r in zip(y,w)],lacquer,3)
    m.grid([[(-r,v,0),(r,v,0)] for v,r in zip(y,w)],(.78,.49,.22),1)
    for s in [-1,1]:
        for offset,r,c in [(0,.013,lacquer),(.014,.003,gold),(.019,.0018,lacquer)]:
            m.tube([(s*(r0-offset),v,.0001) for v,r0 in zip(y,w)],r,c,2)
    for i,h in enumerate(np.r_[.12+1.23*(np.exp(np.linspace(0,.8,19))-1)/1.225,np.linspace(1.51,2.30,6)]):
        span=min(float(contour(h))*.9,.174-i*.0033)
        height=.036+.025*min(1,h/2.4)
        m.grid([[(-span,h+dy,z),(span,h+dy,z)] for dy,z in [(-.014,0),(-.002,height),(.005,height),(.014,0)]],ivory if h<1.4 else (.43,.23,.12),3)
        m.tube([(-span,h,height),(span,h,height)],.0025,ivory,2)
    # A carved rosewood bridge, anchored knots and wound silk strings.
    m.grid([[(-w,-.92+dy,z),(w,-.92+dy,z)] for dy,z,w in [(-.074,0,.20),(-.052,.043,.21),(-.02,.056,.23),(.011,.079,.19),(.023,.08,.18),(.04,.01,.17)]],lacquer,3)
    m.tube([(-.184,-.903,.079),(.184,-.903,.079)],.006,ivory,2)
    for j in range(4):
        x=(j-1.5)*.066
        m.ellipsoid((x,-.95,.06),(.012,.009,.009),gold,2,6)
        m.tube([(x,-.95,.061),(x,-.903,.087)]+[(x*(1-.61*u),-.90+3.29*u,.087-.014*u) for u in np.linspace(0,1,125)],.0038-j*.00048,ivory,10+j,12)
    m.tube([(0,2.36,0),(0,2.54,-.05),(0,2.66,-.21),(0,2.71,-.32)],[.07,.085,.076,.038],lacquer,3,16)
    for j in range(4):
        sign=(-1)**j
        h=2.40+j*.066
        z=-.03-j*.036
        m.tube([(sign*d,h,z) for d in [ .02,.116,.14,.16,.23,.25,.268]],[.014,.018,.036,.034,.046,.045,.014],lacquer,3,14)
        m.tube([(sign*.232,h,z),(sign*.238,h,z)],.047,gold,2)
    m.ellipsoid((0,2.71,-.32),(.06,.058,.055),gold,2,8)
    # Lacquer cord, a woven knot, and fine trailing silk tied below the pegs.
    silk=(.75,.043,.019)
    def cord(t): return np.array([-.13-t*.47,2.40-t*.16+.068*sin(t*6.),-.09-.13*t])
    m.tube([cord(t) for t in np.linspace(0,1,32)],.009,silk,4)
    center=cord(1)
    for j in range(4):
        a0=j*pi*.5
        m.tube([center+[.053*cos(a)*cos(a0)+.018*sin(a)*sin(a0),.053*cos(a)*sin(a0)-.018*sin(a)*cos(a0),.008*cos(a*2)] for a in np.linspace(0,2*pi,24)],.007,silk,4)
    m.tube([center+[-.025,0,0],center+[-.09,0,0]],[.016,.023],gold,2)
    for j in range(48):
        a=j*2.399
        L=.44+.05*cos(j*3.94)
        m.tube([center+[-.091-t*L,.024*cos(a)*(1+t*1.3)-.12*t+.047*sin(t*4.4),.021*sin(a)*(1+t)] for t in np.linspace(0,1,12)],.0029,(.67+.17*sin(a),.038,.012),4,4)
    return m

def boat():
    m=Mesh()
    rng=random.Random(400)
    dark=(.21,.095,.06)
    bamboo=(.49,.283,.113)
    def hull(x,t,side):
        q=x/3.1
        beam=.72*max(.003,1-q*q)**.60
        return (x*(1.-.142*(1.-t)*q**4),-.23+.65*t+.49*q**4+.09*q,side*beam*(.65+.35*t))
    xs=np.linspace(-3.1,3.1,76)
    for side in [-1,1]:
        for j in range(7):
            c=np.array([.45,.215,.10])*rng.uniform(.73,1.12)
            m.grid([[hull(x,t,side) for x in xs] for t in [j/7,(j+.986)/7]],c,21)
        for t in [.85,1.0]:
            m.tube([hull(x,t,side) for x in xs],.022,bamboo,21)
    m.grid([[hull(x,.91,s) for s in [-1,1]] for x in xs],(.41,.25,.13),21)
    for z in [-.52,.52]:
        for x in [-2,-1.25,-.45,.08]:
            m.tube([(x,.39,z),(x,1.43,z)],.025,bamboo,21)
        m.tube([(-2.1,.74,z),(.08,.74,z)],.018,bamboo,21)
    angles=np.linspace(-.22,pi+.22,25)
    def roof(x,a,bump=0):
        return (x,1.26+(.68+bump)*sin(a)+.035*cos(x*2.9),(.68+bump)*cos(a))
    m.grid([[roof(x,a) for a in angles] for x in np.linspace(-2.26,.23,18)],(.49,.28,.135),22)
    for x in np.linspace(-2.26,.23,11):
        m.tube([roof(x,a,.012) for a in angles],.025,bamboo,21)
    for z in [-.54,.54]:
        # Half furled split-bamboo blinds and a shadowed cabin.
        for y in np.linspace(.57,1.36,31):
            m.tube([(-2.09,y,z),(-1.23,y+.016,z)],.011,bamboo,21,5)
        m.grid([[(x,y,z*.83) for x in [-2.11,-1.30]] for y in [.50,1.36]],(.30,.115,.048),21)
    for x,y,z,r in [(.26,1.32,.38,.115),(-1.04,1.03,-.09,.081)]:
        m.tube([(x,y,z),(x,1.85,z)],.008,dark,21)
        m.ellipsoid((x,y,z),(r,r*1.48,r), (1,.57,.13),23)
        for k in [-1,1]:
            m.tube([(x,y+k*r*1.31,z),(x,y+k*r*1.54,z)],r*.55,dark,21)
        for a in np.linspace(0,2*pi,11):
            m.tube([(x+r*1.01*sin(q)*cos(a),y+r*1.49*cos(q),z+r*1.01*sin(q)*sin(a)) for q in np.linspace(.34,pi-.34,13)],.0025,bamboo,21,4)
        for i in range(8):
            m.tube([(x,y-1.4*r,z),(x+i*.002-.01,y-r*2.38,z)],.003,(.67,.095,.03),21,4)
    # Mooring line draped over the gunwale, several turns lying on the deck.
    for k in range(4):
        m.tube([(2.11+(.16+.010*k)*cos(a),.51+k*.013+.015*cos(a),.08+.091*sin(a)) for a in np.linspace(0,2*pi,29)],.009,bamboo,21,5)
    m.tube([(2.02,.54,.13),(1.94,.56,.45),(1.89,.49,.55),(1.76,.31,.57),(1.61,.27,.60),(1.51,.32,.64),(1.43,.47,.64)],.011,bamboo,21,5)
    for x in [-1.99,-1.26,-.45,.081]:
        for j in range(5):
            m.tube([(x+.026*cos(a),.745+j*.009,.52+.028*sin(a)) for a in np.linspace(0,2*pi,12)],.005,ivory,21,4)
    # Figure seated on the open end, with pleated train, looped hair and pins.
    robe=(.66,.064,.036)
    skin=(.73,.41,.25)
    hair=(.073,.036,.025)
    profile=[(.44,1.10,.53,.30),(.55,1.12,.37,.24),(.68,1.17,.29,.24),(.79,1.03,.19,.22),(.94,.94,.123,.16),(1.11,.93,.145,.19),(1.23,.93,.117,.18),(1.29,.94,.066,.076)]
    profile=np.stack([np.linspace(.44,1.29,36)]+[PchipInterpolator(np.array(profile)[:,0],np.array(profile)[:,i])(np.linspace(.44,1.29,36)) for i in (1,2,3)],axis=1)
    m.grid([[(x+rx*cos(a)*(1+.052*sin(a*12+y*3)),y,rz*sin(a)*(1+.085*sin(a*12+y*3))) for a in np.linspace(0,2*pi,56)] for y,x,rx,rz in profile],robe,24)
    m.tube([(.94,1.21,0),(.97,1.36,0)],.054,skin,24)
    face=[(1.31,1.015,.034,0),(1.325,1.022,.042,.003),(1.345,1.007,.058,.002),
          (1.357,1.004,.064,.008),(1.364,1.00,.069,.011),(1.38,.994,.079,.001),(1.391,.988,.081,.024),
          (1.40,.989,.083,.018),(1.423,.98,.094,-.002),(1.45,.977,.099,.002),(1.488,.971,.101,0),(1.535,.965,.072,0)]
    m.grid([[(x+r*cos(a)+nose*max(0,cos(a))**20,y,r*.92*sin(a)) for a in np.linspace(0,2*pi,46)] for y,x,r,nose in face],skin,24)
    m.tube([(1.043,1.423,.061),(1.057,1.418,.049),(1.066,1.419,.039)],.0025,hair,24,5)
    m.tube([(1.038,1.440,.070),(1.049,1.441,.063),(1.065,1.437,.040)],[.001,.004,.0018],hair,24,6)
    m.ellipsoid((.967,1.385,.089),(.017,.022,.012),skin,24,7)
    m.tube([(.967,1.375,.097),(.964,1.34,.098)],.002,gold,24,4)
    m.ellipsoid((.964,1.335,.098),(.005,.010,.004),ivory,24,6)
    for i in range(9):
        m.tube([(.978+i*.002,1.51,.085),(.979+i*.0018,1.41,.09),(.947-i*.001,1.31,.078),(.92-i*.002,1.26,.08)],[.003,.003,.002,.0006],hair,24,4)
    for k in range(2):
        m.grid([[ (.95-t*(.75+.22*k),1.17-.37*t-.056*k+.091*sin(t*8.+k)+s*.032*(1-t*.68),.15+.12*sin(t*4.1+k)+s*.030*sin(t*9.1)) for s in [-1,1]] for t in np.linspace(0,1,41)],(.70,.074,.029),26)
    m.ellipsoid((.939,1.48,0),(.106,.128,.109),hair,24)
    m.ellipsoid((.89,1.6,-.015),(.068,.088,.066),hair,24)
    m.tube([(.73,1.575,.045),(1.0,1.617,.045)],.007,gold,24)
    for i in range(3):
        m.tube([(.77+i*.011,1.58,.05),(.773+i*.011,1.51-i*.018,.05)],.003,gold,24,4)
    m.tube([(.97,1.28,.09),(1.03,1.13,.13),(1.02,.97,.12)],[.018,.018,.011],ivory,24)
    m.ellipsoid((1.18,.89,.15),(.114,.173,.066),(.8,.46,.17),24)
    for j in range(4):
        m.tube([(1.159+j*.008,.824,.214),(1.45+j*.003,1.48,.177)],.0014,ivory,24,4)
    m.tube([(1.20,.95,.15),(1.31,1.19,.15),(1.48,1.53,.15),(1.47,1.57,.14)],[.083,.024,.024,.02],bamboo,24)
    for n in range(4):
        m.tube([(1.45,1.46+n*.026,.15),(1.45+(.065 if n%2 else -.043),1.47+n*.026,.15)],.009,dark,24)
    m.tube([(.97,1.17,-.11),(1.18,1.04,-.06),(1.34,1.23,.106)],[.080,.083,.050],robe,24)
    m.ellipsoid((1.35,1.245,.14),(.035,.05,.034),skin,24)
    m.tube([(.92,1.183,.134),(.9,1.02,.223),(.94,.946,.24),(1.095,.955,.24)],[.085,.084,.087,.062],robe,25)
    m.ellipsoid((1.137,.958,.234),(.069,.032,.023),skin,25)
    for j in range(3):
        m.tube([(1.177,.96-j*.012,.24),(1.211,.939-j*.011,.22)],.005,skin,25)
    m.tube([(-1.79,.78,.62),(-3.61,-.04,.85)],.026,bamboo,21)
    return m
