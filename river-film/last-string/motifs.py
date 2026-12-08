from models import Mesh,unit
from landing import profile,prism,add
import numpy as np
from math import pi,sin,cos
from scipy.interpolate import PchipInterpolator
gold=(.84,.56,.247)
red=(.73,.039,.032)
silver=(.53,.62,.73)
wood=(.23,.09,.046)
def vessel():
    m=Mesh()
    y=[0,.025,.058,.08,.15,.31,.42,.54,.63,.71,.78,.94,1.033,1.064,1.08]
    width=[.154,.153,.111,.115,.193,.247,.235,.167,.093,.061,.051,.043,.079,.088,.087]
    fn=PchipInterpolator(y,width)
    rings=np.linspace(0,1.08,10)
    def point(i,j,u,v):
        h=(i+u)*.12
        a=(j+v)*2*pi/17
        h+=.014*sin(11*a+8*h)*sin(pi*h/1.08)+.025*sin(5*a-17*h)*sin(pi*h/1.08)
        a+=.08*sin(17*h+a*4.)+.12*h
        r=fn(h)
        return (r*cos(a),.32+h,r*sin(a))
    for i in range(9):
        for j in range(17):
            tag=400+i*17+j
            m.grid([[point(i,j,u,v) for v in np.linspace(.003,.997,5)] for u in np.linspace(.001,.999,7)],silver,tag)
    return m
def splash():
    m=Mesh()
    for layer in range(4):
        m.grid([[(cos(a),h,sin(a)) for a in np.linspace(0,2*pi,131)] for h in np.linspace(0,1,25)],silver,210+layer)
    return m
def silks():
    m=Mesh()
    for s in [-1,1]:
        m.grid([[(s*u*3.+.073*sin(v*7.)+.03*sin(v*21.)+.32*v, v+1.,.041*sin(u*8.7+.4*v)) for u in np.linspace(0,1,226)] for v in np.linspace(-.85,.85,132)],red,214+(s==1))
    rng=np.random.default_rng(12)
    for i in range(190):
        y=rng.uniform(-.85,.85)
        s=rng.choice([-1,1])
        x=.073*sin(y*7.)+.03*sin(y*21.)+.32*y
        p=np.array([x,y+1.,0.])
        m.tube([p,p+[-.07*s,.006,.01],p+[-.233*s*rng.random(),-.043*rng.random(),.026]],[.002,.0013,.0002],gold if i%7==0 else red,322+(s==1),4)
    return m
def ribbons():
    m=Mesh()
    for k in range(9):
        m.grid([[(x,1.+.28*k+.16*sin(1.4*x+k)+w*(.12+.04*cos(k)),k*.32+.24*sin(x*.66+k)) for w in np.linspace(-1,1,8)] for x in np.linspace(-10.,10.,111)],red if k%3 else (.96,.48,.135),216)
    return m
def plum():
    m=Mesh()
    rng=np.random.default_rng(214)
    def branch(p,d,l,r,count):
        bend=rng.normal(size=3)*.19
        q=p+(d+bend)*l*.48
        end=p+d*l
        m.tube([p,q,end],[r,r*.66,r*.41],wood,217,7)
        if count:
            for side in [-1,1]:
                v=unit(d+np.array([rng.uniform(-.36,.36),side*rng.uniform(.23,.65),rng.uniform(-.42,.42)]))
                branch(end,v,l*rng.uniform(.57,.83),r*.54,count-1)
        if count<3:
            for i in range(4):
                t=rng.uniform(.06,1.)
                c=p*(1-t)+end*t
                rad=rng.uniform(.023,.049)
                color=rng.choice([(.98,.64,.59),(.94,.40,.39),(.98,.84,.72),(.8,.19,.26)])
                for j in range(5):
                    a=j*1.26+i
                    u=np.array([cos(a),sin(a),.20*sin(a+2.13)])
                    v=np.array([-sin(a),cos(a),.41*sin(a)])
                    m.grid([[c+rad*(t*u+.51*w*sin(t*pi)*v+[0,0,t*t*.5]) for w in [-1,0,1]] for t in [.02,.36,.74,.98]],color,218)
                m.ellipsoid(c+[0,0,.007],(.007,.007,.007),gold,218,3)
    branch(np.array([-3.2,.0,-.24]),unit([1,.52,0]),1.47,.084,5)
    branch(np.array([3.62,2.4,-1.25]),unit([-1,-.19,0]),1.25,.072,5)
    return m
def oriole():
    m=Mesh()
    yellow=(1.,.616,.048)
    black=(.117,.068,.058)
    profile(m,[(-.152,-.021,.008,.008),(-.086,.0,.039,.032),(-.01,.016,.054,.045),(.055,.044,.038,.034),(.080,.060,.037,.033),(.108,.051,.025,.026),(.123,.044,.002,.005)],yellow,219,horizontal=True)
    m.tube([(.102,.046,0),(.153,.040,0)],[.014,.001],(.63,.192,.072),219)
    for s in [-1,1]:
        m.tube([(.111,.055,s*.019),(.088,.064,s*.032),(.064,.055,s*.032),(.039,.058,s*.029)],[.003,.006,.006,.003],black,219,6)
        m.ellipsoid((.091,.065,s*.030),(.008,.007,.006),black,219,7)
        for i in range(9):
            a=-.011*i
            m.grid([[(a-.12*t*t+.068*t-.105*t+.014*w*sin(pi*t),.036+.009*sin(t*3.),s*(.028+.213*t*(1.-.039*i))) for w in [-1,1]] for t in np.linspace(.01,.999,13)],black if i%6 else yellow,220)
        m.grid([[(-.104-.147*t,.006-.034*t,s*(.016+t*.019)+w*.015*(1.-t*.47)) for w in [-1,1]] for t in np.linspace(0,1,5)],black,219)
    return m
