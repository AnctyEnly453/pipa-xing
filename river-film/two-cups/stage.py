import numpy as np
from math import sin,cos,pi
from models import Mesh
import witness
import coiffure
import places,player,motifs,extras,anatomy,cabin
from wardrobe import person
from shore import shore
from mount import horse
from objects import porcelain
from performance import step, bell, turn,tilt,transform,chain,frame_down,unit
A=np.array
def pour_set():
    p=porcelain().array()
    m=Mesh()
    for tag in (80,81,82,100,101):
        a=p[p[:,9]==tag].copy()
        if tag==100:
            a[:,:3]-=[-.138,1.071,-.304]
            a[:,9]=244
        elif tag<100:
            a[:,:3]+=[-.083,.145,0]
        else:a[:,1]+=.145
        m.chunks.append(a)
    m.tube([(.039+.048*t,.10*(1-t)+1.004,.014) for t in np.linspace(0,1,30)],.0028,(.88,.61,.242),245,10)
    return m
def tear():
    m=Mesh()
    m.ellipsoid((.058,.134,.049),(.0033,.006,.0027),168,10)
    m.ellipsoid((.058,.134,-.049),(.0033,.006,.0027),168,10)
    return m
def seated():
    m=Mesh()
    places.box(m,(0,.535,0),(.32,.27,.31),(.237,.092,.046))
    return m
registry=dict(styled=coiffure.styled,woman=player.woman,lute=player.lute,actor=anatomy.actor,skiff=cabin.barge,other=player.visitorBoat,veil=cabin.curtains,shore=shore,
              host=person,horse=extras.rider,crystal=extras.crystal,audience=extras.audience,pour=pour_set,tear=tear,chair=seated)
for group,names in [(places,'city salon gate bamboo cottage merchant flotilla'),(motifs,'vessel splash silks ribbons plum oriole ice mirror hairpin paper blueSilk')]:
    registry.update({n:getattr(group,n) for n in names.split()})
# environment number and cast list
singer='skiff woman lute chair'
both=singer+' other host'
stages={}
def add(names,look,cast):
    cast=cast.replace("woman","woman actor styled").replace(" veil","")
    if "skiff" in cast:cast+=" veil"
    for name in names.split():stages[name]=(look,cast.split())
add('ask joining listeners',0,both)
add('screen',0,singer+' veil')
add('tune perform hush alone cold',0,singer)
add('tears',0,singer+' tear')
add('fleet',0,both+' flotilla')
add('moon',0,'')
add('pour singleCup',1,'pour')
add('dance',0,singer+' ribbons')
add('pluck',3,'lute')
add('frost',4,'lute ice crystal')
add('silver',4,'vessel splash')
add('bird',4,'plum oriole')
add('charge',4,'horse')
add('rend',0,'silks flotilla')
add('capital capitalDusk festival',5,'city')
add('salon',6,'salon chair woman lute')
add('theatre',6,'salon chair woman lute audience')
add('danceCourt',6,'salon chair woman lute ribbons')
add('glass oldGlass dream',8,'mirror salon')
add('pin',6,'hairpin salon')
add('ash',6,'hairpin')
add('stain',6,'silks')
add('spring',5,'plum city')
add('gate',5,'gate')
add('leaving',5,'horse')
add('marriage',0,singer+' veil')
add('cargo',7,'merchant')
add('sail',7,'merchant '+singer)
add('hut canes',9,'cottage bamboo host')
add('wild',9,'bamboo plum oriole')
add('listener',0,'other host')
add('write written',10,'paper')
add('wet',10,'blueSilk')
add('farewell',0,both+' shore')
phrased={'arrival','adjust','testNotes','heldBreath','pressure','shutOut','bowHead','leftBehind','flourish','silkDance'}
add('arrival',0,'skiff woman lute')
add('adjust testNotes heldBreath pressure bowHead flourish',0,singer)
add('shutOut',6,'salon gate woman')
add('leftBehind',7,'skiff merchant woman')
add('silkDance',6,'salon woman streamers')
def streamers():
    m=Mesh()
    for i,col in enumerate([(.99,.401,.102),(.88,.061,.146)]):
        for a,b,c in [(-1,.83,col),(.83,.93,(1.,.854,.544)),(.93,1.,col)]:
            m.grid([[(k,w,0.) for w in [a,b]] for k in range(38)],c,270+i)
    return m
