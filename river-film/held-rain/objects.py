from models import Mesh
from scipy.interpolate import CubicSpline
from landing import add,profile,prism,brass,hemp,bark
from math import sin,cos,pi
import numpy as np

def leaf():
    m=Mesh()
    # Each palmate lobe has a raised rib and a serrated, torn outline.
    for k,angle in enumerate([-1.63,-.995,-.52,.025,.56,1.09,1.60]):
        L=[.077,.127,.161,.204,.153,.123,.069][k]
        W=[.017,.028,.032,.041,.028,.027,.016][k]
        d=np.array([sin(angle),-cos(angle),0])
        v=np.array([cos(angle),sin(angle),0])
        def surf(t,s):
            tooth=1.+.082*sin(18*pi*t+.4*k)
            width=W*(.30*(1.-t)+sin(pi*t)**.81*(1.-.50*t))*tooth
            p=d*(L*t)+v*(width*s+.012*t*t*sin(k*7.))
            p[2]=.009*sin(pi*t)-.012*s*s*sin(pi*t)+.019*t*t*cos(k*18.)
            return p
        m.grid([[surf(t,w) for w in [-1,-.52,0,.52,1]] for t in np.linspace(.001,.999,28)],(.76,.077,.015),40)
        gold=(.902,.347,.056)
        m.tube([surf(t,0)+[0,0,.0004] for t in np.linspace(.0,.94,11)],np.linspace(.00094,.00023,11),gold,41,4)
        for t in np.linspace(.16,.78,7):
            for s in [-.91,.94]:
                m.tube([surf(t,0)+[0,0,.00036],surf(t+.056,s*.55)+[0,0,.0011],surf(t+.095,s)+[0,0,.00036]],[.00037,.00029,.00011],gold,41,3)
    m.tube([(0,-.019,0),(.008,.024,.009),(.012,.058,.007),(.005,.093,.007)],[.0018,.0016,.0015,.0016],(.47,.108,.02),41,7)
    return m

def twig():
    m=Mesh()
    p=np.array([-1.70,2.65,8.4])
    def twigline(coords,rads):m.tube(np.asarray(coords)+p,rads,(.28,.126,.058),42,7)
    twigline([(-1.64,.59,-.16),(-1.08,.49,-.098),(-.79,.297,-.065),(-.51,.27,-.11),(-.266,.16,-.07),(-.119,.147,-.038),(.007,.093,.008),(.092,.113,-.016)],[.052,.039,.033,.021,.017,.011,.006,.0007])
    rng=np.random.default_rng(1315)
    piece=leaf().array()
    piece=piece[piece[:,9]==40]
    for j in range(16):
        x=-.22-rng.random()*1.38
        h=.115-.285*x
        base=np.array([x,h,-.078])
        tip=base+[.17,.01-rng.uniform(-.16,.23),rng.uniform(-.33,.17)]
        twigline([base,tip],[.008,.002])
        a=piece.copy()
        angle=rng.uniform(-1.,1.)
        mat=np.array([[cos(angle),-sin(angle),0],[sin(angle),cos(angle),0],[0,0,1]])
        a[:,:3]=a[:,:3]@mat*.74+p+tip
        a[:,9]=43
        m.chunks.append(a)
    return m

def porcelain():
    m=Mesh()
    celadon=(.48,.67,.60)
    def pottery(x,y,z,levels,col,tag):
        a=np.linspace(0,2*pi,97)
        m.grid([[(x+r*cos(t),y+h,z+r*sin(t)) for t in a] for h,r in levels],col,tag)
    for side in [-1,1]:
        kind=80 if side==1 else 90
        x=.183*side
        z=.027*side
        y=.79
        levels=[(0,.026),(.003,.028),(.008,.028),(.011,.024),(.013,.025),(.016,.034),(.020,.043),
          (.027,.050),(.036,.056),(.045,.061),(.056,.068),(.068,.075),(.074,.079),(.076,.079),(.0768,.0770),
          (.075,.075),(.067,.071),(.050,.059),(.033,.047),(.023,.034),(.022,.001)]
        pottery(x,y,z,levels,celadon,kind)
        pottery(x,y,z,[(.0745,.0793),(.0769,.079),(.077,.0765)],brass,kind+1)
        pottery(x,y,z,[(.0665,.071),(.0658,.069),(.0652,.062),(.0651,.002),(.0651,0)],(.63,.34,.08),kind+2)
        for k in range(18):
            a=k*2*pi/18
            pts=[]
            for u in np.linspace(0,1,24):
                t=sin(u*pi)
                r=.037+.028*t
                angle=a+.17*sin(u*2*pi)
                pts.append((x+r*cos(angle),y+.017+.036*t**1.38,z+r*sin(angle)))
            m.tube(pts,.00065,(.31,.53,.47),kind,4)
        # Palm, thumb and fingers curl around the foot, keeping the glaze visible.
        hand=Mesh()
        skin=(.62,.359,.23)
        hand.ellipsoid((.087,.026,.019),(.050,.026,.029),skin,kind+3,18)
        for i in range(4):
            dy=.040-i*.0096
            reach=[.008,-.006,.002,.017][i]
            tipz=.057-i*.005
            path=[(.091,dy-.006,.027),(.063,dy-.005,.038),(.045,dy-.002,.051-i*.002),(.030,dy+.004,tipz+.003),(reach,dy+.011,tipz)]
            u=np.linspace(0,4,16)
            rad=np.interp(u,[0,1,2,3,3.83,4],[.008,.0076,.0071,.0061,.005,.0016])
            hand.tube(CubicSpline(np.arange(5),path)(u),rad,skin,kind+3,12)
            hand.ellipsoid((reach+.006,dy+.010,tipz+.0048),(.0052,.003,.0013),(.85,.61,.45),kind+3,8)
        hand.tube([(.105,.035,-.005),(.083,.043,-.035),(.052,.052,-.051),(.032,.054,-.049)],[.016,.013,.010,.008],skin,kind+3,12)
        hand.tube([(.095,.027,.008),(.148,.034,.009),(.233,.045,.009)],[.028,.026,.033],skin,kind+3,12)
        robe=(.098,.285,.37) if side<0 else (.26,.244,.31)
        profile(hand,[(.126,.025,.052,.042),(.16,.022,.069,.065),(.26,.006,.083,.078),(.46,.03,.11,.126),(.96,.097,.128,.143)],
                robe,kind+4,42,.065,True)
        profile(hand,[(.145,.025,.064,.055),(.152,.025,.067,.058)],hemp,kind+4,40,.055,True)
        add(m,hand,(x,y,z),(side,1,side))
    # A long-spouted ewer rests on the low lacquer serving table.
    x,y,z=-.32,.79,-.304
    pottery(x,y,z,[(0,.051),(.014,.052),(.022,.049),(.04,.072),(.07,.092),(.113,.103),(.147,.096),(.184,.080),(.201,.049),(.23,.029),(.27,.024),(.29,.033),(.30,.032),(.306,.006)],celadon,100)
    m.tube([(x+.062,.884,z),(x+.113,.909,z),(x+.140,.968,z),(x+.148,1.020,z),(x+.182,1.071,z)],[.028,.024,.014,.010,.011],celadon,100,17)
    m.tube(CubicSpline(np.arange(5),[(x-.05,.865,z),(x-.134,.91,z),(x-.144,1.017,z),(x-.084,1.067,z),(x-.023,1.04,z)])(np.linspace(0,4,36)),.012,celadon,100,14)
    prism(m,(0,.746,-.062),(2.18,.081,1.24),(.281,.076,.034),101)
    return m
