from models import Mesh
from landing import profile
from math import cos,sin,pi
import numpy as np
from scipy.interpolate import PchipInterpolator
skin=(.716,.409,.262)
nearblack=(.058,.035,.030)
boot=(.142,.075,.043)
twill=(.78,.718,.565)
gold=(.78,.473,.182)
ash=(.274,.239,.217)
random=np.random.default_rng(3331)

def face(m,guest):
    # Sculpt the nasal bridge, chin, lips, eye sockets and brow into the same skin.
    keys=np.asarray([
      [-.035,-.008,.047,.047],[.048,.002,.050,.051],[.064,.036,.042,.041],
      [.076,.023,.064,.056],[.095,.007,.080,.066],[.124,-.004,.091,.072],
      [.152,-.008,.097,.081],[.179,-.014,.099,.080],[.211,-.019,.102,.077],
      [.235,-.023,.094,.069],[.262,-.029,.066,.055],[.273,-.028,.014,.020]])
    yy=np.linspace(-.035,.273,69)[:,None]
    a=np.linspace(-pi,pi,81)[None,:]
    center,rx,rz=PchipInterpolator(keys[:,0],keys[:,1:])(yy[:,0]).T
    def bump(h,angle,w,d):return np.exp(-((yy-h)/w)**2-((abs(a)-angle)/d)**2)
    r=.016*bump(.152,0,.035,.206)+.022*bump(.131,0,.011,.198)+.009*bump(.126,.19,.006,.133)
    r+=.008*bump(.102,0,.004,.327)+.006*bump(.095,0,.004,.264)
    r+=.005*bump(.142,.72,.012,.30)-.009*bump(.163,.49,.010,.28)+.006*bump(.178,.42,.006,.35)
    x=center[:,None]+rx[:,None]*np.cos(a)+r
    z=rz[:,None]*np.sin(a)
    pts=np.stack(np.broadcast_arrays(x,yy,z),axis=-1)
    m.grid(pts,skin,122)
    for s in [-1,1]:
        m.ellipsoid((-.033,.135,s*.070),(.017,.026,.0095),skin,122,10)
        m.tube([(-.029,.148,s*.079),(-.021,.144,s*.081),(-.024,.13,s*.080)],.0019,(.38,.21,.16),122,4)
        m.tube([(.080,.175,s*.023),(.074,.181,s*.037),(.061,.181,s*.050),(.047,.178,s*.062)],[.0021,.0038,.0027,.0006],nearblack,122,6)
        m.tube([(.077,.158,s*.023),(.073,.162,s*.034),(.062,.161,s*.046),(.050,.162,s*.057)],[.001,.002,.002,.0006],nearblack,122,5)
        m.tube([(.085,.161,s*.020),(.078,.163,s*.03),(.066,.162,s*.045),(.053,.162,s*.055)],[.0009,.0022,.0021,.0006],nearblack,122,5)
        m.tube([(.085,.176,s*.020),(.082,.178,s*.03),(.076,.181,s*.039),(.055,.183,s*.061)],[.002,.003,.003,.001],nearblack,122,6)
        m.tube([(.092,.1,s*.002),(.088,.099,s*.012),(.082,.10,s*.022)],[.0016,.0017,.0005],(.262,.094,.080),122,4)
        for i in range(15):
            h=random.uniform(.106,.114)
            m.tube([(.092,h,s*.003),(.090,h+.001,s*.012),(.083,h-.003,s*.021),(.076,h-.015,s*.030)],[.0008,.0013,.0011,.0002],nearblack,122,3)
    # Barely greying temples and swept hair, a cloth wrap fastened below the knot.
    if not guest:
        for i in range(67):
            v=random.uniform(-.03,.03)
            h=random.uniform(.071,.084)
            m.tube([(.081,h,v),(.085,h-.021,v*.9),(.082,h-.040,v*.7),(.068,h-.071*random.uniform(.65,1.),v*.6)],[.003,.003,.002,.0003],nearblack if i%7 else ash,122,4)
    a=np.linspace(-pi,pi,57)
    base=.141+.071*np.cos(a)+.008*np.cos(2*a)
    pts=[]
    for u in np.linspace(0,.999,19):
        w=np.sqrt(1.-u**3.0)
        pts.append([(-.023-.009*u+.109*w*cos(q),b+(.284-b)*u,.091*w*sin(q)) for q,b in zip(a,base)])
    m.grid(pts,nearblack,122)
    # Strands turn behind the ear and gather at the nape and knot.
    for s in (-1,1):
        for i in range(48):
            t=i/47.
            y=.115+.09*t
            x=-.031-.049*(1.-t)
            col=nearblack if i%8 else ash
            m.tube([(x,y,s*.068),(x-.028,y+.042,s*.075),(-.107,.227,s*.054),(-.099,.266,s*.027),(-.076,.284,s*.009)],[.003,.004,.003,.002,.0004],col,122,4)
        for i in range(11):
            x=.012-.0017*i
            m.tube([(x,.205,s*.083),(x-.009,.165,s*.080),(x-.011,.139,s*.072),(x-.028,.108+i*.002,s*.06)],[.003,.003,.0017,.0005],nearblack,122,4)
        for i in range(35):
            t=random.random()
            z=s*(.002+.039*t)
            m.tube([(.084-.017*t,.082+.005*t,z),(.086-.009*t,.066,z*.91),(.076-.006*t,.045+.012*t,z*.76),(.065,.021+.027*t,z*.63)],[.0033,.003,.002,.0004],nearblack if i%4 else ash,122,4)
    if guest:
        profile(m,[(.213,-.026,.098,.084),(.242,-.026,.107,.086),(.263,-.028,.099,.08),(.293,-.058,.069,.061),(.304,-.074,.024,.044)],(.095,.085,.094),122)
    else:
        m.ellipsoid((-.076,.281,.0),(.046,.057,.042),nearblack,122,13)
        m.tube([(-.12,.254,-.079),(-.062,.280,.091)],.0046,gold,122,6)
        for i in range(4):
            m.tube([(-.075+.045*cos(a),.258+i*.004,.042*sin(a)) for a in np.linspace(0,2*pi,16)],.003,boot,122,4)
    for j in range(2):
        m.grid([[(-.101-.109*t,.216-.138*t+s*.007+.008*sin(4*t+j),j*.054-.033) for s in [-1,1]] for t in np.linspace(0,1,25)],(.088,.070,.078),133)

