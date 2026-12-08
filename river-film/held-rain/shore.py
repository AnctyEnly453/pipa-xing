from models import Mesh,unit
import numpy as np
from math import sin,cos,pi
import random

def shore():
    m=Mesh()
    rand=random.Random(924)
    R=rand.uniform
    def leaf(pos,length):
        axis=unit([R(-1,1),R(-1,.30),R(-.55,.55)])
        ortho=unit(np.cross(axis,[R(-.6,.6),.1,1]))
        c=rand.choice([(.61,.053,.027),(.79,.082,.026),(.41,.025,.025),(.95,.208,.044),(.56,.037,.044)])
        shape=[(0,0),(-.38,.06),(-.26,.18),(-.57,.39),(-.27,.32),(-.36,.73),(-.14,.47),(0,1),(.12,.47),(.4,.75),(.29,.32),(.58,.40),(.24,.14),(.40,.056),(0,0)]
        points=np.array([pos+length*(ortho*x+axis*y+[0,0,.12*y*y]) for x,y in shape])
        center=pos+axis*length*.25
        normal=unit(np.cross(axis,ortho))
        tri=np.empty((len(shape)-1,3,10),np.float32)
        tri[:,0,:3]=center
        tri[:,1,:3]=points[:-1]
        tri[:,2,:3]=points[1:]
        tri[:,:,3:6]=normal
        tri[:,:,6:9]=c
        tri[:,0,6:9]*=1.2
        tri[:,:,9]=32
        m.chunks.append(tri.reshape(-1,10))
    def branch(p,d,length,r,count):
        q=p+d*length*.52+np.array([0,R(-.1,.1),0])*length
        end=p+d*length
        m.tube([p,q,end],[r,.71*r,.49*r],(.19,.11,.085),31,6)
        if count:
            for side in [-1,1]:
                axis=unit(d+np.array([R(-.36,.36),side*R(.23,.77),R(-.5,.5)]))
                branch(end,axis,length*R(.55,.82),r*.57,count-1)
        if count<3:
            for j in range(rand.randint(5,12)):
                leaf(p+(end-p)*R(.1,1)+np.array([R(-.05,.05),R(-.05,.05),R(-.05,.05)]),R(.095,.24))
    for x,y,z,d,l in [(-10.15,5.15,7,[1,-.06,.08],2.02),(-10.7,5.45,7,[1,-.04,-.18],2.75),(12.75,5.5,4,[-1,-.04,.17],1.74),
                       (-14,7,12,[1,-.20,.14],2.82)]:
        branch(np.array([x,y,z]),unit(d),l,.184,6)
    # Pampas grass: seed-bearing panicles, thin backlit awns and arcing blades.
    for cx,cz,height in [(-7.9,6,1.48),(5.45,6,1.55),(-6.3,10,1.5),(3.35,10.7,1.26),(-5.8,13,1.12),
                         (-8,1,1.15),(7.7,2.5,1.35),(-9.3,4.5,.62)]:
        for j in range(36):
            p=np.array([cx+R(-1.18,1.18),-.12,cz+R(-.55,.55)])
            h=height*R(.4,1.33)
            tilt=R(-.62,.17)
            path=[p+np.array([tilt*h*t*t,h*t,.06*t]) for t in np.linspace(0,1,6)]
            m.tube(path,np.linspace(.009,.003,6),(.43,.31,.14),33,4)
            v=unit([tilt*2.2-.22,1,.06])
            length=h*R(.23,.36)
            for k in range(19):
                t=R(0,.9)
                start=path[-1]+v*length*t
                finish=start+length*(v*R(.14,.36)+np.array([R(-.11,.11),R(-.07,.07),R(-.06,.06)]))
                m.tube([start,finish],[.011,.0009],(.78,.67,.46),34,3)
            for k in range(3):
                dx=R(-.62,.62)
                b=p+np.array([0,h*.13,0])
                m.grid([[b+np.array([dx*t+s*.022*sin(pi*t),h*(1.33*t-t*t),.08*t+s*.006]) for s in [-1,1]] for t in np.linspace(0,1,6)],(.38,.25,.10),33)
    return m
