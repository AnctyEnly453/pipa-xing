"""An interrupted greeting and the changing company around the player."""
from math import sin,cos,pi,atan2
import numpy as np
from functools import lru_cache
from blocking_days import Person,prop,hand,mix,keyed,blink,turn,tilt,bell,step
from performance import transform
from direction import extra_pose
A=np.array
START=9989/60
END=11592/60
red=(.806,.16,.211)
blue=(.19,.468,.56)
amber=(.622,.318,.15)
green=(.199,.522,.443)
orchid=(.598,.35,.59)
moss=(.371,.378,.265)
def span(t,a,b,c,d):return step(a,b,t)*(1.-step(c,d,t))
def face(p,look,blinks,t,lid=.04):
    p.look=look
    p.close=lid
    p.bl=blink(t,blinks)
    return p

# First guest. His smile opens on the intake of breath, then his eyes
# shift towards the shoulder which has just come between them.
host=keyed([
[166.40,.27,.553,-.122,2.13,2.17,.19,.16,.16],
[166.89,.25,.56,-.09,2.21,2.88,-.135,.19,.34],
[167.18,.191,.606,-.033,2.57,2.92,-.067,.35,.48],
[167.56,.065,.837,.028,2.67,2.88,.038,.12,.56],
[167.86,.009,.867,.071,2.72,2.99,.05,.158,.68],
[168.15,-.028,.865,.068,2.72,2.93,.042,.20,.61],
[168.39,.085,.878,-.034,2.41,2.49,-.064,-.09,.27],
[168.66,.11,.849,-.064,2.26,1.95,-.053,-.025,.065],
[169.17,.13,.87,-.073,2.49,2.01,-.031,.023,.075],
[170.49,.116,.863,-.05,2.42,2.25,.019,.057,.107],
[171.13,.056,.857,-.016,2.37,2.19,.069,.121,.15],
[171.63,.077,.873,-.032,2.32,1.64,.093,.076,.095],
[172.06,.121,.871,-.05,2.24,1.66,.14,.039,.35],
[172.66,.158,.84,-.095,2.13,1.29,.204,.153,.294],
[173.38,.223,.557,-.119,1.98,1.48,.24,.221,.19],
[178,.235,.547,-.136,1.97,2.24,.058,.096,.22]])
def shy(t):
    x,y,z,yaw,head,nod,lean,joy=host(t)
    p=Person('scholar',x,y,z,yaw,head,nod,lean,joy=joy,tint=blue)
    hello=step(167.18,167.91,t)
    # His open hand stops half way to her. He turns the abandoned gesture
    # into an adjustment of his own collar, then lets his arm fall.
    handUp=step(167.25,167.94,t)*(1.-.18*step(168.21,168.38,t))
    pos=p.p+mix([-.101,.083,.219],[-.374,.457,.137],handUp)
    pull=step(168.43,169.10,t)
    pos=mix(pos,p.p+[-.221,.266,.22],pull)
    adjust=span(t,171.15,171.81,172.14,172.75)
    pos=mix(pos,p.p+turn(yaw)@np.array([.164,.433,-.091]),adjust)
    pos=mix(pos,p.p+[-.086,.097,.173],step(172.29,172.93,t))
    # Left hand on the camera-facing side of the body.
    p.hands[1]=pos,mix([-.53,.61,-.178],turn(yaw)@np.array([-.31,.79,.41]),adjust)
    p.talk=.37*span(t,167.69,168.02,168.206,168.41)+.117*bell(171.39,.16,t)
    p.brow=.19*span(t,166.52,166.80,167.36,167.65)+.43*span(t,168.18,168.28,168.68,169.23)
    p.seated=1.-step(167.12,167.62,t)+step(172.68,173.35,t)
    face(p,-.0021*span(t,168.09,168.21,168.58,168.79),[166.65,168.32,171.53,172.12],t)
    return p

