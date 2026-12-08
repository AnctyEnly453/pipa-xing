import numpy as np
from models import Mesh, unit
from math import pi, sin, cos

def reedbank():
    m=Mesh()
    rng=np.random.default_rng(512)
    for cx,cz,num in [(-4.89,6.84,30),(-5.85,6.15,22),(.40,7.18,13)]:
        for _ in range(num):
            p=np.array([cx+rng.uniform(-.54,.54),-.050,cz+rng.uniform(-.31,.31)])
            h=rng.uniform(.69,1.54) if cx<-2 else rng.uniform(.83,1.2)
            bow=rng.uniform(-.12,.38)
            stem=[p+[bow*t*t,h*t,.03*sin(t*3.)] for t in np.linspace(0,1,14)]
            m.tube(stem,np.linspace(.006,.0028,14),(.51,.335,.159),33,4)
            for j in range(4):
                base=stem[j+1]
                bend=rng.uniform(-.55,.57)
                rise=rng.uniform(.39,.88)
                m.grid([[base+[bend*t+.017*s*sin(pi*t),rise*t*(1.9-1.43*t),.12*t+.011*s*sin(pi*t)] for s in [-1,1]] for t in np.linspace(.001,.999,15)],(.49,.293,.118),33)
            length=rng.uniform(.19,.34)
            axis=unit([bow+.49,1.,-.02])
            for j in range(116):
                t=rng.uniform(0,.94)
                a=rng.uniform(0,6.28)
                frizz=rng.uniform(.34,1.)*(.019*(1-t)**.52+.012)
                base=stem[-1]+length*(t*axis+[.36*t*t,-.18*t*t,0])
                side=frizz*np.array([cos(a),-axis[0]*cos(a),sin(a)])
                end=base+axis*length*rng.uniform(.096,.28)+side
                m.tube([base,base*.5+end*.5+side*.22,end],[.001,.0032,.00022],(.85,.75,.54),34,3)
    return m
