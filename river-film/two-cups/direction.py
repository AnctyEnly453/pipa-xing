from math import sin,cos,pi
import numpy as np
from functools import lru_cache
from story import S,C,river,face,shots,camera as original
from blocking_days import *
import story,stage,capital,properties
from pathlib import Path
import company
stage.registry.update(properties.registry)
sets=['lane','garden','theatre','dressing','terrace','flowerCart']
for name in sets:stage.registry[name]=getattr(capital,name)
scene={}
for j,(place,labels) in enumerate(zip(sets,['street collar','lesson','curtain count proud','powder','offer presents toast split spill laughter'])):
    stage.add(labels,12+j,place)
    for n in labels.split():scene[n]=place
shots.clear()
S(START,'sheathe',C(.195,1.083,1.12,-9,6,-6,.21),C(.118,.972,.57,21,9,-15,.24),C(.104,.982,.67,32,6,5,.21))
S(147.47,'smooth',C(.059,1.21,1.22,3,5,z=.128),C(.064,1.39,1.93,-13,1,z=.1),face(1.43,-17,1,.069,1.769),face(1.01,6,2,.079,1.784))
S(150.606,'street',C(0,1.29,2.46,72,3,z=.2),river(-1,1.21,6.48,62,10),river(.04,1.27,4.54,13,0),C(.31,1.20,2.73,-19,2,z=.12))
S(154.15,'collar',C(2.26,1.269,1.67,-10,2,z=.265),C(2.16,1.344,1.09,14,4,z=.31))
S(155.485,'lesson',C(-.345,.795,1.32,-14,9,z=.26),C(-.12,.943,2.74,-17,2),C(.18,.929,2.17,11,4,z=.025))
S(158.245,'curtain',C(-.13,1.317,1.81,160,1),C(-.36,1.38,2.89,170,1),river(-.50,1.45,4.48,192,5))
S(161.10,'count',C(-.26,.854,1.16,181,11,z=2.55),C(-.416,1.087,1.44,199,4,z=2.73),C(-.46,1.105,1.16,204,2,z=2.72))
S(163.105,'proud',face(1.07,4,2,.064,1.42),face(.91,7,2,.041,1.439))
S(163.865,'powder',C(-.197,1.491,.979,0,1,z=.074),C(-.023,1.458,1.58,-9,2),C(.305,1.477,1.016,-26,1,z=-.092))
S(166.645,'offer',river(-.241,1.18,4.767,-20,3),C(-.28,1.33,2.85,1,1),C(-.26,1.263,2.11,16,5,z=.1))
S(168.865,'presents',C(.234,1.271,1.38,-4,12,z=.203),C(-.13,1.238,1.35,-21,8,z=.218),C(.038,1.366,2.13,-13,3,z=.144))
S(171.52,'toast',C(.622,1.328,1.27,-12,7,z=.172),C(.438,1.179,.65,19,12,z=.31),C(.415,1.134,.48,8,6,z=.32),C(.397,1.132,.613,-8,1,z=.31))
S(174.08,'split',C(.45,1.484,1.74,12,1),C(.227,1.429,1.79,-5,3,z=.043))
S(175.14,'spill',C(.27,1.147,.794,32,18,z=.298),C(.352,1.094,.553,18,13,z=.302),C(.113,.992,.727,1,16,z=.188),C(.043,.828,.764,1,4,z=.133))
S(176.28,'laughter',C(.192,1.381,1.77,8,5,z=.012),C(.249,1.478,1.39,9,3,z=.012))
S(END,'end',river(),river())
story.times=[a for a,_,_ in shots]
def camera(t,index):
    cam=original(t,index)
    if shots[index][1]=='street':cam['eye'][0]+=streetX(t)[0]
    return cam
story.camera=camera

