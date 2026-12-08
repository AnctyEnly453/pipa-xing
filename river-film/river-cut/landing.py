"""The ferry landing, late autumn. Coordinates in metres."""
from models import Mesh, boat
from scipy.interpolate import PchipInterpolator,CubicSpline
import numpy as np
from math import sin,cos,pi
rnd=np.random.default_rng(837)
bark=(.32,.175,.083)
brass=(.74,.43,.146)
soot=(.082,.049,.047)
leather=(.265,.077,.037)
hemp=(.60,.41,.236)
def add(m,source,at=(0,0,0),size=(1,1,1),tag=None):
    a=source.array().copy()
    a[:,:3]=a[:,:3]*size+at
    a[:,3:6]/=np.array(size)
    if tag is not None:a[:,9]=tag
    m.chunks.append(a)
def prism(m,loc,size,c,tag):
    lo=np.array(loc)-np.array(size)*.5
    for i in range(3):
        for j in range(2):
            idx=np.roll(np.eye(3),i,axis=1)
            m.grid([[lo+np.array(size)*(idx[0]*j+idx[1]*u+idx[2]*v) for u in (0,1)] for v in (0,1)],c,tag)
def profile(m,keys,col,tag,radial=32,fold=0.,horizontal=False):
    keys=np.array(keys)
    levels=np.linspace(keys[0,0],keys[-1,0],max(len(keys)*3,15))
    centers,radii,depth=PchipInterpolator(keys[:,0],keys[:,1:])(levels).T
    theta=np.linspace(0,2*pi,radial+1)
    pts=[]
    for h,c,r,d in zip(levels,centers,radii,depth):
        height=h+theta*0.
        crimp=1.+fold*(np.sin(theta*13.+h*3.9)+.28*np.sin(theta*19.-h*5.))
        x=c+r*crimp*np.cos(theta)
        z=d*crimp*np.sin(theta)
        pts.append(np.stack((height,x,z) if horizontal else (x,height,z),axis=-1))
    m.grid(pts,col,tag)
def lamp(m,x,y,z):
    # Floating paper between bent bamboo staves.
    r=.16
    m.ellipsoid((x,y,z),(r,.256,r),(1,.55,.09),53,24)
    for a in np.linspace(0,2*pi,13):
        m.tube([(x+r*1.006*sin(v)*cos(a),y+.256*cos(v),z+r*1.006*sin(v)*sin(a)) for v in np.linspace(.31,pi-.31,21)],.0032,bark,52,5)
    for s in [-1,1]:
        m.tube([(x,y+s*.23,z),(x,y+s*.267,z)],[.088,.071],brass,52,16)
    m.tube([(x,y+.252,z),(x,y+.57,z)],.009,soot,52)
    for i in range(18):
        a=i*2.4
        m.tube([(x,y-.26,z),(x-.025+.018*cos(a),y-.43+.02*sin(i),z+.012*sin(a))],.0028,(.7,.057,.024),52,4)
def pier():
    m=Mesh()
    for i in range(61):
        x=-11.9+.197*i
        prism(m,(x,.492+.009*sin(i*13.),0),(.191,.121,1.84+.063*cos(i)),np.array(bark)*rnd.uniform(.76,1.38),50)
        for z in [-.68,.68]:
            m.tube([(x,.55,z),(x,.56,z)],.011,soot,52,7)
    for z in [-.72,.73]:
        prism(m,(-5.95,.34,z),(12.26,.22,.13),bark,51)
        for x in (-11.6,-9.16,-7.18,-5.36,-3.48,-.12):
            high=.86+.052*cos(x)
            m.tube([(x,-.30,z),(x+.014,high,z)],[.097,.087],bark,51,13)
            for j in range(4):
                m.tube([(x+.014+.09*cos(a),high-.12-.024*j-.014*a/6.28,z+.09*sin(a)) for a in np.linspace(0,2*pi,15)],.012,hemp,52,5)
    for x in (-6.5,-3.98):
        prism(m,(x,1.89,-.68),(.108,3.03,.108),bark,51)
        prism(m,(x+.19,3.29,-.68),(.64,.093,.082),bark,51)
        m.tube([(x,2.97,-.68),(x+.33,3.29,-.68)],.021,bark,51)
        lamp(m,x+.42,2.704,-.68)
    # The line is still fast; the vessel cannot leave yet.
    m.tube([(0,.73,.72),(.21,.49,.43),(.42,.38,-.06),(.70,.48,-.45),(.91,.57,-.63)],.017,hemp,52,8)
    vessel=boat().array()
    vessel=vessel[vessel[:,9]<24].copy()
    vessel[:,0]*=-1
    vessel[:,3]*=-1
    vessel[:,:3]+=[2.42,0,-1.05]
    m.chunks.append(vessel)
    return m

def foreground():
    m=Mesh()
    from wardrobe import person
    m.chunks.extend(person().chunks)
    vessel=boat().array()
    vessel=vessel[vessel[:,9]<24].copy()
    vessel[:,:3]+=[-4.67,0,9.40]
    m.chunks.append(vessel)
    return m
