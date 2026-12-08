"""Separate constructed sets for the lane, garden school, theatre and feast."""
import numpy as np
from math import pi,sin,cos
from models import Mesh
from landing import prism,profile,add
from places import pavilion,lantern
from company import gold,red,ivory,ink
wood=(.36,.17,.09)
cedar=(.56,.29,.128)
jade=(.14,.55,.454)
cream=(.92,.78,.58)
pink=(.96,.31,.34)
rng=np.random.default_rng(712)
def box(m,pos,sz,col=wood,kind=350):
    prism(m,pos,sz,col,kind)
def rod(m,p,q,r,c=wood):
    m.tube([p,q],r,c,350,8)
def table(m,x,y,z,w,d):
    box(m,(x,y-.04,z),(w,.08,d))
    box(m,(x,y-.026,z),(w+.006,.008,d+.006),gold)
    for i in (-1,1):
        for j in (-1,1):box(m,(x+i*(w*.5-.057),y*.5,z+j*(d*.5-.052)),(.047,y,.048),wood)
def jar(m,x,y,z,h,c):
    a=Mesh()
    profile(a,[(0,0,.22,.22),(.14,0,.29,.29),(.54,0,.35,.35),(.74,0,.29,.29),(.84,0,.17,.17),(.99,0,.16,.16),(1.02,0,.19,.19)],c,352,12)
    add(m,a,(x,y,z),(h,h,h))
def bowl(m,x,y,z,r=.15,c=jade):
    a=np.linspace(0,2*pi,20)
    m.grid([[(x+w*r*cos(t),y+h*r,z+w*r*sin(t)) for t in a] for h,w in [(0,.29),(.12,.43),(.30,.74),(.56,1.),(.58,.98),(.49,.78),(.20,.01)]],c,352)
def fruit(m,x,y,z,n=17):
    bowl(m,x,y,z,.17)
    for i in range(n):
        a=i*2.4
        r=.12*(i/n)**.6
        m.ellipsoid((x+r*cos(a),y+.157-r*.68,z+r*sin(a)),(.035,.03,.032),[(1.,.473,.043),(.97,.60,.105),(.84,.228,.063)][i%3],350,5)
def peony(m,x,y,z,r,color):
    # Cupped petals, with lighter tips on the upper tiers.
    for ring in range(3):
        radius=r*(1.-ring*.29)
        for j in range(6-ring):
            a=j*6.28/(6-ring)+ring*1.31
            m.grid([[(x+u*radius*cos(a+v*.64),y+r*(.14*ring+.52*u*u-.12*v*v+.12*cos(j*3.)),z+u*radius*sin(a+v*.64)) for v in (-1,0,1)] for u in (.12,.63,1.)],
                   np.array(color)*(.76+.13*ring),353)
def bouquet(m,x,y,z,r,n):
    for i in range(n):
        a=i*2.4
        rad=r*(i/n)**.5
        p=np.array([x+rad*cos(a),y+.20+r*.82-rad*.67+.081*sin(i*9.),z+rad*sin(a)])
        m.tube([[x,y,z],p],.005,jade,350,4)
        peony(m,*p,.069,[pink,(.97,.85,.76),(.73,.083,.16),(1.,.628,.34)][i%4])
        for s in [-1,1]:
            q=p-[0,.076,0]
            m.grid([[q+[s*u*.103,.032*sin(u*3.4),v*.027*sin(u*pi)] for v in [-1,0,1]] for u in [.01,.55,.99]],jade,353)
def flowerCart():
    m=Mesh()
    box(m,(0,.53,0),(1.31,.22,.61),cedar)
    for z in (-.344,.344):
        a=np.linspace(0,2*pi,35)
        m.tube([(.328*cos(t),.34+.328*sin(t),z) for t in a],.021,wood,350,6)
        for t in np.arange(10)*.628:
            m.tube([[0,.34,z],[.32*cos(t),.34+.32*sin(t),z]],.012,cedar,354,5)
        rod(m,(.45,.54,z*.68),(1.14,.89,z*.68),.02)
    for j in range(3):
        jar(m,j*.43-.43,.641,0,.25,(.468,.30,.13))
        bouquet(m,j*.43-.43,.855,0,.29,17)
    return m
