"""The aisle and its admirers. All actors are blocked on the song clock."""
from math import sin,cos,pi,atan2
from functools import lru_cache
import numpy as np
from blocking_days import Person,prop,hand,mix,keyed,blink,turn,tilt,bell,step
from performance import transform
from direction import extra_pose
A=np.array
START=9989/60
CUT=10758/60
END=10967/60
road=keyed([[166.,-.37],[167.3,.52],[168.45,1.14],[170.61,1.86],[171.35,2.089],
            [173.38,3.01],[175.12,4.02],[176.57,4.98],[178.45,6.16],[180.06,7.09],[183,8.96]])
def place(t):return road(t)[0]
def phase(t):return place(t)*7.12+.71
def interval(t,start,peak,fall,end):return step(start,peak,t)*(1.-step(fall,end,t))
gaze=keyed([[166,.20,.053,.07],[167.09,-.06,.03,.07],[168.02,.23,.068,.14],[168.82,.33,.011,.24],
            [169.36,.09,.02,.12],[169.76,-.237,.045,.27],[170.12,-.46,.117,.51],[170.36,-.44,.218,.51],
            [170.70,-.17,.027,.34],[171.36,.13,-.011,.12],[171.94,.28,.04,.22],
            [172.66,.086,.005,.15],[173.39,.096,.012,.16],[174.26,-.12,-.01,.21],
            [175.29,-.21,.012,.25],[176.19,-.36,-.017,.28],[176.71,-.68,.015,.53],
            [177.38,-.86,.116,.83],[177.91,-.72,-.049,.96],[178.28,-.46,-.046,.88],
            [178.87,-.21,.08,.73],[179.58,.06,.017,.38],[180.46,.36,.07,.39],
            [181.05,.21,.024,.23],[181.83,.15,-.049,.37],[183,.34,.04,.27]])
def singer(t,day):
    x=place(t)
    ph=phase(t)
    head,nod,joy=gaze(t)
    y=.866+.011*cos(2*ph)
    z=.012+.022*sin(ph)+.055*bell(169.72,.93,t)
    yaw=.09+.069*sin(ph+.24)-.27*bell(177.49,.92,t)
    p=Person('player',x,y,z,yaw,head,nod+.011*sin(ph),.055+.014*cos(ph),joy=joy+.094*(1.-step(172.92,174.18,t)),
             tint=(.798,.127,.211) if not day else (.179,.61,.524), walk=.203*sin(ph))
    # A brief acknowledgement with the eyelids, then look past the guests.
    nod=interval(t,169.88,170.16,170.41,170.72)
    laugh=interval(t,176.77,177.63,178.16,179.12)
    p.close=.084+.22*nod+.21*laugh
    p.look=.0021*interval(t,168.10,168.25,168.73,168.84)-.0022*interval(t,169.39,169.51,170.30,170.43)
    p.look-=.0031*interval(t,175.53,175.70,177.64,178.21)
    p.lookY=.00037-.00266*nod
    p.bl=blink(t,[167.64,169.37,170.43,172.44,174.21,177.85,179.36,181.45])
    pickup=interval(t,173.739,174.61,176.42,177.32)
    # Her near hand gathers a pleat without looking down. The cloth follows it.
    right=mix([.094-.073*sin(ph),-.122,.185],[.095,-.101+.081*step(174.65,175.49,t),.165],pickup)
    greeting=interval(t,169.71,170.20,170.41,171.31)
    right[2]-=.024*pickup
    right=mix(right,[.205,.247,.088],greeting*.81)
    p.hands[0]=p.p+right,[.40,-.91,-.17]
    link=interval(t,176.61,177.28,178.66,179.30)
    p.hands[1]=p.p+mix([.056+.069*sin(ph),-.11,-.164],[.175,.183,-.256],link),[.77,-.29,-.34]
    if pickup>.62:p.mode='point'
    return p
