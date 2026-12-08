"""Cargo in world space relative to the merchant's boat, and domestic objects."""
import numpy as np
from math import sin,cos,pi
from models import Mesh
from landing import profile,prism,add
from capital import table,box,jar,peony
from salon_set import lamp,candle
from chambers import cushion
from paper_shadow import mask
brown=(.423,.191,.089)
dark=(.247,.095,.063)
cinnabar=(.744,.079,.12)
gold=(.941,.643,.281)
tea=(.389,.244,.097)
jade=(.478,.745,.671)
def seat():
    m=Mesh()
    cushion(m,0,0)
    return m
def veil():
    # Perimeter and drop coordinates. Rendered by the cloth deformer.
    m=Mesh()
    m.grid([[(u,v,0.) for u in np.linspace(-pi,pi,115)] for v in np.linspace(.002,1.,49)],cinnabar,400)
    return m
def bridalRoom():
    m=Mesh()
    for i,x in enumerate([-1.12,1.24]):
        candle(m,x,.42,.21,1.06)
        m.grid([[(x+.137*s+.11*sin(2.6*v),2.38-1.65*v,.16+.024*sin(12*s)) for s in np.linspace(-1,1,23)] for v in np.linspace(0,1,18)],cinnabar,387)
    for j in [0,1]:
        x=-.85+j*1.72
        jar(m,x,.414,-.46,.422,jade)
        for k in range(5):
            c=[x+.108*sin(4*k),.88+.13*cos(7*k),-.41+.1*cos(4*k)]
            m.tube([[x,.7,-.46],c],.006,(.36,.49,.21),350,4)
            peony(m,*c,.084,(.97,.341,.269))
    return m
def homeBow():
    a=np.load('work/skiff.npy').reshape(-1,3,10)
    # Lower rail removed at the boarding position between the ships.
    mean=a[:,:,:3].mean(axis=1)
    keep=~((mean[:,0]>2.66)&(mean[:,0]<4.3)&(mean[:,1]>.57)&(mean[:,2]<-.84))
    a=a[keep].reshape(-1,10)
    a[:,0]-=3.28
    m=Mesh();m.chunks.append(a)
    return m
def chest(m,x,y,z,n):
    w=.437;d=.438
    profilemesh=Mesh()
    box(m,(x,y+.188,z),(w,.372,d),(.587,.342,.156),403)
    for h in [.043,.298,.361]:
        box(m,(x,y+h,z),(w+.008,.021,d+.014),brown,403)
    for side in [-1,1]:
        for dx in [-.151,.143]:
            m.tube([[x+dx,y+.02,z+side*.226],[x+dx,y+.379,z+side*.223],[x+dx,y+.389,z]],.007,(.774,.612,.392),403,6)
    # Front and end paper labels, supplying coordinates for the stamped character.
    for face in range(2):
        pts=[];coords=[]
        for v in (0.,1.):
            pts.append([(x+(u-.5)*.138 if face==0 else x+.221,y+.093+.174*v,z+.226 if not face else z-(u-.5)*.138) for u in (0.,1.)])
            coords.append([(0,v,n),(1,v,n)])
        m.grid(pts,coords,404)
def hull(m,length,width):
    def surface(u,h,side):
        return (u*length*(.93+.07*h),-.291+h*.751+.436*u**4,side*width*(.78+.22*h)*max(.003,1-abs(u)**2.66)**.57)
    u=np.linspace(-.999,.999,62)
    for side in [-1,1]:
        for j in range(8):
            m.grid([[surface(x,h,side) for x in u] for h in (j/8.,(j+.991)/8.)],np.array(brown)*(.72+.21*cos(j*4.)),401)
        for h in [.79,.99]:
            m.tube([surface(x,h,side) for x in u],.024,(.682,.379,.162),401)
    m.grid([[surface(x,.961,side) for x in u] for side in (-1,1)],brown,401)
def freight():
    m=Mesh()
    hull(m,4.83,1.026)
    # A mast and seven flexible battens share the billow of the canvas.
    m.tube([(-1.68,.456,-.164),(-1.68,5.79,-.165)],[.053,.026],dark,401)
    def sail(u,v):
        return (-2.74+u*(2.52-.349*v)+.46*v,1.42+v*(2.69+.93*u),-.213+.206*sin(pi*u)+.012*sin(v*11*pi))
    m.grid([[sail(u,v) for u in np.linspace(0,1,39)] for v in np.linspace(.0,1.,56)],(.89,.663,.349),402)
    for h in np.linspace(0,1,8):
        m.tube([sail(u,h) for u in np.linspace(0,1,38)],.011,dark,402,5)
        m.tube([sail(.0,h),(-3.64,.70,.25)],.006,dark,401,4)
    for x in [-3.34,2.87]:m.tube([(-1.68,5.48,-.16),(x,.523,-.73)],.007,brown,401,6)
    for j,(x,z,num) in enumerate([(-1.52,.58,2),(-2.04,.58,2),(-2.57,.44,1),(.44,-.59,2),(.92,-.58,2),(1.41,-.46,3),(1.89,0,2),(2.34,0,1)]):
        for k in range(num):chest(m,x,.457+.05*(x*.4)**2+k*.381,z,j)
    return m
