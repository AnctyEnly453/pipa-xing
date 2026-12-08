from models import Mesh
from math import sin,cos,pi
import numpy as np
rose=(.783,.383,.357)
def worn():
    m=Mesh()
    for side in (-1,1):
        rows=[]
        for t in np.linspace(0.,1.,45):
            x=-.073+.206*sin(min(1.,t*2.41)*1.57)+.025*t
            y=.456+.013*sin(t*11.)-.46*t**1.78
            z=side*(.107+.032*cos(t*4.81))
            rows.append([(x+.006*sin(u*9.),y-.012*u,z+u*.039) for u in np.linspace(-1,1,9)])
        m.grid(rows,rose,394)
    return m
def left(m):
    rows=[]
    for t in np.linspace(0,1,43):
        z=-.385+.341*min(1,t/.64)
        y=.424-.247*max(0,(t-.606)/.394)
        rows.append([(-.532+.079*u+.028*cos(t*4.),y+.004*cos(u*10.),z+.006*sin(9*u+t*3.)) for u in np.linspace(-1,1,15)])
    m.grid(rows,rose,394)
