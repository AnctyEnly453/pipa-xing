"""A trailing gauze stole supported at the back of the shoulders."""
from models import Mesh
from math import sin,cos,pi
import numpy as np
def drape():
    m=Mesh()
    gold=(.98,.615,.359)
    for side in [-1,1]:
        length=.74 if side==1 else .58
        rows=[]
        for t in np.linspace(0,1,56):
            x=-.007-length*(t**1.59)
            y=.443-.54*t+.073*sin(5.91*t)
            z=(.113+.074*sin(pi*t))*side+.041*sin(t*6.7)
            rows.append([(x+.023*w,y+.039*w*cos(t*5.6),z+.052*w*sin(t*5.6)) for w in np.linspace(-1,1,8)])
        m.grid(rows,gold,390)
    return m
