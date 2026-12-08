"""Contact-driven choreography for the ferry shot.
The mount faces -X, so its anatomical left side faces the lens (+Z).
Ankle keys are in landing coordinates, independent of the moving pelvis.
"""
import numpy as np
from math import sin,cos,pi,exp
from functools import lru_cache
from models import unit
from blocking import curve
A=np.array
origin=A([-2.04,.557,-.31])
def step(a,b,t):
    v=max(0.,min(1.,(t-a)/(b-a)))
    return v*v*(3.-2*v)
def bell(c,w,t):return exp(-((t-c)/w)**2)
def turn(yaw):
    return A([[cos(yaw),0,-sin(yaw)],[0,1,0],[sin(yaw),0,cos(yaw)]])
def tilt(angle):
    return A([[cos(angle),sin(angle),0],[-sin(angle),cos(angle),0],[0,0,1.]])
def transform(rot,at):
    out=np.eye(4)
    out[:3,:3]=rot
    out[:3,3]=at
    return out

# The horse takes two short balancing steps before coming to rest at the post.
def horse_state(t):
    advance=.41*(1.-step(5.34,7.27,t))
    load=bell(8.49,.26,t)+.62*bell(9.13,.34,t)
    sag=-.037*load+.012*sin(t*2.84)+.019*bell(9.64,.21,t)
    roll=.015+.043*load
    offset=origin+A([advance,0.,0.])
    feet=np.zeros((4,2))
    for i,start in enumerate([5.55,6.41,6.18,5.34]):
        u=step(start,start+.49,t)
        feet[i]=[advance-.41*(1.-u),.112*sin(pi*u)]
    # The near foreleg makes a short stabilizing placement under the rider.
    u=step(8.29,8.69,t)
    feet[0]+=[.137*u,.079*sin(pi*u)]
    u=step(9.77,10.26,t)
    feet[2]+=[.087*u,.059*sin(pi*u)]
    poll=.024*sin(2.51*t)+.16*bell(6.49,.42,t)+.34*bell(8.57,.39,t)-.09*bell(9.24,.40,t)+.30*step(9.61,10.73,t)
    return offset,sag,roll,poll,feet

# Hip xyz, pelvis yaw, forward hinge, independent gaze yaw and nod, in degrees.
back=curve([
 [0,.136,1.552,.01,180,8,19,7],
 [6.47,.144,1.545,.02,180,15,25,6],
 [7.47,.142,1.541,.024,185,9,55,2],
 [7.93,.099,1.537,.067,181,22,15,13],
 [8.28,.075,1.493,.104,180,34,-3,22],
 [8.53,.071,1.622,.144,181,51,-6,28],
 [8.88,.124,1.675,.222,192,64,-3,29],
 [9.10,.131,1.676,.331,205,57,3,24],
 [9.35,.15,1.607,.456,234,43,13,29],
 [9.47,.183,1.534,.556,249,34,21,35],
 [9.65,.237,1.305,.717,261,23,24,36],
 [9.81,.357,.884,.816,274,27,25,33],
 [9.944,.433,.699,.841,289,42,24,26],
 [10.145,.515,.813,.825,310,19,26,12],
 [10.33,.607,.866,.810,331,9,9,-1],
 [10.57,.799,.829,.763,345,13,-4,4],
 [10.80,1.049,.864,.695,351,11,-12,5],
 [11.01,1.31,.835,.637,343,11,-12,4],
 [11.22,1.525,.87,.568,336,8,-14,3],
 [11.42,1.71,.839,.482,325,10,-11,-3],
 [11.66,1.80,.856,.419,319,10,-11,1],[11.89,1.84,.85,.397,314,13,-9,18],
 [12.2,1.841,.853,.38,313,14,-9,22],
 [13.55,1.84,.85,.391,321,8,-12,-2],
 [14.18,1.84,.86,.397,320,9,-12,1],
 [14.78,1.84,.849,.40,318,13,-8,19],
 [15.3,1.84,.86,.398,319,10,-11,17]])
# Ankle, boot yaw and toe pitch. The pivot foot leaves the iron only after
# the other leg is across. Both foot plants precede any walking translation.
left=curve([
 [0,.094,.799,.36,180,0],[8.18,.094,.798,.36,180,0],
 [8.61,.093,.803,.37,181,-4],[9.18,.107,.808,.382,189,4],
 [9.38,.179,.835,.431,205,17],[9.50,.255,.837,.56,229,35],
 [9.69,.087,.56,.68,253,44],[9.89,.094,.072,.71,278,0],
 [10.175,.094,.072,.71,289,0],[10.31,.228,.165,.648,317,43],
 [10.47,.715,.207,.56,344,8],[10.61,1.06,.072,.516,344,-8],
 [10.67,1.06,.070,.516,344,0],[11.048,1.06,.070,.516,344,0],
 [11.19,1.31,.189,.43,342,23],[11.40,1.786,.072,.313,329,-7],
 [11.47,1.786,.070,.313,326,0],[15.3,1.786,.070,.313,326,0]])
