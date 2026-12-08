"""All positions are metres. Hands and props share targets through each handoff."""
import numpy as np
from math import sin,cos,pi
from functools import lru_cache
from recital import build,blink,curve
from embrace import digit,spread,angles
from performance import turn,tilt,transform,step,bell
from models import unit
import remember
A=np.array
START=8678/60
END=10649/60
colors={'pupil':(.19,.633,.518),'player':(.856,.154,.21),'aunt':(.55,.292,.38),'tutor':(.22,.34,.414),
        'scholar':(.252,.48,.644),'guest':(.596,.316,.184),'porter':(.33,.31,.235),'companion':(.629,.383,.738)}
roles={'pupil':1,'player':2,'aunt':3,'tutor':4,'scholar':5,'guest':6,'porter':7,'companion':8}
def mix(a,b,x):return A(a)*(1-x)+A(b)*x
def keyed(rows):
    spline=curve(rows)
    return lambda t:spline(max(rows[0][0],min(rows[-1][0],t)))
@lru_cache(maxsize=32)
def fingers(mode):
    values=[]
    tips=[]
    for hand in (0,1):
        values.append(np.eye(4))
        for j in range(5):
            val=angles[hand][j]
            if mode=='offer':val=[.29,.38,.52,.60,.71][j]
            if mode=='grip':val=[.50,1.21,1.36,1.54,1.51][j]
            if mode=='point':val=[.24,.26,.89,1.18,1.3][j]
            if mode.startswith('pluck'):
                if hand:val=[.37,.55,.78,.84,.96][j]
                val+=float(mode[5:])*.05*(.4 if hand else -1)*(j==1)
            joint,tip=digit(hand,j,val,spread[j]*.71)
            values+=joint
            if j==1:tips.append(tip)
    return tips,np.asarray(values,'f4').transpose(0,2,1).tobytes()
def align(v):
    x=unit(v)
    z=unit(np.cross(x,[0,1,.17]))
    y=np.cross(z,x)
    return np.column_stack([x,y,z])
def hand(x,y,z,v=None):return A([x,y,z]),v

class Person:
    def __init__(self,name,x,y,z,yaw=1.57,head=None,nod=.1,lean=0.,h=1.,seated=False,joy=0.,mode='offer',extra=False,tint=None,walk=0.):
        self.name=name
        self.mesh=('extra_' if extra else 'person_')+name
        self.p=A([x,y,z])
        self.h=h
        self.yaw=yaw
        self.angle=[head if head is not None else yaw,nod,lean,.42,.294]
        self.joy=joy
        self.seated=seated
        self.mode=mode
        self.tint=tint or colors[name]
        self.walk=walk
        self.hands=[None,None]
        self.lute=False
        self.props=[]
        self.look=0.
        self.lookY=-.0012
        self.close=0.
        self.bl=0.
    def playing(self,pulse,neck=.16):
        self.lute=True
        self.mode='pluck'+str(round(10*pulse))
        rot=turn(-.06)@tilt(self.angle[3])
        center=self.p+self.h*A([.106,self.angle[4],.174])
        for k,(pos,hr) in enumerate([([.048*pulse-.007,-.086-.036*pulse,.028],tilt(.52+.21*pulse)),([.004,neck,.026],tilt(-2.77))]):
            self.hands[k]=center+self.h*rot@pos,rot@hr
    def pack(self):
        tips,digits=fingers(self.mode)
        hands=[]
        rot=turn(self.yaw)@tilt(self.angle[2])
        for k,s in enumerate([1,-1]):
            target=self.hands[k]
            if target is None:
                pos=rot@A([.21 if self.seated else .092, .008 if self.seated else -.191,.145*s])
                v=rot@A([.65 if self.seated else .22,-.87,-.25*s])
            else:
                world,v=target
                pos=(world-self.p)/self.h
            shoulder=rot@A([-.012,.405,.133*s])
            direction=pos-shoulder if v is None else v
            hr=direction if np.shape(direction)==(3,3) else align(direction)
            wrist=pos-hr@tips[k]
            hands.append((tuple(wrist),hr))
        bones=build(0,self.angle,hands,np.zeros(3),A([.106,self.angle[4],.174]),self.yaw)
        bones[1,1,3]-=.020
        bones[:,:3,:]*=self.h
        bones[:,:3,3]+=self.p
        self.bones=bones
        self.data=bones.transpose(0,2,1).tobytes(),digits
        return self
