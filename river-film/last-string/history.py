"""The lodging by the river. The shadow outside the paper becomes a reed."""
from currents import *
from mooring import Mesh,box,table,jar
from story import S,C
import stage

wood=(.36,.183,.105)
blackwood=(.238,.119,.088)
paper=(.961,.886,.763)
plaster=(.751,.723,.639)
ink=(.175,.186,.201)

def room():
    m=Mesh()
    # Raised floor, horizontal sill and plaster, darkened where the damp rises.
    for z in np.arange(-2.8,3.2,.185):
        box(m,(-1.44,-.031,z),(3.9,.06,.182),wood,421)
    box(m,(-1.55,1.35,-1.56),(4.22,2.7,.062),plaster,422)
    box(m,(.52,.315,.29),(.086,.63,3.65),plaster,422)
    for z in (-1.51,-.872,.953,1.88):
        box(m,(.51,1.49,z),(.094,2.88,.083),blackwood,421)
    for y in (.55,.681,1.898,2.4):
        box(m,(.505,y,0),(.137,.06,3.91),wood,421)
    for x in (-2.38,-1.05,.42):
        box(m,(x,1.31,-1.48),(.1,2.83,.11),blackwood,421)
    for x in np.arange(-2.61,.41,.19):
        box(m,(x,.36,-1.494),(.185,.72,.06),wood,421)
    # A bamboo mat, desk with a book face down, inkstone and brush on its rest.
    table(m,-.196,.633,.385,1.341,.468)
    for k in range(2):
        box(m,(-.655,.649+.037*k,.34),(.23,.033,.28),paper,425)
        box(m,(-.647,.668+.037*k,.342),(.254,.005,.294),slate,425)
    m.ellipsoid((-.453,.647,.527),(.077,.016,.036),ink,425,12)
    m.tube([(-.599,.685,.501),(-.36,.643,.467)],[.006,.005],wood,421,7)
    m.tube([(-.36,.643,.467),(-.314,.636,.458)],[.007,.001],ink,425,6)
    for j in range(3):
        box(m,(-.047,.635+.002*j,.395),(.365,.002,.27),paper,425)
    rng=np.random.default_rng(914)
    for x in np.arange(-.174,.100,.027):
        for z in np.arange(.298,.46-rng.uniform(0,.08),.021):
            for i in range(4):
                p=np.array([x,.641,z])+[rng.uniform(-.006,.004),0,rng.uniform(-.007,.007)]
                m.tube([p,p+[rng.uniform(-.006,.006),0,rng.uniform(-.006,.006)]],.0008,ink,425,3)
    table(m,-.784,.715,-1.22,1.368,.357)
    jar(m,-.89,.715,-1.19,.294,(.438,.561,.493))
    for j in range(8):
        box(m,(-.53,.73+.029*j,-1.19),(.231,.025,.174),slate if j%2 else plaster,425)
    return m

def sash():
    m=Mesh()
    # One light papered panel, hinged along the top edge.
    box(m,(0.,-.58,0.),(.016,1.145,1.77),paper,423)
    for z in np.linspace(-.884,.884,10):
        box(m,(-.019,-.578,z),(.031,1.15,.016),wood,421)
    for y in (-1.164,-1.059,-.189,-.09,0):
        box(m,(-.014,y,0),(.043,.026,1.786),wood,421)
    return m

def grove():
    m=Mesh()
    rng=np.random.default_rng(142)
    for n in range(89):
        x=rng.uniform(1.83,10.4)
        z=rng.uniform(-10.1,6.1)
        h=rng.uniform(2.41,6.11)
        dx,dz=rng.uniform(-.56,.56,2)
        green=rng.uniform(.7,1.29)*A([.24,.407,.251])
        radius=rng.uniform(.012,.033)
        for j in range(12):
            base=A([x+dx*j/12,-.52+h*j/12,z+dz*j/12])
            high=base+[dx/12,h/12,dz/12]
            m.tube([base,base+[0,.013,0],high],[radius*1.29,radius,radius*.92],green,424,6)
            if rng.random()>.33 or j<3:continue
            branch=A([rng.uniform(-.37,.37),.217,rng.uniform(-.53,.53)])
            m.tube([base,base+branch],[.005,.002],green,424,4)
            for k in range(10):
                leaf=base+branch*(.45+.052*k)
                reach=A([rng.uniform(-.132,.132),rng.uniform(-.196,.062),rng.uniform(-.22,.22)])
                mid=leaf+.38*reach+[0,.034,0]
                m.grid([[leaf,leaf+[0,0,.002]],[mid,mid+[.012,.016,.004]],[leaf+reach,leaf+reach+[0,.0006,0]]],green*.85,424)
    for n in range(93):
        x=rng.uniform(.81,3.46)
        z=rng.uniform(-3.32,3.77)
        h=rng.uniform(.49,1.73)
        if abs(z)<.72 and x<2.4:h*=.59
        base=A([x,-.26,z])
        delta=A([rng.uniform(-.29,.27),h,rng.uniform(-.34,.15)])
        gold=A([.697,.537,.263])*rng.uniform(.74,1.21)
        tip=base+delta
        m.tube([base,tip],[.006,.002],gold,424,5)
        for j in range(20):
            node=tip+[0,j*.011,j*.004]
            end=node+[rng.uniform(-.015,.015),rng.uniform(.021,.084),rng.uniform(-.03,.047)]
            m.tube([node,end],[.005,.00049],gold+[.138,.144,.179],424,3)
    return m