pal=[(.165,.388,.515),(.478,.229,.184),(.405,.313,.612),(.107,.445,.427),(.654,.308,.122),(.245,.319,.484)]
feet=[(1.04,-1,166.64,167.58,'blossom'),(2.01,-1,167.69,169.29,'silk'),
      (1.28,1,166.84,167.87,'cup'),(2.82,1,168.51,170.32,'pearl'),
      (3.43,-1,169.39,170.32,'cup'),(.14,1,166.47,167.14,'silk')]
def courting(t,day):
    # The second youth slips in front of the first and his flower falls back.
    actors=[];props=[]
    schedules=feet if not day else [(7.73,-1,179.15,180.07,'blossom'),(8.93,-1,179.83,180.61,'cup'),(10.26,-1,180.24,181.52,'silk')]
    for j,(px,s,stand,reach,asset) in enumerate(schedules):
        if j==4 and not day:
            continue
        u=step(stand,stand+.64+.073*(j%3),t)
        run=step(stand+.16,reach+.46,t)
        passed=step(px+.23,px+1.54,place(t))
        advance=(.23 if j==1 else .0)*interval(t,168.74,169.45,170.31,171.62)
        px+=.281*passed + (.32*interval(t,167.64,168.42,169.35,170.21) if j==0 and not day else 0.)
        px-=.142*run*(j==1)
        distance=1.318-.558*run+.156*passed-advance
        if j==3 and not day:distance+=.094
        if j==5:distance+=.206
        pz=s*distance
        size=[1.018,1.064,1.027,.988,1.049,1.02][j%6]
        py=(.49+.365*u-.03*bell(stand+.13,.14,t))*size+.01*bell(reach,.26,t)
        turnHead=atan2(-pz,place(t)-px)
        body=mix(-s*1.81,turnHead,.47)
        lift=step(reach-.54,reach+.215,t)
        push=lift*(1.-.87*passed)
        overridden=interval(t,169.14,169.44,169.69,170.16) if j==0 and not day else 0.
        tryAgain=interval(t,169.58,169.86,170.03,170.43) if j==0 and not day else 0.
        dip=.15*bell(reach+.40,.26,t)+.14*push
        if j==1:dip+=.21*bell(169.81,.42,t)
        p=Person('guest' if j%3==0 else 'scholar',px,py,pz,body,turnHead,.014-.19*(1.-u)+dip,.11+.12*push+.33*bell(stand+.22,.26,t),
                 h=size,joy=.37+.19*push,mode='grip',tint=pal[j%6])
        p.seated=1.-u
        p.angle[2]+=.077*push
        p.lookY=-.001
        # Each man follows her departure for a moment, still holding his gift.
        if j==2:p.angle[0]+=.27*bell(168.45,.33,t)
        p.bl=blink(t,[stand+.25,reach+1.19,reach+3.65])
        # Stagger the offers in depth; no object changes owner.
        advance=.243+.247*push-.073*overridden
        handY=.174+(.267 if asset!='silk' else .205)*push
        if asset=='pearl':handY+=.05*push
        if asset=='blossom':handY+=.04*push-.118*overridden+.099*tryAgain
        hx=px+.265*np.tanh((place(t)-px)*1.48)
        if j==1:hx-=.216*push
        hz=pz-s*advance
        if s*hz<.192:hz=s*.192
        pos=A([hx,py+handY,hz])
        which=0 if s==1 else 1
        direction=A([.1,.724,-s*.49])
        if asset=='silk':
            p.hands[0]=pos+[-.094,-.022,.015],direction
            p.hands[1]=pos+[.105,-.011,-.032],direction
            r=turn(-.42 if s<0 else .31)@tilt(-.10+.17*push)
        else:
            p.hands[which]=pos,direction
            r=turn(-.33*j)
            if asset=='blossom':r=turn(.46)@tilt(-.47+.59*overridden)
            if asset=='cup':pos=pos-[0,.035,0];r=r*.78
        actors.append(p)
        props.append(prop(asset,pos,r))
    return actors,props