def prop(name,p,r=None):
    return (name,transform(np.eye(3) if r is None else r,A(p)).astype('f4').T.tobytes())
streetX=keyed([[150.12,-3.7],[151.36,-1.69],[152.11,-.72],[152.38,-.53],[153.26,.75],[154.22,1.94],[154.5,2.04],[155.65,2.08]])
def cartX(t):return -.36-1.57*(t-152.12)
def street(t):
    x=streetX(t)[0]
    dodge=bell(152.16,.35,t)
    phase=t*11.8
    walk=1-step(153.85,154.55,t)
    z=.36-.44*dodge
    height=.916
    py=.867*height+.026*cos(phase*2)*walk-.112*dodge
    turnTo=step(153.72,154.57,t)
    yaw=.44+.59*dodge+.60*turnTo
    head=.21+.96*bell(151.99,.30,t)+.57*turnTo
    p=Person('pupil',x,py,z,yaw,head,-.09+.29*dodge,.14*walk,h=height,joy=.29+.32*turnTo,walk=.11*sin(phase)*walk)
    p.hands[0]=hand(x+.133+.075*sin(phase)*walk,py+.334,z+.106,[.13,1.,-.31])
    p.hands[1]=hand(x+.11-.14*sin(phase)*walk,py+.039,z-.1)
    p.props.append(prop('satchel',p.p,turn(yaw)@tilt(.14*walk)*height))
    ready=step(153.8,154.49,t)
    aunt=Person('aunt',2.66-.185*ready,.86,.212,2.59,2.84,.071+.32*ready,.18*ready,joy=.43)
    # Her fingers cross to the folded collar and straighten it.
    smooth=step(154.52,155.07,t)
    aim=A([x+.046,py+.455-.079*smooth,z+.060])
    where=mix([2.37,1.48+.086*sin(t*7),.43],aim,ready*(1.-step(155.16,155.62,t)))
    aunt.hands[1]=where,[-1,.15,.0]
    cx=cartX(t)
    man=Person('porter',cx+1.46,.89+.022*cos(phase),1.02,3.13,2.98,.21,.34,h=1.06,extra=True,walk=.1*sin(phase))
    for j in range(2):man.hands[j]=hand(cx+1.05,.865,1.02+(-1 if j==0 else 1)*.233)
    return [p,aunt,man],[prop('flowerCart',(cx,0,1.02))]
lessonHits=[155.721,156.357,157.02,157.369,157.712]
finishHits=[159.09,159.44,159.80,160.14,160.47,160.64,160.81,161.08]
def stroke(t,notes):
    return sum(bell(a+.04,.076,t)-.59*bell(a-.057,.064,t) for a in notes)
def school(t):
    beat=stroke(t,lessonHits)
    answer=step(156.42,156.78,t)
    pupil=Person('pupil',.275,.435,.028,1.69,2.40-.97*answer,.126+.205*answer,.067+.057*answer,h=.943,seated=True,joy=.09)
    pupil.playing(beat*answer,.178+.049*sin(t*4.8))
    tutor=Person('tutor',-.64,.473,.04,.78,.738,.30-.18*step(156.66,157.25,t),.14,h=1.04,seated=True,mode='grip')
    dip=sum(bell(at,.095,t) for at in lessonHits[:2])
    listen=step(156.48,157.21,t)
    pos=A([-.385,.839-.104*dip+.095*listen,.352])
    tutor.hands[0]=pos,[.83,-.28,.42]
    r=tilt(-.40+.55*dip-.48*listen)
    return [pupil,tutor],[prop('baton',pos,r)]
