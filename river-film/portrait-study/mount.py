"""A bay gelding sculpted as a continuous implicit skin, with separate tack."""
from math import sin,cos,pi
import numpy as np
from scipy.ndimage import map_coordinates
from models import Mesh
from landing import profile
from itertools import product
COAT=(.39,.158,.070)
HAIR=(.067,.046,.039)
TACK=(.179,.069,.035)
GILT=(.79,.52,.223)

def skin():
    # Blend muscle masses locally, preserving the planar muzzle and fine pasterns.
    lower=np.array([-1.08,-.08,-.43])
    step=.015
    axes=[np.arange(l,u,step,dtype=np.float32) for l,u in zip(lower,[1.59,2.20,.445])]
    field=np.full(tuple(map(len,axes)),.25,dtype=np.float32)
    def lobe(x,y,z,length,height,depth,angle=0,blend=.047):
        ca,sa=cos(angle),sin(angle)
        bound=np.array([abs(ca)*length+abs(sa)*height,abs(sa)*length+abs(ca)*height,depth])+.094
        sl=tuple(slice(max(0,int((v-b-l)/step)),int((v+b-l)/step)+1) for v,b,l in zip((x,y,z),bound,lower))
        a,b,c=np.ix_(*(ax[s]-v for ax,s,v in zip(axes,sl,(x,y,z))))
        q=(np.sqrt(((a*ca+b*sa)/length)**2+((b*ca-a*sa)/height)**2+(c/depth)**2)-1.)*min(length,height,depth)
        f=field[sl]
        h=np.maximum(blend-abs(q-f),0)
        f[:]=np.minimum(q,f)-h*h/(4*blend)
    lobe(-.10,1.094,0,.678,.291,.257,-.09)
    lobe(-.591,1.158,0,.316,.321,.280,.11,.10)
    lobe(.330,1.126,0,.301,.336,.244,.18,.097)
    lobe(.335,1.398,0,.274,.111,.121,.245)
    lobe(.548,1.448,0,.375,.184,.178,1.012,.097)
    lobe(.734,1.691,0,.263,.136,.114,.804,.071)
    lobe(.905,1.791,0,.142,.111,.108,-.84)
    lobe(.942,1.682,0,.119,.141,.114,-.66)
    lobe(1.10,1.602,0,.237,.085,.077,-.839)
    lobe(1.236,1.417,0,.094,.080,.084,-.775,.038)
    lobe(1.251,1.378,0,.045,.039,.064,-.56,.017)
    for s in [-1,1]:
        lobe(.906,1.925,s*.063,.100,.026,.022,1.382+(s+1)*.22,.031)
        lobe(.984,1.768,s*.080,.047,.019,.028,-.42,.021)
        z=s*.146
        dx=.077*s
        # Shoulder, elbow, narrow cannon, fetlock and hoof.
        lobe(.376,1.11,z,.129,.276,.104,.39)
        lobe(.370+dx*.3,.816,z,.075,.181,.065,.222)
        lobe(.400+dx*.6,.629,z,.057,.169,.051,.23)
        lobe(.428+dx,.477,z,.053,.063,.047,.07,.022)
        lobe(.411+dx,.312,z,.031,.182,.033,-.09,.026)
        lobe(.399+dx,.154,z,.043,.049,.040,.14,.023)
        lobe(.432+dx,.098,z,.066,.032,.032,-.901,.022)
        lobe(.467+dx,.053,z,.069,.047,.048,-.17,.018)
        # Gluteus, stifle forward, acute return to a rearward hock.
        lobe(-.641,1.062,z,.146,.250,.124,-.192)
        lobe(-.562,.863,z,.097,.177,.083,.573)
        lobe(-.557-dx*.4,.677,z,.064,.182,.055,-.535)
        lobe(-.662-dx*.73,.505,z,.046,.109,.044,-.446,.029)
        lobe(-.693-dx,.416,z,.046,.061,.042,-.14,.027)
        lobe(-.677-dx,.270,z,.032,.146,.033,.134,.030)
        lobe(-.655-dx,.137,z,.042,.048,.036,.11,.024)
        lobe(-.626-dx,.090,z,.057,.032,.029,-.81,.020)
        lobe(-.589-dx,.050,z,.064,.047,.047,-.20,.020)
    # Surface nets: average exact crossing positions of each mixed grid cell.
    offsets=np.array(list(product(range(2),repeat=3)))
    mask=np.zeros(np.array(field.shape)-1,np.uint8)
    for k,(x,y,z) in enumerate(offsets):
        v=field[x:x+mask.shape[0],y:y+mask.shape[1],z:z+mask.shape[2]]
        mask|=(v<0).astype(np.uint8)<<k
    cells=np.array(np.where((mask>0)&(mask<255))).T
    ids=np.full(mask.shape,-1,np.int32)
    ids[tuple(cells.T)]=np.arange(len(cells))
    vals=np.stack([field[tuple((cells+o).T)] for o in offsets])
    p=np.zeros((len(cells),3))
    den=np.zeros(len(cells))
    for k,start in enumerate(offsets):
        for bit in [1,2,4]:
            j=k^bit
            if j<k:continue
            a=vals[k];b=vals[j]
            yes=a*b<0
            pos=(a[yes]/(a[yes]-b[yes]))[:,None]
            p[yes]+=start+(offsets[j]-start)*pos
            den[yes]+=1
    p=cells+p/np.maximum(1,den[:,None])
    n=np.stack([map_coordinates(g,p.T,order=1) for g in np.gradient(field)],axis=-1)
    n/=np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-5)
    vertices=np.zeros((len(p),10),np.float32)
    vertices[:,:3]=lower+p*step
    vertices[:,3:6]=n
    vertices[:,6:9]=COAT
    vertices[:,9]=60
    quads=[]
    for axis in range(3):
        cross=np.diff(field<0,axis=axis)
        edge=np.argwhere(cross)
        u,v=np.delete(np.eye(3,dtype=int),axis,axis=0)
        for off in [0,u,u+v,0,u+v,v]:
            quads.append(ids[tuple((edge-off).T)])
    return np.concatenate([vertices[np.stack(quads[i:i+6],axis=1).reshape(-1)] for i in (0,6,12)])

