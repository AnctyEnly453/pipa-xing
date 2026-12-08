"""Night gallery seen along its axis. Low individual tables leave a passage between guests."""
from models import Mesh
from capital import table,box,rod,jar,bowl,fruit,peony,bouquet,wood,red,ivory,jade,pink,gold
from places import pavilion
from landing import profile
import numpy as np
from math import sin,cos,pi
from stole import drape
from properties import goblet,wineTop,combPart
umber=(.362,.139,.066)
ochre=(.842,.395,.11)
blue=(.108,.246,.417)
light=(1.,.76,.35)

def lamp(m,x,z,y,r=.17):
    # Octagonal palace lanterns, coloured hems and tassels.
    n=8
    u=np.arange(n+1)*2*pi/n+.16
    rows=[]
    for height,w in [(-1.19,.53),(-.86,.94),(-.61,1.),(.78,1.),(1.09,.63)]:
        rows.append(np.stack([x+w*r*np.cos(u),np.full_like(u,y+height*r),z+w*r*np.sin(u)],axis=-1))
    m.grid(rows,light,385)
    for row in (rows[0],rows[1],rows[-2],rows[-1]):m.tube(row,.008,umber,350,5)
    for j in range(n):m.tube([row[j] for row in rows],.006,umber,350,5)
    rod(m,(x,y+r,z),(x,3.44,z),.008)
    m.tube([(x,y-r*1.2,z),(x,y-r*1.47,z),(x,y-r*2.16,z)],[.01,.018,.014],(.89,.162,.072),350,7)
def candle(m,x,y,z,height):
    m.tube([(x,y,z),(x,y+.041,z),(x,y+height,z)],[.040,.017,.009],gold,350,6)
    bowl(m,x,y+height,z,.051,ochre)
    m.tube([(x,y+height+.018,z),(x,y+height+.058,z),(x+.005,y+height+.088,z)],[.008,.009,.0003],light,386,6)
def post(m,x,z):
    rod(m,(x,0,z),(x,3.48,z),.117,umber)
    for h in (.13,.23,2.69,2.98):rod(m,(x,h,z),(x,h+.03,z),.122,gold)
    for a in [-1,1]:
        m.tube([(x,2.54,z),(x+.075*a,2.87,z),(x+.34*a,3.13,z),(x+a*.58,3.22,z)],.042,umber,350,8)
def cloth(m,x,z):
    m.grid([[(x+.56*s+.43*t,3.27-t*2.65,z+.035*sin(s*16.+t*3.)) for s in np.linspace(-.35,.35,16)] for t in np.linspace(0,1,17)],(.46,.088,.149),387)
def meal(m,x,z,i):
    table(m,x,.552,z,.65,.42)
    jar(m,x-.201,.556,z,.201,jade if i%3 else (.86,.692,.388))
    bowl(m,x+.037,.554,z+.112,.067,light)
    if i%3==0:fruit(m,x+.12,.554,z-.08,7)
    if i%2:candle(m,x+.18,.551,z-.11,.221)
def gallery():
    m=Mesh()
    box(m,(4,-.071,0),(24,.14,10.1),wood,358)
    # A woven runner follows the central aisle beneath the lanterns.
    box(m,(4,.001,0),(21,.003,1.37),(.473,.123,.166),384)
    for i,x in enumerate(np.arange(-5.5,16.,3.27)):
        rod(m,(x,3.32,-3.64),(x,3.32,3.64),.09)
        for side in (-1,1):
            post(m,x,side*3.25)
            lamp(m,x-.23,side*2.34,2.21+.17*sin(x),.144)
            lamp(m,x+.69,side*3.31,1.926,.092)
            cloth(m,x+.08,side*3.32)
            rod(m,(x,.69,side*3.33),(x+3.27,.69,side*3.33),.043,umber)
            if i%2:
                jar(m,x-.51,0,side*2.93,.638,blue)
                bouquet(m,x-.51,.577,side*2.93,.291,9)
        if i%2==1:lamp(m,x,0,2.72,.181)
    for z in (-2.89,-1.03,1.03,2.89):
        rod(m,(-6.5,3.38,z),(15.7,3.38,z),.071)
    for x in (-5.77,15.14):
        for j in range(9):
            z=(j-4)*.83
            box(m,(x,1.71,z),(.03,3.41,.797),(.133,.236,.319),388)
            lamp(m,x+(.48 if x<0 else -.48),z,2.39,.106)
    for j,x in enumerate(np.arange(-3,13,1.83)):
        for s in (-1,1):
            meal(m,x+(s<0)*.31,s*1.64,j+int(s>0))
    for j,x in enumerate((-9,-3.5,3.5,9.3,16.)):
        pavilion(m,x,-2.,-11-j%2,5.41,4.12,3.436)
        pavilion(m,x,-2.2,12+j%2,6.5,3.91,3.289)
    return m

