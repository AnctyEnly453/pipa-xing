"""Staged actions at the first meeting, on the recording's absolute clock."""
import glance
from math import sin,cos,pi
import numpy as np
from scipy.interpolate import PchipInterpolator
from performance import turn, tilt, transform, chain, step, bell
A=np.array
def track(keys):
    table=np.array(keys)
    return PchipInterpolator(table[:,0],table[:,1:],axis=0)

# x,y,z of seat, torso yaw/pitch, direction and inclination of the face,
# then x,y and inclination of the instrument relative to the pelvis.
meeting=track([
[40.4,-.48,1.17,-.37,2.47,.08,2.42,.18,.08,.39,.90],
[41.25,-.45,1.17,-.35,2.04,.05,1.21,.03,.09,.39,.92],
[41.91,-.30,1.20,-.21,1.32,.08,.92,.09,.11,.36,.79],
[42.49,-.14,1.167,-.09,1.27,.12,1.19,.16,.13,.37,.68],
[42.81,-.066,1.19,-.013,1.34,.08,1.22,.07,.13,.38,.75],
[43.22,-.012,1.17,.04,1.38,.08,.74,-.03,.14,.39,.79],
[43.61,0,1.17,.04,1.45,.035,1.45,.10,.17,.51,.96],
[44.35,-.008,1.17,.045,1.58,.04,1.87,.24,.201,.571,1.13],
[44.85,-.005,1.17,.045,1.49,.02,1.67,.205,.207,.602,1.08],
[45.38,0,1.17,.043,1.50,.03,1.27,.097,.212,.608,1.10],
[45.92,0,1.17,.042,1.47,.03,1.19,.08,.214,.605,1.09],
[46.53,.01,1.13,.038,1.32,.09,.92,.16,.16,.39,.65],
])
# Seated pose. She looks up into the silence after the third test note.
seated=track([
[46.47,1.21,.06,.70,-.22,.08,.16,.16],
[47.07,1.22,.08,.78,-.14,.082,.17,.17],
[47.48,1.25,.13,1.35,.26,.12,.27,.46],
[48.34,1.28,.125,1.44,.32,.128,.28,.51],
[48.92,1.32,.09,1.41,.28,.126,.28,.56],
[49.65,1.27,.08,1.36,.26,.125,.27,.55],
[50.33,1.13,-.014,.72,.015,.145,.27,.71],
[51.10,1.11,.012,.53,.035,.146,.28,.66],
[51.95,1.24,.145,1.38,.28,.118,.31,.48],
[53.50,1.33,.24,1.65,.40,.092,.32,.42],
[54.45,1.21,.17,1.42,.22,.114,.29,.48],
[57.28,1.19,.023,1.02,.015,.142,.26,.58],
[57.94,1.38,.21,1.44,.46,.12,.28,.46],
[58.62,1.39,.255,1.58,.52,.113,.30,.405],
[59.74,1.30,.16,1.32,.38,.125,.28,.55],
[62.7,1.31,.12,1.38,.28,.115,.27,.50],
[64.08,1.28,.095,1.34,.23,.12,.26,.52],
[65.51,1.17,.02,.87,.1,.14,.29,.61]])
tests=[47.416,47.94,48.309]
def release(dt):
    return step(-.034,.061,dt)*(1.-step(.07,.303,dt))
def peg(t):
    return -.81+.84*step(46.55,46.85,t)+.23*step(46.93,47.07,t)
def spin(a):
    return A([[1.,0,0],[0,cos(a),-sin(a)],[0,sin(a),cos(a)]])
def interpolate(p,q,blend):
    return p*(1-blend)+q*blend
def grip(t,orient,root,stand,w):
    if stand:
        # Right palm under the bowl, left wrapped low round its shoulder.
        right=A([.002,-.359,.045])
        rr=tilt(-2.12)@turn(.075)
        left=A([.122,.095,.063])
        lr=tilt(-2.86)@turn(-.09)
    else:
        test=sum(s*release(t-v) for s,v in zip([1,-1,1.2],tests))
        lift=step(48.33,48.78,t)*(1-step(51.23,51.90,t))
        damp=step(51.88,52.32,t)*(1.-step(53.64,54.32,t))
        # A long stroke across the courses followed by an upward return.
        sweep=step(64.19,64.41,t)-1.46*step(64.68,64.85,t)+.46*step(64.94,65.25,t)
        right=A([-.134+.009*w+.036*test-.062*lift+.065*sweep,
                 -.078+.032*lift+.022*test+.054*damp-.065*sweep,.077+.062*lift+.017*abs(test)])
        rr=tilt(.54-.24*test-.19*lift+.28*sweep+.06*w)@turn(-.061)
        lr=tilt(-2.55)@turn(-.09)
        left=A([.105,.116+.021*sin(t*2.1)-.104*damp+.011*sin(t*9)*damp,.073])
        if t<47.56:
            # Peg projects to the player's left. Pivot the palm round its axis.
            pinch=spin(peg(t))@tilt(-1.86)@turn(-.16)
            anchor=A([.056,.595,-.008])
            pivot=A([.103,.041,-.059])
            blend=step(47.07,47.55,t)
            left=interpolate(anchor-pinch@pivot,left,blend)
            lr=spin(peg(t)*(1-blend))@tilt(-1.86-.69*blend)@turn(-.16+.07*blend)
    return [(root+orient@right,orient@rr),(root+orient@left,orient@lr)]