def manifest():
    m=Mesh()
    for k in range(4):
        x=(k-1.66)*.049
        m.grid([[(x+u*.049,.154*v,.011*abs((k%2)-u)) for u in (0,1)] for v in (0,1)],
            [[(k/4,0,0),((k+1)/4,0,0)],[(k/4,1,0),((k+1)/4,1,0)]],405)
    return m
def tie():
    m=Mesh()
    for side in [-1,1]:
        m.tube([(.011*cos(u)+.014*side,.018*sin(u),0.) for u in np.linspace(0,2*pi,31)],.004,cinnabar,406,6)
        m.grid([[(side*(.008+.013*t)+w*.006,-t*(.145-.02*side),.012*sin(4*t)) for w in [-1,1]] for t in np.linspace(0,1,16)],cinnabar,406)
    m.ellipsoid((0,0,.002),(.008,.007,.008),gold,406)
    return m
def cup():
    m=Mesh()
    circle=np.linspace(0,2*pi,68)
    rows=[(.0,.024),(.005,.021),(.012,.024),(.021,.038),(.038,.047),(.052,.052),(.053,.048),(.032,.037),(.013,.028),(.011,.003)]
    m.grid([[(r*cos(a),y,r*sin(a)) for a in circle] for y,r in rows],jade,407)
    m.tube([(.05*cos(a),.052,.05*sin(a)) for a in circle],.0018,gold,408,7)
    m.grid([[(r*cos(a),.041,r*sin(a)) for a in circle] for r in [.0001,.043]],tea,409)
    return m
def desk():
    m=Mesh()
    table(m,-.011,.516,.421,.943,.423)
    # Low long-spouted pot, pinched lid and a curved handle.
    x,y,z=-.342,.517,.395
    m.ellipsoid((x,y+.079,z),(.078,.078,.079),jade,407)
    m.ellipsoid((x,y+.148,z),(.039,.013,.041),jade,407)
    m.ellipsoid((x,y+.164,z),(.009,.014,.009),gold,408)
    m.tube([(x+.05,y+.056,z),(x+.098,y+.079,z),(x+.117,y+.133,z),(x+.135,y+.135,z)],[.016,.017,.009,.009],jade,407)
    m.tube([(x-.062+.053*cos(a),y+.08+.044*sin(a),z) for a in circle8()],.009,jade,407)
    return m
def circle8():return np.linspace(0,2*pi,26)
def passing():
    m=Mesh()
    hull(m,2.76,.635)
    for x in [-.81,.51]:
        for s in [-1,1]:m.tube([[x,.436,.45*s],[x,1.52,.44*s]],.03,dark,401)
    m.grid([[(x,1.43+.26*(1.-u*u),.55*u) for u in np.linspace(-1,1,22)] for x in (-1.1,.81)],brown,401)
    m.tube([[.554,1.48,.343],[.554,1.167,.343]],.01,dark,401)
    m.ellipsoid((.554,1.159,.343),(.09,.158,.09),(1.,.648,.197),410,11)
    m.ellipsoid((-.21,1.12,-.078),(.102,.126,.078),dark,401)
    m.ellipsoid((-.21,.763,-.079),(.162,.311,.141),dark,401)
    return m
registry=dict(bench=seat,bridalVeil=veil,joyRoom=bridalRoom,homeBow=homeBow,freight=freight,manifest=manifest,tie=tie,
              teacup=cup,desk=desk,passingBoat=passing)

def mantle():
    m=Mesh()
    cloth=(.64,.297,.328)
    def pt(u,v):
        radius=.058+.10*v+.009*sin(16*u)*v
        width=.071+.136*v+.008*cos(13*u)*v
        x=-.021+radius*cos(u)
        z=width*sin(u)
        fall=.127+.071*(1.-cos(u))+.038*sin(u)
        y=.497-fall*v**1.49
        return (x,y,z)
    angle=np.linspace(-pi,pi,89)
    for a,b,c in [(0.,.024,(.85,.539,.271)),(.024,.941,cloth),(.941,.953,(.871,.556,.326)),(.953,1.,cloth)]:
        m.grid([[pt(u,v) for u in angle] for v in np.linspace(a,b,22 if b-a>.6 else 3)],c,411)
    m.grid([[(.109+.025*t+.013*cos(v*6+t*1.3),.405-.436*t+.026*v,.023+.092*t+v*(.049-.018*t)) for v in np.linspace(-1.,1.,14)] for t in np.linspace(0,1,20)],cloth,411)
    return m
registry['mantle']=mantle