def friend(t):
    ph=phase(t)+1.51
    reunion=step(175.68,177.67,t)
    x=mix(5.67,place(t)+.216,step(175.82,177.43,t))
    z=-.74+.288*reunion
    u=step(176.68,178.44,t)
    p=Person('companion',x,.864+.011*cos(ph*2)*reunion,z,2.46-2.31*u,2.52-1.57*u,.126-.147*bell(177.43,.49,t),.07,
        joy=.38+.51*reunion,tint=(.268,.575,.696),walk=.173*sin(ph)*u)
    touch=interval(t,176.23,177.12,178.41,179.03)
    # Her companion offers an arm, and they move on together.
    p.hands[0]=mix(p.p+[.045,.021,.152],[place(t)+.204,1.028,-.249],touch),[.507,.08,.58]
    whisper=interval(t,176.48,177.27,177.46,178.14)
    p.angle[2]+=.166*whisper
    p.angle[0]+=.228*whisper
    p.hands[1]=p.p+mix([.014,.019,-.138],[-.077,.533,.132],whisper),[-.137,.928,.357]
    p.bl=blink(t,[176.35,178.22])
    p.close=.06+.16*reunion
    return p

def background(t,day):
    # Stagger the reaction through the room, with conversation continuing
    # at the distant tables. The annual banquet has a different guest list.
    audience=[]
    gifts=[]
    i=0
    for row in [0,1]:
        for s in [-1,1]:
            if day and s==1:continue
            for j in range(19 if not day else 11):
                x=(-2.92 if not day else 3.19)+j*.808+.28*row+.11*sin(j*7)
                z=s*(1.978+.794*row+.13*sin(j*13.7))
                i+=1
                rate=step(x-4.8,x-1.78,place(t))
                ready=step((166.45 if not day else 178.95)+((i*7)%11)*.071,(167.22 if not day else 179.82)+((i*7)%11)*.071,t)
                ready*=rate
                size=.98+.07*sin(i*47.)
                standing=(.51 if i%4==1 else .99)*ready*(i%5!=0)
                if row==1 and i%3==1:standing=1.
                h=(.485+.38*standing)*size
                angle=atan2(-z,place(t)-x)
                gesture=['toast','clap','admire','trade','clap'][i%5] if ready>.38 else 'audience'
                k=['scholar','companion','guest','guest','scholar','scholar','aunt','guest'][i%8]
                p=Person(k,x,h,z,angle,h=size,extra=True,tint=pal[i%6],seated=1-standing)
                phase=sin(i*43)+t*(8.96 if gesture=='clap' else 2.88)
                bones,digits=extra_pose(gesture,int(phase*40/(2*pi))%40)
                frame=transform(turn(angle-1.57)*size,p.p).astype('f4')@bones
                p.data=frame.transpose(0,2,1).tobytes(),digits
                audience.append(p)
    return audience

@lru_cache(maxsize=8)
def group(n,placeName):
    t=n/60.
    day=placeName=='courtyard'
    actors,props=courting(t,day)
    actors.append(singer(t,day))
    if not day:
        actors.append(friend(t))
        player,things=keeping_time(t)
        actors.append(player)
        props.extend(things)
    for p in actors:p.pack()
    return actors,background(t,day),props

metal=[172.021,172.712,173.397,173.759]
def keeping_time(t):
    x=3.498
    angle=atan2(.834,place(t)-x)
    ready=step(170.44,171.56,t)
    end=step(173.759,174.04,t)
    pat=sum(bell(v,.084,t) for v in metal)
    girl=Person('aunt',x,.592+.219*ready,-.781,1.83,angle,.086+.11*pat,.097,joy=.39,mode='grip',tint=(.607,.31,.214))
    cup=girl.p+[-.092,.377,.269]
    pos=cup+[.122,.154-.068*pat+.037*end,.004]
    girl.hands[0]=cup+[0,.024,0],[.14,.65,.42]
    girl.hands[1]=pos,[-.41,.43,.74]
    return girl,[prop('finial',pos,tilt(.39-.40*pat)),prop('cup',cup,np.eye(3)*.72)]
