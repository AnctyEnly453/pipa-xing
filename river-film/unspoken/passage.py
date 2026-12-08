from math import sin
import numpy as np
import stage,story,movement,places
from story import C,face,river,S,shots,camera as original
from performance import step
from models import Mesh
from movement import START,END

def stand():
    m=Mesh()
    for y,wide,ht,col in [(.290,.78,.06,(.261,.087,.043)),(.249,.74,.015,(.71,.452,.162)),(.222,.70,.04,(.235,.078,.041))]:
        places.box(m,(0,y,0),(wide,ht,wide),col)
    for i in (-1,1):
        for j in (-1,1):
            places.box(m,(.296*i,.104,.296*j),(.042,.211,.042),(.21,.07,.033))
    return m
stage.registry['stand']=stand
stage.add('resume bend catch press grief poised burstHand run gather draw after',0,stage.singer)
stage.add('silver',4,'vessel stand')
stage.add('rend',0,stage.singer+' silks')
stage.add('fleet',0,stage.singer+' other robe poet flotilla')
shots.clear()
S(START,'resume',C(.081,1.241,1.80,0,1),C(.162,1.204,1.21,11,3,z=.14))
S(90.199,'bend',C(.005,.19,.59,-20,18,16),C(.004,.232,.317,-32,9,28))
S(91.035,'bird',C(.067,-.016,1.72,-8,12,16),C(.075,.07,1.27,-18,2,3),C(-.208,-.07,2.54,21,-4,-8))
S(92.535,'stream',C(-1.56,0,1.53,36,19,-11),C(-.53,0,1.37,5,43,-12),C(-.12,0,.78,-29,66,-34),C(.015,0,.62,-37,69,-32))
S(95.660,'catch',C(.01,.196,.321,-36,15,26),C(.01,.182,.276,-11,6,19),C(.012,.155,.459,21,-4,1))
S(98.041,'press',C(.012,-.123,.34,53,19,14),C(.004,-.093,.28,39,8,8),C(.002,-.079,.44,21,4,4))
S(101.135,'grief',C(.073,1.156,1.28,12,-4,z=.158),face(.92,1,1,.093,1.332),face(.72,-12,2,.118,1.356),face(.85,-25,0,.106,1.351))
S(106.562,'witness',C(-.078,1.858,1.51,-25,2),C(-.107,1.916,.97,-37,3),C(-.122,1.923,.80,-49,4))
S(110.34,'poised',C(.01,-.093,.56,63,-7,1),C(-.015,-.105,.271,58,13,26))
S(112.379,'silver',C(.02,.815,2.92,-23,4),C(.01,.72,1.29,-3,11),C(.027,.707,.97,12,13))
S(113.399,'burstHand',C(-.035,-.072,.48,28,15,-11),C(.002,-.084,.325,37,18,-12))
S(114.033,'silver',C(.02,.703,1.26,18,8),C(.04,.852,2.62,-5,2),C(.12,.812,3.67,-29,-2))
S(116.814,'charge',river(.49,.338,2.64,-19,3),river(.01,.513,3.47,7,4),river(-.13,1.06,6.17,21,0))
S(118.853,'run',C(-.019,-.109,.52,23,21,9),C(.007,-.107,.317,49,8,26),C(.007,-.128,.395,61,2,8))
S(120.732,'charge',river(.53,1.01,6.69,36,-2),river(-.59,1.04,7.8,6,2),river(-4.1,.75,6.37,-23,5))
S(123.288,'gather',C(.073,1.111,2.52,-26,2,z=.1),C(.085,1.197,1.62,-9,2,z=.13),C(.071,1.068,1.17,16,4,z=.15))
S(126.347,'draw',C(-.033,-.004,.60,31,15,-21),C(.006,-.063,.395,35,9,-25),C(.012,-.107,.242,47,5,-33),C(.007,-.061,.178,53,-3,-48))
S(128.924,'rend',C(.032,.99,.76,6,1,-27,z=2.65),C(.035,1.02,1.20,3,2,-14,z=2.65),C(.021,1.17,2.90,2,2,-5,z=.52),C(.06,1.18,2.49,1,1,0,z=.10))
S(132.05,'after',C(.06,1.18,2.49,1,1,0,z=.10),face(1.46,-9,0,.076,1.275),face(1.06,-16,1,.103,1.325))
S(134.67,'fleet',C(1.23,1.442,5.75,-21,2,z=.76),river(1.12,1.14,10.13,-12,5,.46),river(-.16,.673,16.77,11,8))
S(139.02,'moon',river(-4.8,.13,11.62,18,14),river(-5.13,2.88,15.,17,-3),river(-6.37,5.18,18.,17,-9))
S(END,'end',river(),river())
story.times=[s[0] for s in shots]
def bird(t):
    v=t-91.035
    return np.array([-.992+1.56*v,1.32+.24*v+.15*sin(4.18*v),.36-.074*v])
def camera(t,index):
    cam=original(t,index)
    name=shots[index][1]
    if name in ('bend','catch','press','poised','burstHand','run','draw'):
        local=cam['eye']+cam['focus']*cam['ahead']
        local[2]=.030
        rig=movement.frame(round(t*60))[0][2]
        aim=rig[:3,:3]@local/.248+rig[:3,3]
        cam['eye']=aim-cam['ahead']*cam['focus']
        cam['aperture']=.011
    if name=='bird':cam['eye']+=bird(t)
    if name=='charge':cam['eye'][0]+=(t-116.814)*5.0
    if name=='rend':
        cam['focus']+=1.8*movement.window(t,129.45,129.99,130.13,131.1)
    return cam
story.camera=camera

def spray(t):
    pts=[]
    period=.682
    for i in range(4):
        offset=-2.53*i
        z=-((i*1.56)%3.97)
        for leg,phase in enumerate([0,.12,.44,.56]):
            elapsed=(t-116.814-(phase+i*.23)*period)%period
            q=stage.seeds[leg*85:leg*85+85]
            dt=elapsed-.052*q[:,0]
            cx=(t-elapsed-116.814)*5.+offset+(.94 if leg<2 else -.19)
            cz=z+(.15 if leg%2==0 else -.15)
            h=(.51+2.1*q[:,2])*dt-4.9*dt*dt
            pos=np.column_stack([cx+dt*(q[:,1]*3.39-2.63),h,cz+dt*(q[:,4]-.5)*1.91])
            ok=(dt>0)&(h>0)
            pts.append(stage.stream(pos[ok],(.005+.014*q[ok,3]**2),0))
    return np.concatenate(pts)