registry['streamers']=streamers

def pick():
    m=Mesh()
    for s in (-1,1):
        coords=[(0,.003),(.09,.010),(.53,.012),(.78,.008),(1.,.0006)]
        m.grid([[(.091+.076*t,.039+.015*t+u*w,-.037-.031*t+s*.0013) for u in [-1.,-.84,.84,1.]] for t,w in coords],(.91,.64,.32),315)
    return m
registry['pick']=pick
recited={'flourish','release','silence','hover','gather','stroke'}
add('stream',11,'')
add('silence hover release',0,singer)
add('gather stroke',0,singer+' pick')
def wedding():
    m=Mesh()
    us=np.linspace(-1.,1.,73)
    for front in [-1,1]:
        rows=[]
        for v in np.linspace(.001,1.,43):
            radius=.180*np.sin(min(1.,v*2.3)*np.pi*.5)+.066*v*v
            line=[]
            for u in us:
                a=u*1.5708
                r=radius+v*.010*np.cos(a*24.)
                line.append([-.078+front*r*np.cos(a),.311-v*v*.546+.007*np.cos(u*14.)*v,v*.025+r*np.sin(a)])
            rows.append(line)
        m.grid(rows,(.78,.175,.096),316 if front>0 else 317)
    return m
registry['wedding']=wedding
remembered={'sheathe','smooth','speak','salon','theatre','danceCourt','bride','sail','waiting','winterBoat','awaken','weep',
            'attend','reply','encore','quick','lament','compassion','threshold'}
add('sheathe smooth speak',0,singer+' pick')
add('threshold',6,'salon gate woman')
add('bride',0,'skiff chair woman wedding')
add('sail',7,'skiff merchant chair woman')
add('waiting winterBoat awaken weep',0,'skiff chair woman')
add('attend reply encore quick lament compassion',0,singer)
registry.update(poet=witness.poet,robe=witness.robe)
add('witness raiment',0,'other robe poet')
add('exchange',0,'skiff woman lute chair other robe poet')
add('residence',9,'cottage bamboo robe poet')
def shift(t,name):
    if name in ('ask','joining'):
        u=step(28.47,37.44,t)
        return A([6.88-3.29*u,0.,5.10-2.82*u])
    if name in ('listener','witness','raiment'):return A([1.,0,0])
    if name=='farewell':
        u=step(325.60,335.2,t)
        return A([3.60+4.77*u,0.,2.28+.88*u])
    return A([3.60,0.,2.28])
def listener(t,offset,house):
    base=offset+A([-1.,.42+.012*sin(1.39*t),0])
    if house:base=A([0,.286,.13])
    intimate=bell(241.8,1.18,t)+bell(272.2,2.21,t)
    sorrow=step(298.1,300.6,t)*(1-step(304.1,306.6,t))
    pitch=.102+.039*sin(t*1.10)+.14*intimate+.12*sorrow
    yaw=2.89+.088*sin(t*.66)
    nod=.16+.116*sin(.97*t)+.23*sorrow+.17*bell(309,1.2,t)
    faceYaw=yaw-.24+.17*cos(.73*t)
    if t>=235.5:
        faceYaw,nod,pitch=witness.keys(t)
        yaw=2.59+.032*sin(t*.77)
    pelvis=base+A([0,.885,0])
    r=turn(yaw)
    body=r@tilt(pitch)
    neck=pelvis+body@A([0,.481,0])
    out=[transform(r,pelvis),transform(body,pelvis),transform(turn(faceYaw)@tilt(nod),neck)]
    for s in (-1,1):
        ankle=base+r@A([-.071*s,.074,.084*s])
        a,b,_=chain(pelvis+r@A([0,0,.089*s]),ankle,r[:,0],.423,.409,r[:,2])
        out.extend([a,b,transform(r,ankle)])
    for s in [-1,1]:
        offer=(bell(25.2,.9,t)+bell(36.54,.92,t)+bell(273.62,1.5,t)) if s==-1 else 0.
        wrist=pelvis+r@A([.171+offer*.19,.093+.259*offer,s*.085])
        if s==-1:wrist=wrist*(1.-sorrow)+(neck+r@A([.14,.065,-.11]))*sorrow
        shoulder=pelvis+body@A([-.012,.405,.171*s])
        a,b,elbow=chain(shoulder,wrist,r@A([-.48,-.86,.60*s]),.276,.267,r[:,2])
        out.extend([a,b,transform(frame_down(wrist-elbow,r[:,2]),wrist)])
    return np.asarray(out,'f4')