palette=[(.611,.252,.091),(.196,.41,.65),(.667,.407,.507),(.146,.487,.39),(.49,.294,.439),(.842,.55,.26),(.363,.476,.494)]
ensemble=['scholar','companion','aunt','guest','porter','player','pupil']
# Background gestures are evaluated on a short cycle; everyone enters it at a different phase.
@lru_cache(maxsize=800)
def extra_pose(action,index):
    phi=index*2*pi/40
    sway=sin(phi)
    seated=action in ['audience','listening','toast','learn']
    p=Person('guest',0,0,0,1.57,1.48+.12*sway,.116+.055*cos(phi),.103+.033*sway,seated=seated,extra=True)
    if action in ['walk','hurry']:
        for j,s in enumerate([-1,1]):
            p.hands[j]=hand(.132*s,-.105+.055*s*sway,.055+.19*s*sway)
    if action in ['trade','call','toast','admire','audience']:
        p.hands[0]=hand(-.147,.246+.106*cos(phi),.354+.075*sway)
    if action=='audience':p.hands[0]=hand(-.104,.027,.279)
    if action=='call':p.hands[1]=hand(.08,.47+.058*sway,.15)
    if action=='clap':
        dist=.068*(1.+cos(phi))
        for j,s in enumerate([-1,1]):
            p.hands[j]=hand(s*(.01+dist),.336+.018*sway,.295,[-.47*s,.884,0])
    if action=='learn':p.playing(.27*sway)
    p.pack()
    return p.bones,p.data[1]
def chorus(t,place):
    group=[]
    def member(x,z,yaw,action,height=0.,k=None,seat=False):
        i=len(group)
        scale=.945+.102*sin(5.6*i)
        phase=t*(10.1 if action=='walk' else 11.2 if action=='clap' else 2.75)+i*18.4
        walk=.138*sin(phase) if action=='walk' else 0.
        seated=seat or action in ['audience','listening','toast','learn']
        y=height+(.46 if seated else .87)*scale+(.023*cos(phase*2) if walk else 0.)
        who=k or ensemble[(i*5+1)%7]
        p=Person(who,x,y,z,yaw,h=scale,seated=seated,walk=walk,extra=True,tint=palette[i%7],joy=.17)
        bones,digits=extra_pose(action,int(phase*40/(2*pi))%40)
        root=transform(turn(yaw-1.57)*scale,p.p).astype('f4')
        p.data=(root@bones).transpose(0,2,1).tobytes(),digits
        p.lute=action=='learn'
        group.append(p)
    if place=='lane':
        for i,x in enumerate([-17,-13,-9,-5.9,-2.79,.23,5.8,9.1]):
            member(x-.06,-1.77,1.44,'trade',k='porter' if i%2 else 'aunt')
            member(x+.20,-.72,-1.76,'trade')
            if i%2:member(x-.62,-.71,-.77,'call')
        for i in range(24):
            side=1 if i%2==0 else -1
            x=-23+(i%12)*1.44+side*(t-150)*.78
            member(x,.74 if i<12 else -.24,0 if side==1 else 3.07,'walk')
        for j in range(3):member(5.8+j*1.18-.83*(t-152),-.04,3.21,'walk')
    if place=='lane':
        for j in range(11):member(-15.8+j*1.076+.42*(t-151),2.25+.33*cos(j),.02 if j%2 else 2.71,'walk' if j%2 else 'trade')
    if place=='garden':
        for x in [-1.93,-1.37,.92,1.61]:
            member(x,-1.05,1.5,'learn',k='pupil')
    if place=='theatre':
        for row in range(4):
            for j in range(12):
                x=-3.95+.719*j+.39*(row%2)+.07*sin(j*14+row)
                if row==0 and abs(x+.51)<.69:continue
                eager=t>162.93+.13*sin(x*7) and (row+j)%3!=0
                member(x,2.82+1.14*row+.055*cos(j),-1.56-.137*x,'clap' if eager else 'audience',.16*row,seat=True)
        for j in range(15):member(-4.73+.701*j,6.95,-1.52,'admire',2.83)
    if place=='dressing':
        member(-1.11,-.33,1.11,'trade',k='aunt')
        member(1.48,-.39,2.66,'call',k='pupil')
    if place=='terrace':
        for side in [-1,1]:
            for j in range(3):member(side*(1.7+.56*j),-.354,1.45+.53*side,'toast')
        for j in range(11):
            x=-3.73+j*.719
            member(x,-1.784+.33*sin(3*j),1.24+.35*x,'clap' if j%3 else 'admire')
    return group
@lru_cache(maxsize=8)
def company_frame(n,place):
    t=n/60.
    cast,props={'lane':street,'garden':school,'theatre':stageplay,'dressing':makeup,'terrace':party}[place](t)
    for j,p in enumerate(cast):
        p.pack()
        if p.name=='pupil':p.look=.0016
        p.bl=max(p.bl,blink(t+j*.216,[151.19,152.14,154.59,156.46,158.84,161.18,162.89,164.66,166.19,168.07,173.79,175.64]))
        props+=p.props
    if place=='terrace' and 175.49<t<176.4:props.append(prop('wine',[0,0,0]))
    return cast,chorus(t,place),props
