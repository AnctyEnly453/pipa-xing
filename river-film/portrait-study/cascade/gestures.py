import numpy as np
from cascade.score import HITS, dynamics
from models import Mesh
from math import cos,sin,pi

def plectrum():
    m=Mesh()
    # Tapered horn blade with a polished ebony/lacquer grip.
    grip=[(0,.0012),(.009,.009),(.025,.017),(.073,.031),(.105,.025),(.145,.013),(.176,.010),(.26,.022),(.47,.037),(.72,.021)]
    for sign in [-1,1]:
        m.grid([[(-h*.37+u*r,h*.73,h*.71+sign*(.002+.004*(1.-u*u))) for u in np.linspace(-1,1,10)]
                for h,r in grip],(.74,.26,.082),6)
    return m

def pick_pose(t):
    chosen=[h for h in HITS if h[2]>.73 and (1.1<h[0]<4.1 or 11.3<h[0]<15.65)]
    hit,_,weight,start,d,count=min(chosen,key=lambda h:abs(h[0]-t))
    dt=t-hit
    y=-.53 if hit<10 else -.41
    # Wind-up, contact, release and follow-through in an arc.
    x=(start-1.5)*.061+d*np.interp(dt,[-.21,-.105,-.046,0,.013*(count-1),.11,.24],[-.27,-.15,-.060,-.013,.061*(count-1),.061*(count-1)+.104,.34])
    z=np.interp(dt,[-.20,-.09,-.038,-.009,.014*count,.10,.20],[.49,.208,.121,.081,.082,.132,.50])
    return np.array([x,y,z]),(-.17<dt<.16)

data=np.random.default_rng(42).random((len(HITS),120,6))
def spray(t):
    out=[]
    for i,(hit,typ,w,index,d,count) in enumerate(HITS):
        if not -.006<t-hit<.56:continue
        soft=4.8<hit<8.68
        g=data[i,:int((65 if soft else 108)*w*w) if w<1 else 108]
        batch=np.floor(g[:,1]*count)
        dt=t-hit-batch*.013+.004
        force=w*(.15 if soft else .75)
        x=.061*(index+d*batch-1.5)+(d*.42+(g[:,0]-.5)*.82)*dt*force
        yc=-.58 if hit<10 else -.42
        y=yc+(g[:,4]-.5)*(.026 if soft else .085)+(g[:,3]-.5)*dt*force*1.54
        z=.089+(.24+1.01*g[:,2])*dt*force-(2.65 if not soft else .68)*dt**2
        radius=(.0015+.0072*g[:,5]**3)*(.24 if soft else .86)*min(1.2,w)
        keep=(dt>=0)&(z>.02)
        out.append(np.stack([x,y,z,radius,np.zeros(len(g)),g[:,3]],axis=1)[keep])
    return out

def ending(t):
    out=[]
    # A small drop arrives from the opposite side of the large bead on the kick.
    if 16.32<t<17.8:
        a=t-16.867
        dt=(t-16.016)/(17.551-16.016)
        height=.056+1.19*(1-dt**1.65)
        if a<0:
            out.append([-3.50-.10+2.73*a,height+.076-.29*a,6.06,.054,0,0])
        else:
            for g in data[-4,:44]:
                y=height+.08+a*(.32+g[1]*1.71)-1.13*a*a
                out.append([-3.59+a*(g[0]-.59)*2.34,y,6.05+a*(g[2]-.5),.006+.019*g[4]**3,0,0])
    # A narrow rebound jet detaches on the following bass note.
    dt=t-18.229
    if 0<dt<.59:
        for g in data[-3,:32]:
            y=dt*(1.44+g[2]*1.71)-5.1*dt**2
            out.append([-3.5+(.5-g[0])*.56*dt,y,6.+(.5-g[3])*.44*dt,.005+.016*g[4]**3,0,0])
    if 19.95<t:
        dt=t-20.271
        x=np.interp(dt,[-.36,-.08,.0,.14,.42,.686,1.7],[5.8,3.25,1.65,.75,.17,-.40,-.63])
        y=np.interp(dt,[-.36,-.08,0,.14,.42,.686,1.7],[4.2,3.05,2.04,1.32,.89,.047,.04])
        phase=dt*6.+.24
        if t<20.957:out.append([x,y,8.33,.39,4,phase])
        else:out.append([x,y,8.33,.39,6,4.43])
        dt=t-20.957
        if dt>=0:
            for g in data[-2,:54]:
                y=dt*(.93+g[1]*1.49)-3.40*dt**2
                out.append([-.4+(g[0]-.5)*2.8*dt,y,8.33+(.5-g[2])*dt,.006+.017*g[3]**3,0,0])
    return np.asarray(out).reshape(-1,6)
