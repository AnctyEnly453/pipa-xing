"""Final encounter on the two boats. All cues are absolute studio times."""
from currents import *
from captions import lines
import story

spoken=np.array([s for _,row in lines for s in row if 243.7<s<281])
def speaking(t):
    dt=spoken-t+.045
    return .33*np.exp(-(dt/.098)**2).sum()

# Use prominent attacks from the recording, spaced so the wrist can recover.
notes=[]
for at,value,band in story.hits:
    rapid=289.6<at<294.1 or 322.75<at<324.1
    if band or at<288.94 or at>324.84:continue
    if value<(.60 if rapid else .82):continue
    if notes and at-notes[-1][0]<(.128 if rapid else .31):continue
    notes.append((at,value))
notes=np.array(notes)
def stroke(t):
    dt=t-notes[:,0]
    impulse=np.exp(-((dt-.037)/.072)**2)-.52*np.exp(-((dt+.049)/.052)**2)
    return np.dot(impulse,notes[:,1])*.67

# Head, inclination, torso pitch, angle of the lute. Eyes have their own cues.
response=keyed([
[243.75,.976,-.02,.08,.426],[258.,1.21,.166,.128,.414],
[262.83,1.24,.23,.138,.45],[263.43,1.06,.022,.14,.42],
[264.06,.91,-.10,.098,.39],[266.64,1.02,.06,.063,.47],
[268.81,1.49,.27,.191,.36],[270.06,1.69,.28,.411,.31],
[270.93,2.01,.22,.12,.32],[272.11,2.40,.09,.075,.165],
[273.25,1.78,.08,.067,.19],[275.38,1.49,.169,.085,.171],
[277.52,1.32,.16,.075,.19],[279.73,.77,.24,.05,.25],
[281.15,.63,.096,.045,.26],[282.95,.68,.156,.079,.28],
[284.45,.72,.109,.049,.25],[286.24,.78,.09,.026,.23],
[287.26,1.34,.265,.16,.22],[287.95,1.39,.266,.37,.31],
[288.65,1.43,.205,.12,.54],[289.56,1.26,.195,.084,.63],
[291.34,1.12,.30,.15,.63],[293.82,1.38,.215,.10,.67],
[295.68,1.63,.10,.09,.51],[297.39,1.29,.29,.19,.56],
[299.27,1.22,.251,.15,.55],[305.2,1.37,.197,.106,.53],
[310.2,1.54,.224,.129,.49],[316.25,1.54,.238,.118,.46],
[318.34,1.11,.016,.091,.45],[320.3,1.0,.056,.098,.47],
[323.68,1.08,.048,.067,.473],[325.78,1.38,.208,.135,.46],
[327.68,1.03,.062,.093,.424],[335.,1.01,.08,.072,.406]])
fingerboard=keyed([[261.,.137],[269.74,.20],[285.,.157],[288.62,.114],[289.76,.254],
 [290.33,.163],[291.11,.126],[292.56,.273],[293.23,.208],[294.31,.137],[295.22,.189],
 [296.2,.273],[297.3,.215],[298.36,.135],[302.2,.213],[310.,.228],[315.71,.261],
 [319.5,.192],[322.34,.252],[324.83,.14],[327.8,.112]])
def singer(t):
    stand=span(t,270.06,271.18,287.49,288.53)
    offset=span(t,271.24,272.61,286.8,287.61)
    head,nod,lean,roll=response(t)
    beat=stroke(t)
    breath=.0035*sin(t*1.79)+.009*bell(285.68,.63,t)
    rec=span(t,262.89,263.18,264.99,268.54)+span(t,279.2,280.64,286.35,287.24)
    glint=span(t,317.19,317.56,324.69,325.17)
    p=actor('player',board(t)+[.016-.295*offset,.357+.535*stand+breath,.092+.119*stand],
            1.37+.35*offset,head,nod+.018*beat,lean+.027*beat,joy=.044+.134*bell(285.7,1.2,t)+.112*step(326.37,328.8,t),
            seated=1-stand,tint=(.521,.087,.128))
    p.mesh='person_singer'
    p.walk=-.091*bell(271.76,.26,t)+.087*bell(287.19,.25,t)
    p.angle[3]=roll+.009*beat+.18*stand
    p.angle[4]=.294+.09*stand
    face(p,-.001-.002*rec-.002*glint-.004*bell(272.29,.33,t),[262.21,265.28,269.0,273.57,279.73,282.16,286.81,289.20,292.49,297.68,313.46,317.71,321.87,325.92,328.74],t,.161-.115*rec)
    p.lookY=-.0031+.0037*rec+.0041*glint
    p.bl=max(p.bl,.94*span(t,294.51,295.77,296.57,297.23))
    p.feel=(.43+.21*rec,.12,.31,.15+.25*glint)
    p.playing(beat,fingerboard(t)[0]+.007*sin(t*21.2)*span(t,289,290,324,325))
    carrying=1.-step(288.34,288.94,t)
    contact,direction=p.hands[0]
    if carrying:
        p.hands[0]=contact+A([.027*stand,-.123+.081*stand,.009])*carrying,direction
    # After the final run, the fingertips hover, then rest across the strings.
    arrest=step(324.89,326.34,t)
    if t>324.89:
        p.hands[0]=contact+[.023*arrest,.042*arrest,.033*bell(325.41,.283,t)],tilt(.52-.54*arrest)
        p.mode='pluck'+str(round(beat*10+arrest*9))
    return finished(p)