def horse():
    m=Mesh()
    m.chunks.append(skin())
    for side in [-1,1]:
        s=side
        m.ellipsoid((.991,1.748,s*.100),(.021,.012,.009),HAIR,61,8)
        m.ellipsoid((.998,1.751,s*.109),(.003,.002,.002),(.88,.73,.40),61,4)
        m.ellipsoid((1.262,1.445,s*.073),(.022,.019,.008),HAIR,61,8)
        m.tube([(1.290,1.384,s*.049),(1.258,1.386,s*.072),(1.202,1.401,s*.062)],.0019,HAIR,61,5)
        m.tube([(.846,1.847,s*.072),(.913,1.72,s*.121),(1.156,1.451,s*.096),(1.26,1.514,0)],.013,TACK,62)
        m.tube([(.904,1.772,s*.105),(.972,1.812,s*.052),(1.009,1.820,0)],.010,TACK,62)
        m.ellipsoid((.916,1.728,s*.125),(.023,.022,.008),GILT,62,8)
        m.tube([(1.168+.037*cos(t),1.443+.037*sin(t),s*.097) for t in np.linspace(0,2*pi,20)],.004,GILT,62)
        m.tube([(1.146,1.43,s*.093),(1.053,1.318,s*.137),(.848,1.186,s*.196),(.619,1.23,s*.232),(.39,1.365,s*.231),(.151,1.51,s*.154)],.007,TACK,62)
        a=np.linspace(.01,1.94,32)
        m.grid([[(x,1.111+.335*cos(t)-.03*sin(5*x),s*.291*sin(t)) for t in a] for x in np.linspace(-.45,.20,14)],(.38,.13,.065),65)
        m.tube([(x,1.111+.335*cos(1.94)-.03*sin(5*x),s*.292*sin(1.94)) for x in np.linspace(-.45,.20,14)],.0075,GILT,62)
        tag=64 if s==1 else 62
        m.tube([(-.078,1.44,s*.17),(-.064,1.18,s*.314),(.003,.852,s*.345)],.019,TACK,tag)
        m.tube([(.015+.077*cos(t),.789+.083*sin(t),s*.355) for t in np.linspace(0,2*pi,23)],.010,GILT,tag)
    profile(m,[(-.414,1.50,.061,.139),(-.35,1.476,.060,.161),(-.18,1.439,.035,.183),(.073,1.477,.042,.154),(.151,1.554,.052,.129)],TACK,62,horizontal=True)
    r=np.random.default_rng(52)
    for j in range(155):
        t=r.random()
        base=np.array([.247+.60*t,1.478+.40*t,.02*r.normal()])
        h=r.uniform(.11,.24)
        m.tube([base,base+[-.033,.003,.062],base+[-.075,-.05,.111],base+[-.110,-h*.68,.153],base+[-.16,-h,.162]],[.008,.015,.013,.009,.0006],np.array(HAIR)*r.uniform(.55,1.3),61,4)
    for j in range(122):
        a=r.uniform(.63,1.17)
        q=r.normal()*.036
        drift=r.uniform(-.063,.063)
        m.tube([(-.805,1.253,q*.2),(-.91+drift*.54,1.194,q),(-.98+drift,.949,q),(-.996+drift,.758,q),(-1.00+drift,.578,q),(-1.071+drift*.94,.77-.54*a,q)],[.007,.014,.017,.015,.010,.0007],HAIR,63,5)
    return m
