"""Blocking for the wedding, two moored vessels, and the waiting room."""
from table_scene import *
START=11592/60
END=14626/60
def bob(t):return .018*sin(t*1.39)
def board(t):return A([0.,.413+bob(t),0.])
dusk=(.421,.279,.404)
slate=(.214,.368,.486)
amber=(.493,.282,.134)
matron=(.421,.219,.299)
def actor(name,xyz,yaw,head,nod,lean,**kw):
    kind={'merchant':'guest','poet':'scholar','clerk':'scholar'}.get(name,name)
    p=Person(kind,*xyz,yaw,head,nod,lean,**kw)
    if kind!=name:p.mesh='person_'+('traveller' if name=='clerk' else name)
    return p
def finished(p):
    p.pack()
    return p
def boneProp(name,matrix):
    return name,matrix.T.tobytes()
def wrap(p):return boneProp('wrap',p.bones[0])
def raiseVeil(t):return step(193.57,195.85,t)
def bridal(t):
    deck=board(t)
    lift=raiseVeil(t)
    early=span(t,193.22,193.78,195.74,196.63)
    turnEyes=step(195.82,196.88,t)
    smile=bell(197.36,.522,t)
    wife=actor('player',deck+[-.245,.52,.077],1.429,1.42-.678*turnEyes,.289-.223*turnEyes,.071,
               joy=.084+.324*smile,tint=(.83,.109,.163),seated=True)
    face(wife,-.0022*turnEyes,[195.23,195.96,197.54],t,.113)
    husband=actor('merchant',deck+[.429,.535,-.098],2.027,2.52+.42*step(195.21,196.4,t),.12+.04*sin(t),.057+.16*smile,
                  joy=.33,tint=(.558,.15,.13),seated=True)
    face(husband,.0009,[194.6,196.28,198.52],t)
    # The bride pinches the front edge. Both the pinch and the cloth use her head frame.
    wife.pack()
    hem=(wife.bones[1]@np.r_[.124-.13*step(.90,1.,lift),-.155+.449*lift,.102,1.])[:3]
    rest=wife.p+[-.103,.046,.21]
    wife.hands[0]=mix(rest,hem,early),[.20,.66,-.49]
    husband.hands[1]=mix(husband.p+[-.005,.066,.207],deck+[.085,.722,.218],step(196.53,197.55,t)),[-.79,.23,.32]
    meet=step(196.78,197.7,t)
    wife.hands[1]=mix(wife.p+[.122,.044,.21],deck+[.039,.735,.219],meet),[.861,.23,.35]
    return [finished(wife),finished(husband)], [boneProp('bridalVeil',wife.bones[1]),prop('joyRoom',[0,bob(t),0]),
        prop('bench',deck+[-.245,0,.077]),prop('bench',deck+[.421,0,-.09])]
def ship(t):
    age=max(0.,t-205.97)
    path=age-.72*(1.-np.exp(-age/.72))
    return np.array([1.825*path,.018*sin(t*1.48+.59),-2.332-.81*path])
def lightboat(t):
    return np.array([1.74*(t-215.61),.022*sin(t*1.47),-6.85-.31*(t-215.61)])
def release_edge(t):
    return np.array([.029,.032,-.014])

