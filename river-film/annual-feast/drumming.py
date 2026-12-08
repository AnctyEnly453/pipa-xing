"""Rain on the exposed timber. Small impacts cluster around the strong beats."""
from models import Mesh
from voices import strokes,storm
from math import sin,cos,pi
import numpy as np
rng=np.random.default_rng(221)
g=rng.random((11900,6))
# Surface of the forward gunwale, at the outermost wooden moulding.
def rail(x):
    a=(x+.55)/5.9
    return .451+.65*a**4+.084*a**3+.005,1.62*(1-abs(a)**2.5)**.59
wet=[]
for event in strokes:
    if not (3.01<event.t<5.0):continue
    u=np.clip((event.t-3.17)/1.948,0.,1.)
    u=u*u*(3.-2*u)
    center=(-.752+1.38*u)*.82
    for j in range(10):
        x=center+rng.uniform(-.13,.13) if j==0 else center+rng.uniform(-.57,.57)
        t=event.t if j==0 else event.t+rng.uniform(-.04,.12)
        width=(1. if j==0 else rng.uniform(.30,.72))*(.41+.59*event.strength)
        wet.append((t,x,width,rng.random((18,4))))
def crowns():
    m=Mesh()
    for stamp,x,w,data in wet:
        y,z=rail(x)
        m.grid([[(np.cos(q),h,np.sin(q)) for q in np.linspace(0,2*np.pi,57)] for h in [0.,.5,1.]],(x,stamp,w),380)
    return m
def drops(s,absolute):
    bob=.018*sin(absolute*1.39)
    output=[]
    for t,x,w,params in wet:
        dt=s-t
        if dt<-.22 or dt>.34:continue
        h,z=rail(x)
        h+=bob
        if dt<0:
            output.append((x-.42*dt,h-3.78*dt,z,.0026*w,0.,0.))
        elif dt<.34:
            # Small lateral splash, as seen in a backlit close-up above wood.
            scale=.57+.52*w
            velocity=params[:,0]*.71+.21
            height=scale*velocity*dt-4.9*dt*dt
            for index in np.flatnonzero(height>-.003):
                p=params[index]
                dx=(p[1]-.55)*1.51*dt*scale
                dz=(p[2]-.51)*.68*dt
                output.append((x+dx,h+height[index],z+dz,(.00048+.0012*p[3]**3)*scale,13.,0.))
    return np.array(output) if output else None
def rain(s):
    amount=storm(s)
    count=int(360+11200*amount)
    pts=g[:count]
    near=pts[:,3]>.61
    z=np.where(near,1.397+.301*pts[:,2],-1.9-6.1*pts[:,2])
    x=(pts[:,0]*6.5-s*(.87+.23*pts[:,5]))%6.5-3.25
    y=(pts[:,1]*4.1-s*(3.81+pts[:,4]*1.55))%4.1
    length=np.where(near,.013+.010*pts[:,3],.034+.047*pts[:,3])
    return np.column_stack([x,y,z,length,np.full(count,3.),pts[:,3]])