right=curve([
 [0,.100,.807,-.36,180,0],[7.85,.100,.807,-.36,180,0],
 [8.24,.286,.869,-.39,183,24],[8.53,.553,1.157,-.359,180,54],
 [8.78,.851,1.542,-.206,171,82],[8.976,.906,1.828,.047,165,74],
 [9.13,.851,1.682,.367,177,56],[9.32,.676,1.126,.601,213,43],
 [9.51,.513,.804,.803,273,34],[9.68,.493,.396,.893,295,33],
 [9.803,.524,.075,.907,314,0],[10.07,.524,.071,.907,322,0],
 [10.61,.524,.071,.907,338,0],[10.76,.833,.179,.884,349,31],
 [10.924,1.299,.16,.777,351,0],[11.033,1.518,.073,.699,347,-7],
 [11.088,1.518,.070,.699,343,0],[11.44,1.518,.07,.699,340,0],
 [11.58,1.66,.141,.638,326,16],[11.80,1.913,.07,.49,319,0],
 [15.3,1.913,.07,.49,319,0]])

# Contact points of the wrists are fixed to the travelling saddle during
# the rise, then the trailing hand slides toward the cantle before letting go.
leftWrist=curve([
 [0,-.26,1.734,.16],[7.82,-.28,1.721,.153],[8.24,-.285,1.595,.171],
 [8.86,-.309,1.596,.17],[9.27,-.286,1.616,.169],[9.54,-.105,1.608,.258],
 [9.76,.168,1.329,.362],[9.94,.26,1.115,.403],[10.18,.245,.987,.44],
 [10.43,.505,.822,.558],[10.70,.921,.821,.52],[10.94,1.421,.854,.408],
 [11.26,1.514,.837,.379],[11.52,1.621,.773,.24],[11.79,1.926,.940,.054],[12.03,2.105,1.099,-.037],[12.2,2.112,1.100,-.033]])
rightWrist=curve([
 [0,-.229,1.735,-.099],[7.72,-.223,1.731,-.115],[8.162,.28,1.65,-.18],
 [8.48,.079,1.621,-.12],[8.81,-.157,1.594,-.06],[9.19,-.022,1.638,.018],
 [9.44,.357,1.62,.23],[9.65,.604,1.48,.418],[9.85,.768,.995,.55],
 [9.967,.808,.819,.739],[10.30,.846,.821,.889],[10.61,1.066,.927,.906],
 [10.892,1.07,.917,.896],[11.26,1.962,1.036,.420],[11.548,2.056,1.127,.153],[11.69,2.104,1.144,.092],
 [11.96,2.108,1.105,.087],[12.23,2.101,1.089,.086]])

def frame_down(vec,zref):
    y=-unit(vec)
    x=unit(np.cross(y,zref))
    z=np.cross(x,y)
    return np.column_stack((x,y,z))

def chain(root,end,pole,a,b,side):
    axis=end-root
    d=np.linalg.norm(axis)
    u=axis/max(d,1e-8)
    pole=pole-np.dot(pole,u)*u
    dist=min(d,(a+b)*.997)
    along=(dist*dist+a*a-b*b)/(2*max(dist,.001))
    bend=np.sqrt(max(.0001,a*a-along*along))
    joint=root+axis*(along/max(.001,dist))+unit(pole)*bend
    first,second=frame_down(joint-root,side),frame_down(end-joint,side)
    first[:,1]*=np.linalg.norm(joint-root)/a
    second[:,1]*=np.linalg.norm(end-joint)/b
    return transform(first,root),transform(second,joint+a*second[:,1]),joint