def lane():
    m=Mesh()
    box(m,(0,-.032,0),(90,.06,36),(.68,.54,.424),356)
    for i,x in enumerate(np.arange(-28,22,5.1)):
        h=[2.98,4.1,3.52,3.19][i%4]
        pavilion(m,x,0,-4.8,4.81,3.6,h)
        if i%3!=1:pavilion(m,x,h*.78,-5.1,4.75,3.45,2.72,False)
        if x<-8 or x>9:pavilion(m,x,0,4.7,5.,3.7,3.9)
    for j in range(5):pavilion(m,-25,2.15*j,-.4,6.-j*.7,4.8-j*.6,2.6,False)
    for i,x in enumerate([-17,-13,-9,-5.9,-2.79,.23,5.8,9.1]):
        c=[(.88,.375,.168),(.23,.51,.42),(.9,.69,.319),(.425,.42,.67)][i%4]
        for s in [-1,1]:rod(m,(x+1.33*s,0,-1.08),(x+1.33*s,2.27,-1.08),.025)
        m.grid([[(x+u*1.38,2.73-.62*v-.12*sin(v*pi)-.09*cos(u*pi*.5),-3.1+2.12*v) for v in [0,.25,.55,.86,1.]] for u in np.linspace(-1,1,19)],c,355)
        for j in range(9):box(m,(x-1.20+.30*j,1.94+.064*abs(j-4)/4,-.98),(.281,.22,.013),c,355)
        table(m,x,.78,-1.32,2.37,.58)
        for j in range(5):
            px=x-.94+.45*j
            if i%3==1:
                jar(m,px,.784,-1.27,.312,jade if j%2 else (.71,.37,.22))
                if j%2==0:bouquet(m,px,1.03,-1.27,.21,7)
            elif i%3==0:fruit(m,px,.79,-1.27)
            else:
                for k in range(j%3+2):
                    m.tube([(px,.843+k*.087,-1.65),(px,.843+k*.087,-.99)],.048,[pink,ivory,jade][(k+j)%3],350,11)
        # Individually lettered shop banners.
        box(m,(x+1.07,1.71,-.942),(.306,.849,.016),cream,360+i%3)
    for x in [-17,-10,-5,3.5,9.]:
        rod(m,(x,3.26,-3.8),(x,3.26,4.3),.009)
        for z in np.arange(-2.5,4.1,.94):lantern(m,x,2.82+.09*cos(z),z)
    return m
def leaves(m,x,y,z,k=280):
    r=np.random.default_rng(41)
    for a in range(k):
        t=r.uniform(0,2*pi)
        v=r.uniform(0,1)**.47
        p=np.array([x+1.56*v*cos(t),y+v*.62*sin(t)+.22*r.normal(),z+.52*r.normal()])
        m.grid([[p+[.117*u,.11*u+.033*w*sin(pi*u),.021*w] for w in (-1,1)] for u in (.0,.53,1.)],[(.41,.62,.22),(.26,.48,.206),(.63,.729,.269)][a%3],353)
def garden():
    m=Mesh()
    box(m,(0,-.04,0),(24,.08,17),(.78,.68,.54),356)
    # Lime wall with a round opening looking into the grove.
    x=-.35;r=1.34
    for s in [-1,1]:
        m.grid([[(x+s*d,y,-2.08) for d in [np.sqrt(max(0,r*r-(y-1.34)**2)),8.]] for y in np.linspace(0,3.6,87)],(.959,.877,.701),357)
    m.tube([(x+r*cos(u),1.34+r*sin(u),-2.054) for u in np.linspace(0,2*pi,96)],.065,(.28,.30,.26),350)
    for i in range(34):
        px=-4.4+i*.26
        rod(m,(px,0,-3.72),(px+.53*sin(4*i),4.87,-3.79),.029,(.235,.492,.265))
    for p in [(-1.5,1.36,-3.9),(.53,1.51,-4.1),(-.54,2.27,-4.3),(1.32,2.77,-4.4),(-2.3,2.51,.8)]:
        leaves(m,*p)
    for x in [-2.75,2.8]:
        rod(m,(x,0,-.67),(x,4,-.67),.116,cedar)
        jar(m,x,0,-1.36,.62,jade)
        bouquet(m,x,.59,-1.36,.36,11)
    table(m,-.53,.69,.32,.89,.45)
    for x in [-.88,-.83,-.78]:
        m.tube([(x,.72,.16),(x+.033,.72,.47)],.023,ivory,350)
    return m