intrude=keyed([
[166.40,1.296,.542,.637,.61,1.92,.193,.165],
[167.45,1.243,.543,.639,1.27,2.872,-.123,.25],
[167.70,1.04,.619,.655,2.72,3.31,.032,.394],
[167.96,.679,.879,.62,3.18,3.48,-.05,.185],
[168.24,.128,.886,.458,3.42,3.53,.052,.223],
[168.51,-.228,.897,.312,3.491,3.56,.104,.269],
[168.76,-.282,.86,.265,3.66,3.69,.21,.36],
[169.18,-.274,.898,.235,3.44,3.19,.014,.115],
[169.76,-.235,.891,.232,3.08,2.87,.123,.25],
[170.29,-.234,.898,.242,2.99,2.36,.047,.18],
[171.05,-.29,.892,.43,2.38,2.09,.027,.138],
[171.59,-.075,.899,.554,1.789,.927,.076,.06],
[172.25,-.021,.882,.586,.96,-.48,.14,.113],
[173.26,.249,.882,.656,.23,-.401,.09,.145],
[179,.572,.551,.788,-.395,-.741,.067,.05]])
def eager(t):
    x,y,z,yaw,head,nod,lean=intrude(t)
    rush=span(t,167.62,168.22,169.65,170.57)
    p=Person('guest',x,y,z,yaw,head,nod,lean,h=1.028,tint=amber,joy=.20+.42*rush)
    p.seated=1.-step(167.64,167.98,t)+step(174,177,t)
    p.walk=.12*sin(13*t)*span(t,167.62,167.77,168.21,168.54)
    rot=turn(yaw)
    lift=span(t,167.72,168.20,168.33,168.73)
    give=span(t,168.68,169.24,170.04,171.54)
    # The cloth is folded low over the far arm. His nearer sleeve crosses
    # the other man's hand first, followed a beat later by his face.
    local=A([.214+.212*lift+.076*give,.20+.224*lift+.103*give,-.113])
    pos=p.p+rot@local
    p.hands[1]=pos,rot@A([.83,.22,.07])
    p.hands[0]=p.p+rot@(local+[.019,-.037,.154]),rot@A([.93,.12,-.08])
    silk=prop('silk',pos+rot@[-.069,.026,.039],turn(yaw-1.39)*.72)
    p.talk=.27*bell(168.51,.139,t)+.35*bell(168.79,.129,t)+.18*bell(169.11,.14,t)
    p.brow=.23*rush
    face(p,.001,[167.24,168.88,170.61,172.29],t)
    return p,silk

# The woman is coming from the rear of the room, not walking down a central aisle.
lead=keyed([
[166.45,-1.357,.866,-.827,.74,.675,.05,.082,.246],
[167.18,-.98,.86,-.543,.916,.369,.112,.052,.321],
[167.91,-.80,.88,-.19,.932,.269,.033,.045,.273],
[168.43,-.791,.868,-.074,1.07,.18,.046,.019,.281],
[168.92,-.829,.864,.134,1.41,.185,.093,.061,.295],
[169.38,-.887,.876,.321,1.63,.362,.065,.038,.334],
[169.69,-.931,.87,.451,1.86,.683,.124,.051,.328],
[170.05,-1.026,.877,.642,1.91,1.35,.06,.048,.215],
[170.59,-1.183,.868,.962,2.10,1.98,.046,.056,.132],
[171.49,-1.624,.865,1.407,2.53,2.71,.093,.06,.141],
[173.17,-2.296,.867,1.55,2.889,2.94,.125,.052,.166],
[174.49,-2.776,.861,1.49,2.81,2.95,.14,.057,.28],
[175.41,-3.124,.873,1.48,2.26,2.81,.22,.072,.28],
[175.91,-3.166,.804,1.51,1.84,2.44,.219,.307,.33],
[176.51,-3.171,.534,1.44,1.62,2.24,.124,.134,.30],
[177.03,-3.19,.531,1.43,1.82,2.42,.199,.091,.43],
[177.59,-3.24,.535,1.436,1.94,2.69,.12,.062,.81],
[178.11,-3.176,.543,1.434,1.91,2.40,-.016,-.05,.97],
[178.65,-3.151,.536,1.436,1.68,2.11,.044,.031,.83],
[179.41,-3.149,.533,1.42,1.66,1.888,.108,.045,.56]])
def woman(t):
    x,y,z,yaw,head,nod,lean,joy=lead(t)
    seat=step(175.68,176.54,t)
    ph=(z-x)*6.93
    p=Person('player',x,y+.009*sin(2*ph)*(1.-seat),z,yaw,head,nod,lean,tint=red,joy=joy,walk=.11*sin(ph)*(1-seat))
    p.seated=seat
    face(p,-.0029*span(t,168.65,168.78,169.35,169.55)+.0027*span(t,169.56,169.69,170.02,170.49),[167.21,169.54,171.79,174.55,176.32,177.97,179.61],t,
         .066+.14*bell(169.63,.187,t)+.17*bell(178.01,.58,t))
    p.lookY=-.002+.003*bell(169.11,.43,t)
    rot=turn(yaw)
    # Her hands stay occupied with the folds of her own robe, never reaching for a gift.
    gather=span(t,174.41,175.19,175.98,176.58)
    for j,s in enumerate([1,-1]):
        v=A([.122+.056*sin(ph+s*1.55)*(1-seat),-.196+.234*seat,.162*s])
        if j==1:v=mix(v,[.164,.078,-.118],gather)
        p.hands[j]=p.p+rot@v,rot@A([.22,-.72,-s*.18])
    return p