def pose(t,guest=False,afloat=False):
    position,sag,roll,poll,feet=horse_state(t)
    if not guest and not afloat:
        ctrl=back(t)
        follow=1.-step(9.45,9.78,t)
        root=position+A([0,sag*follow,roll*follow])
        pelvis=root+ctrl[:3]
        pelvis[1]+=.028*step(10.03,10.3,t)
        yaw,pitch,look,nod=np.deg2rad(ctrl[3:])
        boots=[left(t),right(t)]
        ankles=[root+boot[:3] for boot in boots]
        wrists=[root+leftWrist(t),root+rightWrist(t)]
    else:
        # A gently rolling deck is the reference frame for both grounded feet.
        rollBoat=.015*sin(t*1.57)
        if guest:
            root=A([.558,.477+rollBoat,-.835])
            greet=step(9.70,11.91,t)
            pivot=step(8.18,9.72,t)
            pelvis=root+A([.033-.049*greet,.896-.009*greet,.004+.103*greet])
            yaw=np.deg2rad(160.-28*greet)
            pitch=.047+.16*greet+.046*bell(9.87,.399,t)
            look=.26-.40*pivot
            nod=-.20+.36*step(9.55,10.14,t)-.25*step(10.29,11.47,t)+.25*step(11.79,12.15,t)
            if t>13: nod=.23-.28*step(13.54,14.17,t)+.22*step(14.36,15.03,t)
            ankles=[root+A([-.10,.07,.079]),root+A([.145,.07,-.062])]
            shift=step(10.64,11.34,t)
            ankles[0]+=A([-.107*shift,.064*sin(pi*shift),.107*shift])
            reach=step(10.57,11.67,t)
            wrists=[pelvis+A([-.055,-.042,.198])*(1.-reach)+reach*(A([.213,1.668-.044*step(11.71,12.05,t),-.354])-pelvis),
                    pelvis+A([-.085,-.04,-.157])]
        else:
            root=A([-3.36,.421+rollBoat,9.40])
            pelvis=root+A([0,.85,0])
            turnBack=step(20.42,22.34,t)
            yaw=-.39-.61*turnBack
            pitch=.13-.05*turnBack
            look=-.41*turnBack
            nod=.14-.16*turnBack
            ankles=[root+A([.107,.07,-.096]),root+A([-.117,.07,.11])]
            wrists=[pelvis+A([.07,.04,-.25]),pelvis+A([.24,.047,.10])]
        boots=[[0,0,0,np.rad2deg(yaw),0]]*2
    rotation=turn(yaw)
    torso=rotation@tilt(pitch+.009*sin(t*2.1))
    neck=pelvis+torso@A([-.008,.477,0])
    bones=[transform(rotation,pelvis),transform(torso,pelvis),transform(turn(yaw+look)@tilt(nod),neck)]
    mounted=(1.-step(9.06,9.68,t)) if not (guest or afloat) else 0.
    for j,side in enumerate([-1,1]):
        originHip=pelvis+rotation@A([0,0,side*.088])
        pole=rotation@A([1.,.0,side*(.16+mounted*.73)])
        if j==1 and mounted:
            sweep=bell(8.93,.35,t)
            pole=(1-sweep)*pole+sweep*A([.34,-.44,-.41])
        upper,lower,knee=chain(originHip,ankles[j],pole,.423,.409,rotation[:,2])
        shoe=turn(np.deg2rad(boots[j][3]))@tilt(np.deg2rad(boots[j][4]))
        bones.extend([upper,lower,transform(shoe,ankles[j])])
    for j,side in enumerate([-1,1]):
        shoulder=pelvis+torso@A([-.012,.405,side*.171])
        pole=rotation@A([-.65,-.97,side*.72])
        goal=wrists[j]
        delta=goal-shoulder
        if np.linalg.norm(delta)>.558:goal=shoulder+.558*unit(delta)
        upper,lower,elbow=chain(shoulder,goal,pole,.276,.267,rotation[:,2])
        along=unit(goal-elbow)
        if not guest and not afloat:
            ease=1.-step(9.92,10.48,t)
            along=unit(along*(1.-.31*ease)+A([0.,-.26*ease,0.]))
        if not afloat and t>11.49 and ((guest and j==0) or (not guest and j==1)):
            direction=A([-.78,.17,.63]) if guest else A([.81,-.13,-.63])
            a=step(11.49,11.67,t)
            along=unit(along*(1.-a)+direction*a)
        if not guest and not afloat and j==0 and t>11.75:
            b=step(11.75,12.02,t)
            along=unit(along*(1.-b)+A([.91,-.25,.175])*b)
        hand=frame_down(along,rotation[:,2])
        bones.extend([upper,lower,transform(hand,goal)])
    return np.asarray(bones,dtype='f4')
@lru_cache(maxsize=80)
def key(n,afloat):
    t=n/90.
    me=pose(t,False,afloat)
    return np.concatenate([me,me if afloat else pose(t,True)])
def palette(t,afloat=False):
    f=t*90
    n=int(f)
    return key(n,afloat)*(1.-(f-n))+key(n+1,afloat)*(f-n)