def settings(t,name):
    look,objects=stages[name]
    warm=float(look in (5,6,8))
    if name in ('capitalDusk','leaving','oldGlass','ash'):warm=.22
    if name=='gate':warm=1.-step(181,190,t)
    if name=='dream':warm=step(221.5,223.6,t)
    if name=='salon' and t>220:warm=.61
    if name=='pin':warm=.45
    if name=='sail':warm=.40*(1-step(204,210,t))
    opening=step(40.74,43.40,t)
    if name=='marriage':opening=1.-.74*step(194.5,198.5,t)
    curtain=(.29+.64*opening) if t>35 else (.43-.15*step(26.5,29,t))
    birdAt=t-(255.59 if name=='wild' else 89.77)
    bird=A([-1.35+.76*birdAt,1.21+.146*birdAt+.117*sin(birdAt*3.2),.41-.062*birdAt])
    crack=113.966
    burst=max(0.,t-crack)*.39
    gate=1.-step(181.6,188.54,t)
    ax=shift(t,name)
    light=(-1.277,1.86,.768)
    if look==6:light=(-.84,1.47,-.25)
    if name in ('listener','witness','raiment'):light=(1.6,1.32,.37)
    sailing=step(202.36,210.2,t)
    if name=='cargo':sailing=0.
    merchant=A([0.,0.,0.]) if name=='cargo' else A([2.6+6.8*sailing,0.,-1.9-6.1*sailing])
    gap=.15 if t<35.5 else (.25+.75*step(39.82,42.61,t))
    if name in ('alone','cold','sail'):gap=.83
    if name=='marriage':gap=1.-.72*step(194.69,198.79,t)
    if name=='arrival':
        gap=.04+.94*step(40.82,42.72,t)
    if name=='shutOut':
        gate=.72*(1-step(54.41,56.12,t))
        warm=1.-.78*step(55.04,56.53,t)
    if name=='threshold':
        gate=.72*(1-step(188.58,191.51,t))
        warm=1.-.90*step(188.21,191.51,t)
    if name=='leftBehind':
        elapsed=t-59.68
        merchant=A([3.19+2.38*elapsed,0.,-6.21-elapsed*1.71])
    return dict(openDrape=gap,stage=float(look),warmth=warm,visitorShift=ax,curtainGap=curtain,
                progressFrost=step(93.51,99.83,t),burstTime=burst,crackLine=step(110.80,113.98,t),
                tearSilk=step(129.33,135.49,t) if name=='rend' else 0.,wineStain=step(174.47,177.44,t) if name=='stain' else 0.,
                gateOpen=gate,birdAt=bird,merchantShift=merchant,lamplight=light,
                liquid=step(37.941,39.04,t)*(1.-step(39.87,40.34,t)) if name=='pour' else step(259.7,261.2,t)*(1.-step(262.6,263.3,t)),
                penProgress=step(274.94,281.69,t) if name=='write' else .918+.082*step(320.78,324.83,t),
                blueWet=step(310.56,314.83,t),tornPin=step(173.44,174.03,t) if name=='pin' else .98,
                cheek=step(227.19,230.26,t) if t<240 else step(301.69,304.57,t))
seeds=np.random.default_rng(1993).random((760,6))
def stream(points,r,kind,spin=0):
    n=len(points)
    return np.column_stack((points,np.broadcast_to(r,n),np.full(n,kind),np.broadcast_to(spin,n)))