def companion(t):
    whisper=span(t,176.22,177.21,177.58,178.49)
    lean=bell(177.31,.6,t)
    f=Person('companion',-3.68+.09*lean,.541,1.40,.912,.47-.23*whisper,.101+.14*whisper,.065+.298*whisper,
             joy=.34+.52*step(177.25,178.51,t),seated=True,tint=(.237,.551,.55))
    pos=f.p+mix([-.056,.032,.218],[.244,.49,.123],whisper)
    f.hands[0]=pos,[.29,.67,-.39]
    face(f,-.001,[175.21,176.69,178.34],t)
    return f

# Other conversations continue around three round tables that sit off the
# axis of motion. Only a few of the guests turn to look at the interruption.
clusters=[(-1.74,-1.62,.53,5),(.873,-.401,.485,2),(2.21,-1.87,.46,5),(-4.33,-1.16,.52,5),(.01,-3.688,.45,5),(-3.47,2.29,.45,0)]
palette=[(.464,.252,.411),(.105,.389,.334),(.314,.461,.661),(.593,.296,.152),(.215,.448,.46)]
def coterie(t):
    actors=[];props=[]
    for k,(x,z,r,n) in enumerate(clusters):
        for j in range(n):
            a=[.03,-1.15][j] if k==1 else j*2*pi/n+.38*k+.26*cos(j*2.8)
            seat=.74+(j%2)*.069
            px=x+cos(a)*seat
            pz=z+sin(a)*seat
            if abs(px+.99)<.39 and pz>-.98:continue
            phase=t*(2.+j*.27)+17.6*j
            body=a+pi+.21*sin(j)
            react=span(t,167.57+.20*j,168.46+.13*j,170.12,171.73)*(j==2 or (k==1 and j==0))
            toward=atan2(-pz,-px)
            diff=atan2(sin(toward-body),cos(toward-body))
            head=body+.47*cos(phase*.55)+np.clip(diff,-.98,.98)*react
            gender=['companion','scholar','guest','aunt','scholar'][(j+k*2)%5]
            size=.974+.053*cos(j*14.+k)
            g=Person(gender,px,.517*size,pz,body,head,.095+.087*cos(phase)-react*.19,.09+.06*sin(phase),
                     h=size,seated=True,extra=True,tint=palette[(j+2*k)%5],joy=.31)
            action=(k+j)%4
            if action==0:
                # Turn to speak to a neighbour with one raised palm.
                g.hands[1]=g.p+turn(body)@A([.319,.294+.067*sin(phase),-.048]),[cos(body),.62,sin(body)]
            if action==1:
                sip=(.5+.5*sin(.807*phase))**3
                pos=g.p+turn(body)@A([.32-.18*sip,.15+.343*sip,.047])
                g.hands[0]=pos,[cos(body),.39,sin(body)]
                props.append(prop('cup',pos-[0,.028,0],np.eye(3)*.65))
            if action==2:
                g.hands[0]=g.p+turn(body)@A([.43,.125,.07*sin(phase)]),[cos(body),.1,sin(body)]
            if gender in ['scholar','guest']:
                g.mesh='extra_visitor' if (k+j)%3 else 'extra_elder'
            g.pack()
            actors.append(g)
    return actors,props
def banquet(t):
    man,silk=eager(t)
    cast=[woman(t),shy(t),man,companion(t)]
    crowd,props=coterie(t)
    props.append(silk)
    return cast,crowd,props
