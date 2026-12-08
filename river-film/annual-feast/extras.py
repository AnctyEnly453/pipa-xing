import numpy as np
from models import Mesh
from landing import profile,add
from math import pi,cos,sin
def guest(dark=False,riding=False):
    m=Mesh()
    fabric=(.18,.141,.118) if dark else (.38,.163,.073)
    tag=66 if riding else 249
    hair=(.078,.050,.032)
    profile(m,[(.00,.008,.186,.18),(.173,.0,.137,.147),(.30,.041,.143,.171),(.40,.085,.131,.195),(.48,.102,.071,.076)],fabric,tag,18,.061)
    profile(m,[(.43,.103,.039,.049),(.53,.122,.058,.062),(.58,.123,.089,.077),(.68,.11,.092,.081),(.723,.087,.044,.048)],(.46,.227,.111),tag,18)
    profile(m,[(.627,.10,.108,.085),(.72,.093,.095,.079),(.77,.051,.059,.054),(.79,.06,.021,.018)],hair,tag,18)
    for s in [-1,1]:
        m.tube([(.04,.67,s*.032),(-.10,.621,s*.063),(-.24,.615,s*.092)],[.017,.012,.006],hair,tag,5)
        m.tube([(.067,.395,s*.142),(.079,.213,s*.205),(.269,.145,s*.121)],[.071,.077,.058],fabric,tag)
        m.ellipsoid((.314,.14,s*.111),(.054,.031,.031),(.48,.236,.135),tag,5)
        m.tube([(.04,.028,s*.111),(.18,-.12,s*.263),(.23,-.271,s*.317),(.045,-.557,s*.369)],[.112,.109,.09,.051],fabric,tag)
        m.tube([(.134,-.451,s*.347),(.024,-.645,s*.362),(.135,-.66,s*.364)],[.066,.049,.024],hair,tag)
    return m
def rider():
    from mount import horse
    m=horse()
    add(m,guest(riding=True),(-.18,1.48,0))
    m.grid([[(-.19-1.46*t,1.92-.404*t+s*.19*t+.042*cos(t*5.),.032+s*.103) for s in np.linspace(-1,1,6)] for t in np.linspace(0,1,39)],(.391,.039,.025),67)
    return m
def audience():
    m=Mesh()
    guy=guest(True)
    for x,z in [(-2.04,1.24),(-1.46,2.0),(-2.59,2.83),(1.23,1.96),(2.18,1.19),(2.56,2.65),(-1.2,3.85),(.91,4.56)]:
        add(m,guy,(x,.74,z),(-1 if x>0 else 1,1,1),249)
    return m
def crystal():
    m=Mesh()
    for j in range(13):
        y=-.715+(j*.37)%.86
        x=(j%4-1.5)*.062
        p=np.array([x,y,.088])
        L=.011+.021*(.5+.5*sin(j*6.12))
        for i in range(6):
            a=i*2*pi/6+.17*j
            d=np.array([cos(a),sin(a),.18])
            m.tube([p,p+d*L],[.00139,.0004],(.78,.93,1),221,4)
            for t in [.45,.70]:
                for side in [-1,1]:
                    v=np.array([cos(a+side*.82),sin(a+side*.82),.11])
                    m.tube([p+d*L*t,p+d*L*t+v*L*.24],[.0009,.00015],(.75,.91,1),221,4)
    return m