def trade(t):
    base=ship(t)
    hear=step(200.63,201.46,t)
    receive=step(201.34,203.24,t)
    read=step(203.27,204.51,t)
    turnBack=step(204.92,206.54,t)
    # He begins by facing his wife; his eyes go to the invoice before his torso turns.
    husband=actor('merchant',base+[-.03+.159*receive+.203*turnBack,1.305,.667-.19*turnBack],1.73-.894*receive-.37*turnBack,
                  1.81-1.865*hear+.573*read-.49*turnBack,.23-.267*hear+.426*read,.116+.096*read,h=1.025,joy=.221-.15*hear,tint=amber)
    face(husband,-.0027*span(t,200.51,200.69,201.13,201.44),[199.12,200.82,204.42,207.38],t)
    husband.lookY=-.0035*read
    clerk=actor('clerk',base+[1.063-.177*receive,1.297,.386],2.774,2.766,.109+.12*bell(202.85,.49,t),.133,
                tint=(.232,.408,.329),joy=.18)
    clerk.talk=.27*bell(200.74,.144,t)+.23*bell(201.06,.093,t)
    invoice=mix([.835,1.63,.393],[.482,1.657,.619],step(200.21,202.33,t))
    invoice=mix(invoice,[.345,1.531,.82],step(203.12,204.12,t))
    invoice=mix(invoice,[.612,1.529,.603],turnBack)+base
    receiveDoc=step(201.73,202.96,t)
    clerk.hands[1]=mix(invoice+release_edge(t),clerk.p+[-.17,-.119,.141],step(203.14,203.64,t)),[-.83,.28,.37]
    husband.hands[1]=mix(husband.p+[.15,.013,.094],invoice+[-.035,.049,.032],receiveDoc),[.72,.50,-.15]
    husband.hands[0]=mix(husband.p+[-.109,.101,.148],invoice+[-.056,.074,.057],read),[.68,.49,.31]
    # She finishes the knot while he is already answering someone else.
    tension=span(t,198.94,199.77,200.10,200.81)
    watch=step(200.87,201.86,t)
    loosen=step(202.338,203.91,t)
    left=step(205.93,207.39,t)
    relax=step(208.21,210.488,t)
    wife=actor('player',[-.227,1.332+bob(t),-1.026+.079*relax],-1.09+.23*left,
                -1.167+.053*watch+.755*left,.306-.339*watch+.025*left+.113*relax,
                .159+.06*tension-.116*loosen+.091*left-.086*relax,
                joy=.17-.106*watch,tint=dusk)
    wife.talk=.16*bell(200.995,.232,t)
    face(wife,.0021*span(t,201.06,201.2,202.24,202.63),[198.99,201.03,203.68,206.94,209.18],t)
    husband.pack()
    tie=(husband.bones[0]@np.array([.116,.329,.017,1.]))[:3]
    tip=tie+[.025+.022*tension,-.015,.012]
    release=step(201.11,202.41,t)
    wife.hands[1]=mix(tie+[-.027-.047*tension,-.027,.005],wife.p+[-.094,.041,-.149],release),[.121,.266,-.87]
    # The near hand relaxes more slowly, with a short hesitation after he has turned.
    right=mix(tip,[-.019,1.56,-1.368],step(200.82,201.77,t))
    right=mix(right,wife.p+[.173,-.095,-.152],loosen)
    wife.hands[0]=right,mix([-.131,.564,-.78],[.033,-.841,-.36],loosen)
    releasePaper=turn(-1.14+.29*read+.25*turnBack)@tilt(-.12)
    props=[prop('freight',base),prop('manifest',invoice+[.014,-.028,.011],releasePaper),prop('tie',tie,turn(husband.yaw-1.57))]
    return [finished(wife),husband,finished(clerk)],props

offering=keyed([[210.41,-.012],[211.81,-.012],[213.16,.179],[214.06,.291],[230.3,.291]])
doze=keyed([[210.3,1.02,.289,.121],[211.78,.66,.192,.151],[213.08,.25,.082,.183],
            [214.11,-.23,.016,.151],[215.67,-.317,.045,.106],[217.29,.433,.115,.10],
            [218.16,.847,.24,.135],[219.37,1.235,.284,.206],[221.53,1.407,.372,.221],
            [225.91,1.407,.359,.195],[226.51,1.681,.076,.09],[227.1,2.005,-.114,.021],
            [227.86,2.17,.040,.071],[229.24,1.73,.127,.116],[230.514,1.43,.245,.148],
            [232.86,1.33,.242,.103]])
def waiting(t):
    head,nod,lean=doze(t)
    deck=board(t)
    waking=step(225.94,226.54,t)
    wife=actor('player',deck+[-.098,.517,.018],1.06+.403*step(217.38,220.1,t),head,nod,lean,seated=True,tint=dusk,joy=.094)
    expectation=span(t,211.43,212.07,214.73,216.54)
    wife.joy+=.27*expectation
    sigh=step(227.43,228.66,t)
    face(wife,.0029*expectation+.0027*bell(227.025,.54,t),[211.34,213.74,217.1,219.59,227.28,229.58],t,.12+.14*sigh)
    wife.feel=(.38+.34*sigh,.12+.24*bell(226.77,.49,t),.36*sigh,.14)
    wife.bl=max(wife.bl,span(t,219.56,220.89,226.08,226.37))
    wife.lookY=-.0027+.0029*expectation+.0041*bell(226.86,.39,t)
    cup=deck+[offering(t)[0],.517,.343]
    pos=cup+[-.04,.028,-.007]
    wife.hands[1]=mix(pos,wife.p+[.147,.049,.196],step(214.18,216.62,t)),[.83,-.238,.319]
    hold=step(217.21,218.81,t)
    fingers=wife.p+mix([-.14,.023,.238],[-.044,.39,.174],hold)
    reach=span(t,225.5,225.92,226.47,228.07)
    fingers=mix(fingers,wife.p+[-.105,.581,.149],reach)
    if t>=226.:wife.mode='pluck'+str(-round(9*step(226.15,227.72,t)))
    # When the fingers close after waking, they find the edge of the shawl.
    wife.hands[0]=fingers,[.327,.821,-.202]
    props=[prop('teacup',deck+[-.185,.518,.483]),prop('teacup',cup),prop('desk',deck),prop('bench',deck+[-.098,0.,.018])]
    if t<220:props.append(prop('passingBoat',lightboat(t)))
    wife.pack()
    props.append(boneProp('mantle',wife.bones[0]))
    return [wife],props
