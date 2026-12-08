import numpy as np
from math import sin,cos,pi
from models import Mesh
from capital import gold,ivory,ink,red,jade,pink
from landing import profile

def satchel():
    m=Mesh()
    c=(.147,.279,.362)
    profile(m,[(-.15,-.224,.008,.043),(-.098,-.202,.054,.127),(.046,-.181,.068,.151),(.241,-.155,.058,.065),(.358,-.147,.031,.037),(.767,-.18,.032,.03),(.81,-.196,.012,.024)],c,355,25,.024)
    for y in [.25,.567,.742]:
        m.tube([(-.166,y,0),(-.166,y+.012,0)],.047,(.721,.338,.174),350,10)
    path=[(-.16,.291,.03),(-.08,.437,.106),(0,.464,.117),(.106,.342,.085),(.126,.25,.001),(.117,.109,-.113),(-.173,.009,-.093)]
    m.grid([[np.array(p)+[.005,0,w*.018] for w in (-1,1)] for p in path],(.256,.139,.093),355)
    return m
def baton():
    m=Mesh()
    m.tube([(-.055,0,0),(.019,0,0),(.194,0,0)],[.012,.010,.005],(.79,.398,.135),350,10)
    m.tube([(.178,0,0),(.193,0,0)],.006,ivory,350,9)
    return m
def fan():
    m=Mesh()
    m.tube([(0,-.084,0),(0,.226,0)],.0064,cedar,350)
    t=np.linspace(0,2*pi,49)
    circle=lambda r:[(r*cos(a),.209+1.08*r*sin(a),0) for a in t]
    m.grid([circle(.001),circle(.121)],(.99,.81,.54),376)
    m.tube(circle(.121),.0039,gold,350,6)
    return m
cedar=(.375,.176,.091)
def bolt(j):
    m=Mesh()
    c=[(.904,.109,.18),(.916,.264,.182),(.719,.087,.209)][j]
    x=.226 if j==0 else .202-j*.01
    m.tube([(-x,0,0),(x,0,0)],.039,c,369,36)
    for s in (-1,1):
        paths=np.linspace(0,2*pi,37)
        m.grid([[(s*x,r*cos(a),r*sin(a)) for a in paths] for r in (.001,.039)],(.91,.45,.284),375)
        m.tube([(s*(x-.027),0,0),(s*(x-.020),0,0)],.0397,gold,370,32)
    length=[.32,.177,.16][j]
    # Loose ends of cloth hang from the bolts. Only the bottom bolt spills long.
    m.grid([[(u*x*(1.-.32*v)-.086*v,-length*v,-.035+.017*sin(pi*v)+.018*v*cos(u*13.2+v*2.0)) for u in np.linspace(-1.,1.,46)] for v in np.linspace(0,1,25)],c,366+j)
    return m
def combPart(end):
    m=Mesh()
    lo,hi=(-.213,-.112) if end else (-.112,.019)
    silver=(.837,.872,.914)
    m.tube([(lo,0,0),(hi,0,0)],.007,silver,370,9)
    for x in np.arange(lo+.003,hi,.0054):
        if x<-.021:m.tube([(x,0,0),(x-.001,-.026,0)],[.0024,.0007],silver,370,6)
    for x in np.arange(lo+.011,hi-.008,.026):
        m.tube([(x-.014,.001,0),(x-.008,.012,0),(x,.017,.001),(x+.009,.011,0),(x+.011,0,0)],.0018,gold,370,6)
        m.ellipsoid((x,.014,.002),(.004,.004,.004),jade,352,8)
    return m
def goblet():
    m=Mesh()
    gold2=(.943,.643,.293)
    a=np.linspace(0,2*pi,49)
    pairs=[(.001,.036),(.007,.038),(.014,.022),(.019,.013),(.045,.010),(.056,.021),(.069,.049),(.083,.064),(.113,.077),(.123,.081),(.122,.076),(.098,.061),(.072,.005)]
    m.grid([[(r*cos(t),y,r*sin(t)) for t in a] for y,r in pairs],gold2,371)
    for y,r in [(.006,.038),(.12,.08),(.109,.076),(.068,.047)]:
        m.tube([(r*cos(t),y,r*sin(t)) for t in a],.002,ivory,370)
    return m
def wineTop():
    m=Mesh()
    m.grid([[(r*cos(t),.107,r*sin(t)) for t in np.linspace(0,2*pi,39)] for r in (.001,.069)],(.486,.064,.103),372)
    return m
def wine():
    # Emission time and lateral strip coordinate, evaluated analytically in the vertex shader.
    m=Mesh()
    for j in range(3):
        m.grid([[(u,v,j) for v in np.linspace(-1,1,9)] for u in np.linspace(0,.21,55)],(.718,.112,.109),373)
    rng=np.random.default_rng(7)
    for j in range(131):
        v=rng.random(3)
        m.ellipsoid((0,0,0),(.001+rng.random()*.004,)*3,v,374,4)
    return m
registry=dict(satchel=satchel,baton=baton,fan=fan,goblet=goblet,wineTop=wineTop,
    combEnd=lambda:combPart(True),combHandle=lambda:combPart(False),wine=wine,
    bolt0=lambda:bolt(0),bolt1=lambda:bolt(1),bolt2=lambda:bolt(2))