def twigtree(m,x,y,z):
    rng=np.random.default_rng(int(x*500)%3003)
    def shoot(p,d,r,level):
        tip=p+d
        m.tube([p,p+d*.49+np.array([-.08,.09,.07])*np.linalg.norm(d),tip],[r,.78*r,r*.52],umber,350,6)
        if level:
            for j in range(2 if level!=3 else 3):
                v=d*.65+np.linalg.norm(d)*np.array([(.46 if j%2 else -.51),rng.uniform(-.27,.37),rng.uniform(-.32,.31)])
                shoot(tip,v,r*.54,level-1)
        if level<2:
            for k in range(14):
                q=p+rng.random()*d+rng.normal(size=3)*.053
                c=[(.961,.389,.426),(.997,.931,.863),(.992,.686,.685)][k%3]
                for a in np.arange(5)*1.257:
                    v=np.array([cos(a),sin(a),.24*cos(2*a)])
                    w=np.array([-sin(a),cos(a),.23])
                    m.grid([[q+.023*(t*v+s*sin(t*pi)*w*.51+[0,0,t*t*.40]) for s in (-1,1)] for t in (.01,.61,.99)],c,353)
    shoot(np.array([x,y,z]),np.array([-.34,.93,.04]),.083,4)
def courtyard():
    m=Mesh()
    box(m,(8,-.054,0),(21,.10,12),(.68,.51,.38),356)
    for x in (3.2,6.67,10.77,14.28):
        post(m,x,-2.36)
        lamp(m,x+.28,-2.07,2.18,.13)
        twigtree(m,x+.8,-.46,-2.68)
        twigtree(m,x+1.6,-.16,-4.34)
    for x in (1.3,6.4,12.2,18):
        pavilion(m,x,0,-11.,5.43,3.1,3.24)
    for x in (5.62,7.11,9.32,11.74):
        meal(m,x,-1.52,2)
    return m
def blossom():
    m=Mesh()
    for j in range(2):
        x=.081*j
        m.tube([(0,-.064,0),(.007,.06,.009),(x,.158-.049*j,0)],[.004,.003,.002],jade,350,7)
        peony(m,x,.159-.049*j,0,.057-.018*j,(.995,.557,.565) if j==0 else ivory)
        for s in (-1,1):
            m.grid([[(x+s*.067*t,.09+.029*t-.018*t*t,v*.017*sin(t*pi)) for v in (-1,1)] for t in np.linspace(.01,.99,8)],jade,353)
    return m
def silk():
    m=Mesh()
    # A length of gathered gauze runs in soft folds across a forearm.
    m.grid([[(u*.163+.006*sin(t*7),-.434*t+.023*sin(u*3.9)+.039*cos(u*17)*(.29+t),.039*sin(u*15.+t)+.10*t+.05*sin(t*3.9)) for u in np.linspace(-1,1,49)] for t in np.linspace(0,1,31)],(.89,.051,.137),389)
    m.grid([[(u*.156,.01+.026*sin(pi*t)+.022*sin(u*3.9),-.142*t+.035*sin(15.*u)) for u in np.linspace(-1,1,49)] for t in np.linspace(0,1,9)],(.89,.051,.137),389)
    return m
def cup():
    m=goblet()
    m.chunks.extend(wineTop().chunks)
    return m
def pearl():
    m=Mesh()
    for u in np.linspace(0,6.28,36):
        m.ellipsoid((.034*cos(u),-.087+.099*sin(u),0),(.007,.007,.007),ivory,370,5)
    return m
registry=dict(drape=drape,finial=lambda:combPart(False),gallery=gallery,courtyard=courtyard,blossom=blossom,silk=silk,cup=cup,pearl=pearl)