def stageplay(t):
    beat=stroke(t,finishHits)
    end=step(161.04,161.38,t)
    proud=step(162.94,163.54,t)
    p=Person('player',0,.84,0,1.41,1.39+.53*end,.26+.08*beat-.13*end,.16+.042*beat-.09*end,seated=True,joy=.11+.72*proud,tint=(.174,.585,.458))
    p.look=.0019*end
    p.lookY=-.0035+.0043*end
    p.close=.106*proud
    p.angle[1]-=.106*proud
    p.playing(beat,.193+.056*sin(t*4.8)*(1-end))
    nod=bell(162.88,.238,t)
    teacher=Person('tutor',-.51,.476,2.78,-1.17,-1.238,.23-.40*step(161.37,162.26,t)+.33*nod,.17-.106*end,h=1.038,seated=True,joy=.36*step(162.61,162.99,t),mode='grip')
    # His counting hand stops in midair at the cadence.
    dip=sum(bell(at,.095,t) for at in finishHits[:-2])
    pos=A([-.23,.779-.056*dip+.130*end-.161*step(162.51,163.08,t),2.439])
    teacher.lookY=.0006
    teacher.hands[0]=pos,[.43,.12,-.89]
    return [p,teacher],[prop('baton',pos,turn(-.22)@tilt(-.16+.28*dip-.46*end))]
def makeup(t):
    lift=step(164.02,164.86,t)
    glance=step(164.98,165.3,t)
    girl=Person('player',-.26,.86,.017,1.16,.81+.73*lift,.25-.24*lift,.071,joy=.32)
    # Adjust the flower at her left temple.
    pos=mix([-.071,1.32,.18],[-.154,1.55,.036],lift*(1-step(165.13,165.84,t)))
    girl.hands[1]=pos,[-.24,.89,-.38]
    fan=Person('companion',.42,.867,-.23,2.02,2.41+.33*glance-.89*step(165.7,166.42,t),.04+.063*glance,.02,mode='grip',joy=.08)
    fall=step(164.22,164.86,t)*(1.-step(165.55,166.04,t))
    fan.close=.22*glance
    fan.look=.0033*glance
    girl.look=-.0013*lift
    pos=A([.322+.091*fall,1.232-.136*fall,-.018])
    fan.hands[0]=pos,[.05,.92,.13]
    return [girl,fan],[prop('fan',pos,turn(-.49+.42*fall)@tilt(-.075+.32*fall))]
# The recipients and donors converge on the same bolt, then release it in turn.
take=[168.36,169.59,170.46]
gift1=keyed([[166.35,-1.34,1.23,.29],[167.22,-.83,1.22,.29],[168.13,-.35,1.26,.25],[168.36,-.19,1.20,.26],[168.81,-.10,1.16,.255],[170.3,-.072,1.15,.27],[171.84,-.075,1.10,.24],[174.16,-.081,1.13,.25],[174.74,-.13,1.23,.29],[175.355,.112,1.15,.26],[175.54,.171,1.133,.265],[175.91,-.235,1.268,.235],[177.55,-.12,1.13,.22]])
gift2=keyed([[166.35,1.29,1.30,-.01],[167.12,1.07,1.24,-.03],[167.78,.52,1.38,.175],[168.32,.45,1.44,.19],[169.15,.27,1.31,.20],[169.59,.085,1.239,.224],[170.,-.054,1.213,.254]])
def goods(t,index):
    pos=gift1(t)
    tip=step(174.97,175.49,t)*(1.-step(175.51,175.88,t))
    if index==1:
        pos=mix(gift2(t),pos+[.047,.086,-.022],step(169.60,170.16,t))
    elif index==2:
        incoming=-1.64+.996*step(166.4,168.21,t)
        pos=mix([incoming+.058,1.187,.032],pos+[-.028,.143,.005],step(169.76,170.50,t))
    return pos,tilt(-.15+index*.082+.52*tip+.20*sin(t*4+index)*(1-step(169,170.55,t)))
cupAt=A([.365,.982,.325])
strikes=[171.982,172.658,173.342,173.765]
def comb(t):
    beat=sum(bell(stamp,.089,t) for stamp in strikes)
    pos=A([.566,1.237-.079*beat,.314])
    angle=.46-.65*beat
    u=step(173.78,174.13,t)
    pos+=A([.053,.12,-.11])*u
    return pos,tilt(angle+u*.55)