def glove(m,s,tag):
    # Wrist to fingertips, slightly bent; hand points along the negative local Y.
    profile(m,[(-.087,.002,.023,.017),(-.052,.001,.036,.021),(-.023,0,.028,.018),(.02,0,.028,.024)],skin,tag,18)
    for j in range(4):
        x=.025-.014*j
        length=[.064,.071,.064,.050][j]
        m.tube([(x,-.067,0),(x+.003,-.088,-.003*s),(x+.007,-.071-length*.73,-.013*s),(x+.005,-.070-length,-.032*s)],[.008,.0076,.0063,.0035],skin,tag,7)
    m.tube([(.021,-.025,0),(.043,-.056,-.004*s),(.051,-.083,-.022*s)],[.013,.010,.006],skin,tag,8)

def person(guest=False):
    m=Mesh()
    silk=(.218,.334,.425) if not guest else (.50,.354,.244)
    edge=(.342,.485,.51) if not guest else (.646,.488,.31)
    face(m,guest)
    profile(m,[(-.069,-.018,.122,.154),(.038,-.012,.116,.144),(.092,-.016,.107,.147),
               (.176,-.017,.139,.167),(.326,-.01,.150,.191),(.428,-.012,.138,.216),(.471,-.015,.102,.155),(.541,-.006,.072,.070)],silk,121,54,.034)
    # Cross collar sewn with pale edging.
    for s in (-1,1):
        for delta,color in [(0,twill),(-.022,edge)]:
            a=np.array([[-.052,.525,s*.063],[.024,.492,s*.125],[.078,.438,s*.151],[.127,.359,s*.072],[.143,.304,0],[.117,.207,-s*.067]])
            if s==1:a=a[:5]
            m.grid([[p+[.001,delta+h,0] for h in [0,.014]] for p in a],np.array(color)*.89,121)
    profile(m,[(.046,-.009,.122,.156),(.096,-.009,.119,.150)],boot,121)
    for k in range(9):
        a=2*pi*k/9
        m.ellipsoid((-.009+.119*cos(a),.071,.154*sin(a)),(.007,.009,.006),gold,121,5)
    for i,s in enumerate([-1,1]):
        leg=123+i
        sleeve=127+i
        profile(m,[(-.77,0,.048,.045),(-.46,.004,.054,.050),(-.405,0,.069,.065),(-.16,0,.091,.086),(.006,0,.092,.092)],(.21,.172,.125),leg,28,.04)
        profile(m,[(-.827,0,.045,.043),(-.755,.002,.05,.046),(-.694,.003,.050,.046),(-.592,-.008,.059,.051),(-.545,0,.065,.054)],boot,leg,27,.036)
        profile(m,[(-.557,0,.066,.055),(-.547,0,.067,.056)],edge,leg)
        # A split travelling robe, with lined hems; the two skirt halves follow the thighs.
        hem=-.736 if guest else -.565
        profile(m,[(hem,-.023,.148,.117),(hem+.065,-.019,.149,.113),(-.253,-.016,.145,.116),(-.049,-.014,.127,.104),(.036,-.014,.112,.082)],silk,leg,44,.064)
        profile(m,[(hem+.009,-.023,.15,.12),(hem+.021,-.023,.15,.12)],edge,leg,44,.063)
        profile(m,[(-.062,-.03,.001,.002),(-.058,-.029,.023,.028),(-.043,-.018,.053,.042),(0,-.012,.060,.044),(.049,-.026,.043,.046),(.116,-.038,.030,.047),(.168,-.036,.023,.040),(.189,-.024,.011,.019),(.194,-.026,.001,.002)],boot,125+i,22,0,True)
        profile(m, [(-.522,0,.072,.063),(-.486,-.014,.078,.067),(-.352,-.01,.089,.073),(-.275,-.017,.082,.073),(-.10,0,.077,.074),(.004,0,.069,.071),(.041,0,.040,.034),(.058,0,.008,.008)],silk,sleeve,34,.052)
        profile(m,[(-.53,0,.075,.064),(-.511,0,.079,.067)],edge,sleeve,34,.04)
        profile(m,[(-.55,0,.048,.044),(-.512,0,.062,.052)],twill,sleeve)
        profile(m,[(-.521,0,.069,.058),(-.496,0,.046,.035),(-.434,0,.001,.002)],np.asarray(silk)*.47,sleeve,22)
        glove(m,s,129+i)
        # Back panels move with the departing leg, with extra lag at the free edge.
        m.grid([[(-.083-.054*u+.011*cos(w*13.+u*5.),.063-.627*u+.024*w,s*(.03+.086*w+.074*u*w)) for w in np.linspace(0,1,13)] for u in np.linspace(0,1,39)],np.array(silk)*.86,131+i)
    if guest:
        for a in m.chunks:a[:,9]+=20
    return m

def men():
    pair=person()
    pair.chunks.extend(person(True).chunks)
    return pair