def ice():
    m=Mesh()
    rng=np.random.default_rng(206)
    # Long crystalline needles attached to the four strings of the full-sized instrument.
    for i in range(172):
        k=i%4
        y=-.79+rng.random()*1.27
        x=(k-1.5)*.066*(1.-.61*(y+.90)/3.29)
        p=np.array([x,y,.086])
        d=unit([rng.uniform(-1.,.5),rng.uniform(-.66,.89),rng.uniform(.12,1.)])
        h=.008+.095*rng.random()**3
        m.tube([p,p+d*h*.32,p+d*h],[.0015,.0034+rng.random()*.006,.0002],silver,221,5)
    return m
def mirror():
    m=Mesh()
    bronze=(.72,.436,.176)
    c=np.array([0,1.05,0])
    a=np.linspace(0,2*pi,149)
    def circle(r,z):return [(r*cos(t),1.05+r*sin(t),z) for t in a]
    m.grid([circle(r,-.008) for r in [.00001,.367]],bronze,222)
    for r,d in [(.365,.019),(.389,.007),(.405,.013),(.420,.007)]:
        m.tube(circle(r,.001),d,bronze,223,7)
    for i in range(126):
        t=i*2*pi/126
        m.ellipsoid(c+[.392*cos(t),.392*sin(t),.014],(.006,.006,.004),gold,223,4)
    for s in [-1,1]:
        m.tube([(s*.19,.36,0),(s*.21,.63,0),(s*.39,.781,0),(s*.43,1.04,0)],[.026,.029,.023,.016],wood,223,16)
        for k in range(3):
            p=c+[s*(.45-k*.019),-.21-.034*k,-.01]
            m.tube([p+np.array([s*.041*(1.-t)*cos(t*6.1),.054*(1.-t)*sin(t*6.),0]) for t in np.linspace(0,1,21)],.006,gold,223)
    prism(m,(0,.38,0),(.86,.06,.27),wood,224)
    prism(m,(0,.318,0),(5.,.11,1.75),wood,224)
    return m
def hairpin():
    m=Mesh()
    base=np.array([0,1.,0])
    m.tube([[-.54,.77,0],[.05,1.026,0]],[.003,.014],gold,225,12)
    for s in [-1,1]:
        for i in range(12):
            u=i/12.
            # Spread wings of a chased gilt phoenix.
            m.tube([base,base+[s*.074,.031,.01],base+[s*(.181-.059*u),.054+.092*u,.006],base+[s*(.294-.075*u),.164+.108*u,.0]],[.003,.009,.008,.0007],gold,225,7)
        for j in range(5):
            p=base+[s*(.085+j*.023),.05+j*.015,.002]
            length=.14+.033*j
            m.tube([p,p+[0,-length,0]],.0018,gold,225,5)
            m.ellipsoid(p+[0,-length,0],(.009,.016,.010),(.811,.84,.661),225,7)
    m.tube([base,base+[.061,.022,.01],base+[.038,.105,0],base+[.075,.128,0],base+[.114,.122,0]],[.020,.023,.012,.017,.001],gold,225,9)
    m.ellipsoid(base,(.026,.031,.018),(.18,.587,.48),225)
    return m
def paper():
    m=Mesh()
    # Desk in the poet's exile cottage; the finished poem fills the last leaf.
    prism(m,(0,.39,0),(4.3,.10,2.2),wood,224)
    m.grid([[(x,.453+.017*(abs(x)/1.2)**7,z) for x in np.linspace(-1.19,1.20,34)] for z in [-.56,.56]],(.84,.71,.51),226)
    for x in [-1.18,1.18]:
        m.tube([(x,.482,-.59),(x,.482,.59)],.042,(.72,.571,.379),227,19)
        m.tube([(x,.485,-.69),(x,.485,.69)],.02,wood,224,15)
    m.ellipsoid((.82,.474,-.37),(.154,.037,.092),(.075,.084,.095),227)
    m.tube([(0.,.45,0),(.008,.47,-.003),(.041,.589,-.041)],[.002,.019,.012],(.127,.058,.028),228,17)
    m.tube([(.041,.575,-.038),(.24,1.55,-.38)],[.014,.02],(.461,.23,.083),228,15)
    return m
def blueSilk():
    m=Mesh()
    m.grid([[(x,1.+y,.055*sin(x*9.+y*1.65)+.020*cos(x*17.-y)) for x in np.linspace(-2.,2.,133)] for y in np.linspace(-1.3,1.3,47)],(.122,.278,.427),229)
    return m