def dance_path(t):
    t=np.asarray(t)
    u=t-65.20
    a=3.52*u-1.35
    turnback=np.clip((u-1.13)/1.32,0,1)
    yaw=1.39+.57*np.sin(a*.74)+2*pi*turnback**2*(3-2*turnback)
    x=.48*np.sin(2.03*u-.83)
    y=1.13+.12*np.sin(a)
    z=.11*np.cos(a*.79)
    base=np.stack([x,y,z],-1)
    points=[]
    for s in (1,-1):
        cross=a+(pi if s<0 else 0.)
        lateral=s*(.32+.168*np.cos(cross))
        forward=.12+.10*np.cos(cross-.62)
        height=.38+.367*np.sin(cross)
        points.append(base+np.stack([np.cos(yaw)*forward-np.sin(yaw)*lateral,height,np.sin(yaw)*forward+np.cos(yaw)*lateral],-1))
    return base,yaw,points
def trails(t):
    s=np.linspace(0.,1.,38)
    _,_,points=dance_path(t-s*1.14)
    return np.concatenate([p+np.stack([(-1 if i==0 else 1)*s*1.48,-.32*s*s,s*(-.28+.27*np.cos(s*6+t*3))],-1) for i,p in enumerate(points)]).astype('f4').tobytes()

def pose(t,scene,w):
    stand=scene=='arrival'
    memory=scene in ('shutOut','leftBehind','silkDance')
    if stand:
        x,y,z,yaw,pitch,look,nod,px,py,roll=meeting(np.clip(t,40.4,46.53))
        pelvis=A([x,y+.018*sin(t*1.39),z])
    else:
        yaw,pitch,look,nod,px,py,roll=seated(np.clip(t,46.47,65.51))
        pelvis=A([.01,.73+.018*sin(t*1.39),.005])
    if scene=='shutOut':
        reach=step(54.00,55.02,t)
        drop=step(55.88,57.46,t)
        pelvis=A([-.35+.08*reach,1.16,.18-.20*reach])
        yaw=-1.03-.19*reach
        pitch=.06+.21*reach-.19*drop
        look=-.82-.46*reach+.48*drop
        nod=-.09+.33*drop
    elif scene=='leftBehind':
        drop=step(60.18,62.83,t)
        pelvis=A([3.55,1.28+.018*sin(t*1.39),-.41])
        yaw=-1.45+.31*drop
        pitch=.11-.14*drop
        look=-1.49+.81*drop
        nod=-.12+.12*drop
    elif scene=='silkDance':
        pelvis,yaw,wrists=dance_path(t)
        pitch=.19*cos((t-65.2)*3.4)
        look=yaw+.49*sin((t-65.2)*4.31)
        nod=-.12+.14*sin(t*4.0)
    if stand:
        hide=step(43.26,44.42,t)
        px+=(.040+.010*bell(45.54,.4,t))*hide
        py-=.008*hide
        roll-=.154*hide
    cant=0.
    if not memory:
        yaw,pitch,look,nod,cant=glance.pose(t,(yaw,pitch,look,nod))
        if stand: py-=glance.lowering(t)
    body=turn(yaw)@tilt(pitch)
    head=turn(look)@tilt(nod)@spin(cant)
    neck=pelvis+body@A([-.021,.492,0])
    if not memory:
        amount=glance.breath(t)
        # Rotate around the atlas; keep the neck seated in the collar.
        pivot=A([-.025,.067,0.])
        neck+=(turn(look)@tilt(pitch)-head)@pivot
        neck+=A([-.24*amount,amount*.86,.08*amount])
    orient=turn(-.05)@tilt(roll)
    root=pelvis+A([px,py,.185 if stand else .202])
    bones=[transform(body,pelvis),transform(head,neck),transform(orient*.248,root)]
    if not memory:
        bones[0][:3,1]*=1.+.68*amount/.492
    targets=grip(t,orient,root,stand,w)
    for j,s in enumerate([1,-1]):
        shoulder=pelvis+body@A([-.01,.412,s*.132])
        wrist,rot=targets[j]
        pole=A([-.77,-1.2,.22]) if j==0 else A([.8,-1.1,-.45])
        if memory:
            side=turn(yaw)
            pole=side@A([-.4,-.7,s*.66])
            wrist=pelvis+side@A([.07,-.018,.184*s])
            rot=side@tilt(1.30)
            if scene=='shutOut' and j==0:
                u=reach*(1.-.81*drop)
                wrist=interpolate(pelvis+side@A([.23,.32,.16]),A([.042,1.67,-.377]),u)+A([0,-.30*drop,0])
                rot=turn(-1.34)@tilt(-.87*u+.8*drop)
            elif scene=='leftBehind' and j==0:
                wrist=pelvis+side@A([.34-.25*drop,.33-.36*drop,.19])
                rot=side@tilt(-.47+1.67*drop)
            elif scene=='silkDance':
                wrist=wrists[j]
                rot=turn(yaw+s*1.31)@tilt(-s*.72*cos((t-65.2)*3.52))
        upper,lower,_=chain(shoulder,wrist,pole,.243,.234,A([0.,0.,1.]))
        bones.extend([upper,lower,transform(rot,wrist)])
    return np.asarray(bones,'f4')