def theatre():
    m=Mesh()
    for x in [-2.2,-1.3,-.4,.5,1.4,2.3]:
        box(m,(x,1.74,-6.27),(.87,2.65,.028),(.239,.364,.397),359)
        lantern(m,x,2.19,-5.77)

    box(m,(0,-.093,.0),(18,.18,22),wood,358)
    box(m,(0,.196,-.89),(7.6,.407,3.81),(.53,.238,.123),358)
    for x in np.arange(-6,6.5,1.73):
        rod(m,(x,0,8.12),(x,6.3,8.12),.088,red)
        for j in (1.33,4.27):box(m,(x+.81,j,8.27),(1.49,1.91,.05),(.591,.354,.188),233)
        lantern(m,x,2.32,6.8)
        lantern(m,x,4.92,6.96)
    for x in [-4.97,4.97]:
        for z in np.arange(-1,9,2.2):
            rod(m,(x,0,z),(x,5.67,z),.108,red)
            lantern(m,x*.92,2.59,z)
    box(m,(0,2.74,7.72),(14,.17,2.42))
    for x in np.arange(-6,6,.26):rod(m,(x,2.75,6.51),(x,3.45,6.51),.024,red)
    rod(m,(-7,3.45,6.51),(7,3.45,6.51),.039,gold)
    for x in (-2.1,0,2.1):
        table(m,x,.68,2.42,1.82,.403)
        jar(m,x+.52,.682,2.4,.227,jade)
        bowl(m,x+.31,.682,2.4,.072)
    for s in [-1,1]:
        m.grid([[(s*u*3.81,.412+v*3.79,.799+.073*cos(37*u)) for v in np.linspace(0,1,24)] for u in np.linspace(.006,1.,85)],(.476,.034,.084),363+(s>0))
    for x in (-2.2,2.2):lantern(m,x,2.65,.45)
    return m
def dressing():
    m=Mesh()
    for i in range(8):
        x=(i-3.5)*.78
        box(m,(x,1.032,-.97),(.777,2.064,.05),ink)
        box(m,(x,1.03,-.938),(.737,1.97,.019),(.257,.526,.46),359)
    table(m,-.163,1.02,.34,1.43,.39)
    for x in [-.25,-.11,.005]:jar(m,x,1.024,.29,.067,pink)
    jar(m,-.69,1.021,.25,.23,jade)
    bouquet(m,-.69,1.22,.25,.169,8)
    for x in [-1.48,1.45]:lantern(m,x,1.85,-.38)
    return m
def terrace():
    m=Mesh()
    box(m,(0,-.066,0),(13,.13,6.56),(.386,.14,.078),358)
    for x in np.arange(-6,6.5,.31):
        rod(m,(x,0,-2.85),(x,.81,-2.85),.025,red)
    rod(m,(-6,.81,-2.85),(6,.81,-2.85),.051,red)
    for x in [-3.8,3.8]:
        rod(m,(x,0,-.47),(x,4.2,-.47),.115,wood)
        lantern(m,x,2.72,-.33)
    for z in [-1.75,-4.7]:
        m.tube([(x,2.69+.083*x*x,z) for x in np.linspace(-5,5,28)],.011,wood,350,5)
        for j,x in enumerate(np.arange(-4.3,4.5,.91)):lantern(m,x,2.25+.083*x*x+.058*cos(j),z)
    for x in [-12,-6,1,9,15]:pavilion(m,x,-2.24,-14.-cos(x)*3,5.1,4.,3.52)
    for x in [-2.35,2.27]:
        table(m,x,.69,.05,1.39,.58)
        fruit(m,x,.692,.05)
        jar(m,x+.41,.692,.08,.29,jade)
    table(m,.782,.98,.342,.948,.449)
    fruit(m,1.031,.982,.364)
    jar(m,1.176,.981,.209,.229,jade)
    for x in [-2.08,1.92]:
        jar(m,x,.0,-1.94,.59,(.277,.46,.61))
        bouquet(m,x,.583,-1.94,.51,17)
    return m