def songbird():
    m=Mesh()
    grey=(.255,.336,.423)
    m.ellipsoid((.0,.017,-.004),(.033,.037,.067),grey,427,15)
    m.ellipsoid((.0,.063,.045),(.028,.029,.029),grey,427,14)
    m.ellipsoid((-.026,.071,.057),(.003,.004,.004),(.981,.634,.15),427,9)
    m.tube([(0,.06,.064),(0,.058,.099)],[.008,.0004],blackwood,427,5)
    for j in range(4):
        m.tube([(.004*j-.009,0,-.046),(.01*j-.019,-.038,-.163)],[.012,.002],ink,427,6)
    for s in (-1,1):
        m.tube([(.01*s,-.003,.004),(.014*s,-.042,.015)],.002,blackwood,427,4)
        for i in range(10):
            m.tube([(.019*s,.023,.027-i*.005),(.12*s,.019,.023-i*.004),((.248-i*.012)*s,.010,-.053-i*.003)],[.015,.018,.004],np.array(grey)*(.57+.033*i),428,5)
    return m
def twig():
    m=Mesh()
    m.tube([(2.14,-.38,.096),(1.87,.751,.042),(1.62,1.07,-.159),(1.52,1.151,-.491)],[.026,.019,.014,.006],wood,421,6)
    return m
def wineFlask():
    m=Mesh()
    jar(m,-.35,.634,.301,.207,(.231,.412,.377))
    return m
def plan(scenes):
    stage.registry.update(lodging=room,panel=sash,bamboos=grove,cuckoo=songbird,perch=twig,flask=wineFlask)
    scenes('windowRain tapping unbarred','morning',28,'lodging bamboos perch')
    scenes('wings','beyond',28,'bamboos perch')
    scenes('drink','evening',29,'lodging bamboos perch flask')
    S(245.315,'windowRain',C(-.07,.837,1.362,-31,7,z=.235),C(-.048,.88,1.84,-44,5,z=.212),C(.018,.982,2.12,-61,4,z=.126))
    S(249.225,'tapping',C(.49,1.118,1.032,-95,2,z=-.253),C(.49,1.064,1.371,-84,4,z=-.162),C(.372,.969,1.635,-71,6,z=.009))
    S(252.115,'unbarred',C(.326,.86,1.21,-57,4,z=.092),C(.36,1.136,2.007,-63,5,z=.03),C(.716,1.217,2.167,-81,2,z=-.133))
    S(255.71,'wings',C(1.59,1.177,1.381,-99,1,z=-.249),C(1.66,1.231,.988,-92,4,z=-.202),C(2.56,1.89,2.305,-79,-3,z=.635))
    S(259.33,'drink',C(-.049,.767,1.04,-19,8,z=.207),C(-.071,1.058,1.483,-42,4,z=.098))
    # Let the singer register the phrase midway through the word 'alone'.
def fly(t):
    u=max(0,t-257.36)
    return [1.59+.81*u,1.14+.625*u+.045*sin(u*14),-.245+1.052*u]
def cast(t,place):
    if place=='beyond':return [],[prop('cuckoo',fly(t))]
    night=place=='evening'
    wake=step(246.53,249.103,t)
    turnHead=step(248.53,249.75,t)
    attending=span(t,251.06,252.68,255.76,256.67)
    openSash=step(252.76,255.14,t)
    sip=step(260.22,262.62,t) if night else 0.
    head=.96 if night else 1.871-1.85*turnHead
    nod=.211-.497*sip if night else .75-.53*wake-.28*openSash
    lean=.145-.09*sip if night else .785-.617*wake+.227*attending
    p=actor('poet',[-.16+.144*attending,.463+.123*attending,.027],1.39-.785*attending,head,nod,lean,
            seated=1.-.23*attending,tint=(.235,.387,.477),joy=.043)
    face(p,-.0023*turnHead,[247.16,248.59,251.34,253.56,255.49,260.73],t,.258)
    p.bl=max(p.bl,1-step(246.55,247.06,t))
    p.hands[0]=A([-.184,.657,.379]),[.849,-.128,.19]
    hinge=A([.537,1.877,.04])
    angle=tilt(-1.217*openSash)
    latch=hinge+angle@A([-.032,-1.137,.054])
    contact=step(251.08,252.45,t)
    palm=mix([-.055,.663,.297],latch,contact)
    # He gives the hinged panel its initial push; his elbow releases before full extension.
    palm[0]=min(.572,palm[0])
    palm=mix(palm,[.352,.683,.162],step(253.38,255.32,t))
    p.hands[1]=palm,[.84,.319,-.143]
    props=[prop('panel',hinge,angle),prop('bench',[-.16,-.03,.03])]
    if t<257.36:props.append(prop('cuckoo',fly(t)))
    if night:
        p.pack()
        target=(p.bones[1]@A([.096,.076,.003,1.]))[:3]
        orient=turn(head)@tilt(-.85*sip)
        cup=mix([-.143,.642,.358],target-orient@A([-.032,.067,0]),sip)
        p.hands[0]=cup+orient@A([0,.041,.036]),[.36,.77,-.31]
        p.hands[1]=[.113,.648,.266],[.482,-.15,.761]
        p.mode='grip'
        props.append(prop('teacup',cup,orient))
    return [finished(p)],props