def party(t):
    head=keyedHead(t)
    laugh=step(173.93,174.57,t)*(1-step(175.20,175.57,t))+step(176.28,177.19,t)
    flinch=bell(175.84,.245,t)
    girl=Person('player',-.057*flinch,.871-.048*bell(170.64,.33,t)+.016*laugh,-.072*flinch,1.38,head[0],head[1],.068+.068*bell(168.4,.38,t)-.151*flinch,joy=.22+.14*step(168.13,168.66,t)+.64*laugh)
    girl.look=-.002*step(176.49,176.67,t)+.0015*bell(169.28,.4,t)
    girl.lookY=-.0009-.0031*flinch
    girl.close=.18*laugh
    girl.bl=blink(t,[167.12,170.7,174.72,175.66,176.52])
    pos,r=goods(t,0)
    grip=step(167.68,168.36,t)
    girl.hands[0]=mix([-.17,1.064,.19],pos+r@[-.042,-.036,.046],grip),[.78,.15,.36]
    other=mix([.133,1.016,.192],goods(t,1)[0]+[.045,-.035,.037],step(169.03,169.67,t))
    girl.hands[1]=mix(other,pos+r@[.125,-.015,.041],step(169.68,170.47,t)),[-.79,.31,.47]
    actors=[girl]
    props=[]
    for j,(name,side) in enumerate([('scholar',-1),('guest',1)]):
        approach=step(166.4+j*.29,168.21+j*1.13,t)
        retire=step(170.56-j*.73,172.17-j*.41,t)
        x=side*(1.64-.996*approach+1.03*retire)
        man=Person(name,x,.914+.022*sin(12*t)*sin(approach*pi),-.097-.26*j-.51*retire,.49 if j==0 else 2.48,.39 if j==0 else 2.67,.113+.172*bell(take[j],.41,t),.212*approach*(1-retire),h=1.048,joy=.38)
        pos,r=goods(t,j)
        off=step(take[j]+.04,take[j]+.48,t)
        sideHand=j
        rest=A([x-side*.142,1.122,man.p[2]+.17])
        man.hands[sideHand]=mix(pos+[side*.136,-.034,.018],rest,off),[-side,.091,.33]
        if j==0:
            roll=goods(t,2)[0]
            man.hands[1]=mix(roll+[-.144,-.031,.042],rest,step(170.47,170.91,t)),[1.,.07,.21]
        actors.append(man)
    for j in range(3):
        pos,r=goods(t,j)
        props.append(prop('bolt'+str(j),pos,r))
    arrive=step(169.87,171.68,t)
    surprised=step(173.77,174.08,t)
    friend=Person('companion',.76+.44*(1-arrive),.872,-.105-1.04*(1-arrive),2.16,2.08+.54*surprised,.271-.22*surprised,.179-.16*surprised,joy=.41+.52*step(176.36,177.08,t),mode='grip',tint=(.20,.566,.61))
    pos,r=comb(t)
    pos+=A([.5,-.05,-1.17])*(1-arrive)
    friend.hands[1]=pos,[-.76,.05,.71]
    # Friend puts a hand to her mouth as she starts to laugh.
    friend.hands[0]=mix([friend.p[0]-.133,1.11,friend.p[2]+.09],[.667,1.44,-.018],step(175.86,176.68,t)),[-.33,.89,.11]
    actors.append(friend)
    props.append(prop('combHandle',pos,r))
    if t<173.765:props.append(prop('combEnd',pos,r))
    elif t<174.48:
        dt=t-173.765
        point,rot=comb(173.765)
        center=point+rot@[-.139,0,0]+[-.134*dt,.69*dt-2.23*dt*dt,.123*dt]
        a=tilt(8.6*dt-.19)
        props.append(prop('combEnd',center-a@[-.139,0,0],a))
    cup,rot=cupPose(t)
    props.append(prop('goblet',cup,rot))
    if t<175.546:props.append(prop('wineTop',cup,rot))
    return actors,props
keyedHead=keyed([[166.4,1.74,.108],[167.42,2.46,.05],[168.22,2.24,.26],[168.89,.73,.10],[169.6,.97,.28],[170.51,1.94,.32],[171.46,.78,.19],[173.62,.65,.24],[174.4,.83,-.071],[175.39,.849,.044],[175.97,1.35,.421],[176.36,1.22,.376],[176.9,.614,.039],[177.57,.551,-.039]])
def cupPose(t):
    a=-1.39*step(175.442,175.717,t)
    dt=max(0.,t-175.69)
    return cupAt+[-.069*step(175.43,175.73,t)-.32*dt,-2.73*dt*dt,.44*dt],tilt(a-4.11*dt)