def particles(t,name,cam,warm):
    items=[]
    g=seeds
    if name in ('festival','capital','capitalDusk','spring'):
        x=g[:127,0]*38-19
        y=np.mod(g[:127,1]*18+t*.367,18)
        z=-g[:127,2]*23.
        items.append(stream(np.column_stack([x,y,z]),.043+g[:127,5]*.061,9))
    if name in ('danceCourt','salon','theatre','dance','silkDance','bird','spring','dream','festival','marriage','wild','gate','leaving'):
        n=161
        x=np.mod(g[:n,0]*7+t*.59,7.)-3.5
        y=np.mod(g[:n,1]*4.-.47*t+.12*np.sin(g[:n,5]*33+t*3),4.)
        z=g[:n,2]*6-2.6
        items.append(stream(np.column_stack([x,y,z]),.014+.033*g[:n,3]**3,8,g[:n,5]*32+t*3.3))
    if name in ('charge','leaving'):
        origin=116.75 if name=='charge' else 183.76
        for j in range(5 if name=='charge' else 2):
            base=t-origin
            x=(base*4.31+j*4.457)%23.-8.
            z=-(j*3.16%7.4)
            f=seeds[:167]
            age=(base+f[:,0]*.64)% .64
            pos=np.column_stack([x-age*4.7+(f[:,1]-.5)*1.27,age*(1.2+1.52*f[:,3])-5.3*age*age,z+(f[:,2]-.5)*.52])
            items.append(stream(pos,.007+.018*f[:,5]**2,0))
    if name=='silver':
        dt=(t-113.966)*.39
        if dt>0:
            a=g[:,1]*6.28
            distance=.074+dt*(.24+g[:,0]*3.24)
            y=.59+g[:,4]*.235+(g[:,2]*3.23-.17)*dt-2.27*dt*dt
            items.append(stream(np.column_stack([np.cos(a)*distance,y,np.sin(a)*distance]),.004+g[:,5]**3*.036,0))
    if name=='stain':
        dt=t-174.67
        if 0.<dt<1.63:
            pts=g[:112,:3].copy()
            pts[:,0]=(pts[:,0]-.5)*1.12*dt
            pts[:,1]=1.+(pts[:,1]*1.24)*dt-1.3*dt*dt
            pts[:,2]=.09+pts[:,2]*dt*.17
            items.append(stream(pts,.004+g[:112,5]*.018,0))
    if name=='raiment':
        from performance import transform
        for i,start in enumerate([309.91,311.56,312.45]):
            dt=(t-start)/.47
            if 0<=dt<=1.:
                bone=listener(t,shift(t,name),False)[1]
                mark=bone@A([.138+.004*dt,.526-.161*dt*dt,-.029-.009*i,1.])
                items.append(stream([mark[:3]],.0044,0))
    if name=='wet' and t<310.58:
        dt=(t-309.40)/1.18
        items.append(stream([[.012,1.59-.56*dt*dt,.12-.074*dt]],.033,0))
    if name in ('ask','fleet','farewell','joining','sail','hut','canes','cold','alone','moon','listeners'):
        g=g[:33]
        items.append(stream(np.column_stack([np.mod(g[:,0]*24+t*.72,24.)-12,np.mod(g[:,1]*5-t*.54,5.),g[:,2]*14-4]),.035+.058*g[:,3],4,g[:,5]*22+t*2.6))
    if name in remembered or name in recited or name in phrased or name in ('frost','silver','hush','glass','oldGlass','salon','pin','ash','tune','screen','perform','pluck','tears','write','written'):
        g=seeds[:165]
        p=g[:,:3]*[3.9,2.15,1.99]-[1.90,-.23,1.16]
        p[:,0]+=.19*np.sin(t*.77+g[:,3]*28)
        p[:,1]+=.17*np.cos(t*.89+g[:,4]*32)
        items.append(stream(p,.0009+.0027*g[:,3]**4,5,g[:,5]))
    return np.concatenate(items) if items else None