def poetBase(t):
    return A([1.256,.841+.012*sin(t*1.39),2.339])
def host(t):
    invite=span(t,271.89,273.24,274.47,276.08)
    promise=span(t,275.81,277.42,281.61,285.85)
    rise=span(t,270.72,272.,287.71,288.78)
    moved=step(297.25,307.4,t)
    bow=span(t,310.3,312.44,315.74,317.69)
    wipe=span(t,318.65,320.46,321.52,323.18)
    sigh=bell(307.92,.64,t)
    nod=.015-.24*rise+.048*sin(1.37*t)+.315*bow+.218*wipe+.108*moved
    lean=.115+.126*invite+.072*promise+.129*bow+.06*wipe-.037*sigh
    p=actor('poet',poetBase(t)+[0,.004*sin(1.53*t)+.009*sigh,0],-2.48,
            -2.07-.168*rise-.20*bow-.32*wipe,nod,lean,seated=True,tint=slate,joy=.096+.141*promise-.061*moved)
    face(p,.0016,[244.34,264.23,267.43,270.87,273.51,276.48,279.54,282.95,286.96,291.73,296.49,301.33,306.81,308.86,312.29,316.98,321.82,324.33,329.45],t,.135+.173*moved)
    p.talk=speaking(t)
    p.brow=.29*moved
    p.bl=max(p.bl,.98*span(t,319.73,320.48,321.57,322.15))
    p.lookY=-.001+.004*rise-.0027*bow
    aim=p.p+[-.231-.153*invite,.045+.32*invite,-.16-.136*invite]
    aim=mix(aim,p.p+[-.117,.342,-.072],promise)
    p.hands[1]=aim,[-.477,.64,-.44]
    if wipe:
        p.pack()
        # Follow the moving cheek in head coordinates.
        dab=step(320.42,321.54,t)
        point=(p.bones[1]@A([.077,.135-.031*dab,-.042-.015*dab,1]))[:3]
        p.hands[1]=mix(aim,point,wipe),[.11,.94,.08]
    return finished(p)

def witnesses(t):
    # Two guests seated astern, a little apart. One turns away first.
    team=[]
    props=[]
    for i in range(2):
        w=step(298.87+i*2.27,300.83+i*2.46,t)
        pos=poetBase(t)+[1.075+i*.792,.015, .23-i*.392]
        p=actor('guest' if not i else 'clerk',pos,-2.53,-2.38+(.613 if not i else -.396)*w,
                .038+.30*w,.147+.097*w,seated=True,tint=(.30,.405,.325) if not i else (.458,.316,.24),joy=.04)
        face(p,.0006,[298.79+i,301.41+i,305.63+i],t,.25)
        p.bl=max(p.bl,.9*w)
        p.pack()
        k=1 if not i else 0
        spot=(p.bones[1]@A([.086,.149 if not i else .155,-.029 if not i else .056,1.]))[:3]
        p.hands[k]=mix(p.p+[-.212,.045,-.074],spot,w),[-.31,.94,.14]
        team.append(finished(p))
        props.append(prop('bench',pos-[0,.49,0]))
    return team,props
def encounter(t,guests=False):
    team=[singer(t),host(t)]
    props=[prop('bench',poetBase(t)-[0,.49,0]),prop('bench',board(t)+[.009,-.118,.086])]
    if guests:
        extras,furniture=witnesses(t)
        team+=extras
        props+=furniture
    return team,props




