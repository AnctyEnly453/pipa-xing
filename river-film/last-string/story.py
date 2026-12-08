"""Absolute record time. Camera keys: target, distance, azimuth, elevation, roll, focus falloff."""
from bisect import bisect_right
from math import sin,cos,pi
import numpy as np, json
from models import unit
from performance import step,bell
from blocking import curve
OPEN=23.45
VERSE=4072/60
REPRISE=VERSE+21.9
END=20109/60
hits=np.array(json.load(open('assets/attacks.json')))
def note(t):
    i=hits[:,0].searchsorted(t+.009)
    local=hits[max(0,i-7):i]
    if not len(local):return 0.,0.
    dt=np.maximum(0,t-local[:,0])
    p=np.max(local[:,1]*np.exp(-dt*8.6))
    return p,float(t*17.+p*1.64)
def C(x,y,d,a=0,e=0,r=0,z=0,f=.012):
    return [x,y,z,d,a,e,r,f]
def face(d,a=16,e=2,x=.05,y=1.39):
    return C(x,y,d,a,e,z=.09,f=.024)
def fingers(d,a=29,r=18,y=.959):
    return C(.118,y,d,a,13,r,z=.259,f=.038)
def river(x=0,y=1,d=12,a=0,e=1,z=0):
    return C(x,y,d,a,e,z=z,f=.002)
def allbody(d,a=4,e=2):
    return C(.078,1.08,d,a,e,z=.09,f=.012)
def cup(d,a,e):return C(.10,1.015,d,a,e,z=.018,f=.018)
def scroll(x,z,d,a,e,r=0):return C(x,.46,d,a,e,r,z,.014)
shots=[]
def S(t,scene,*keys):
    shots.append((t,scene,curve([[i/(len(keys)-1),*key] for i,key in enumerate(keys)])))

# The question crosses the water. The singer waits through the instrumental answer.
S(OPEN,'ask',river(5.11,1.52,7.69,25,2,4.22),river(5.58,1.55,4.87,6,0,4.74))
S(26.42,'screen',C(.04,1.42,6.69,-12,3),C(.03,1.43,4.78,4,1),face(2.98,8))
S(29.98,'joining',river(2.16,1.03,20.4,-14,28,2.2),river(1.47,1.20,16.9,6,19,1.42),river(.88,1.25,12.83,21,5,1.18))
S(35.52,'joining',river(2.92,1.21,8.21,-18,3,1.47),river(1.75,1.32,7.72,-6,2,1.))
S(37.86,'pour',cup(.78,-21,7),cup(.48,6,20),cup(.40,32,38))
S(40.62,'arrival',C(-.29,1.56,4.45,-5,0),C(-.18,1.61,3.21,12,1),C(.13,1.63,2.30,10,3))
S(43.27,'arrival',face(1.65,16,1,.126,1.75),face(.96,4,-1,.058,1.78),face(.72,0,1,.025,1.792),face(.66,2,1,.059,1.78))
S(46.48,'adjust',C(.21,1.505,.49,-32,3,-6,.204,.018),C(.235,1.49,.46,-17,5,4,.208,.018))
S(47.21,'testNotes',fingers(.72,-9,10,.898),fingers(.52,18,2,.918))
S(48.59,'heldBreath',face(.95,3,0,.055,1.30),face(.72,-4,-1,.061,1.354),face(.65,-9,1,.087,1.365),face(.69,-12,1,.094,1.339))
S(52.66,'pressure',C(.195,1.177,.66,42,7,17,.238,.020),C(.177,1.11,.49,9,5,6,.230,.019))
S(54.11,'shutOut',C(-.03,1.67,1.53,64,4,z=-.18),C(-.05,1.72,2.20,35,1),C(-.05,1.64,3.19,7,-2))
S(57.38,'bowHead',face(.72,-11,3,.084,1.35),face(.78,-14,1,.090,1.33),C(.102,1.238,1.13,-17,1))
S(59.68,'leftBehind',C(3.62,1.82,1.45,59,-2,z=-.42),C(3.81,1.92,2.80,2,1,z=-.44),C(4.49,1.75,5.69,-9,4,z=-.42))
S(62.83,'flourish',C(.214,1.249,.62,29,11,24,.237,.017),C(.217,1.187,.42,5,7,5,.23,.014))
S(64.14,'flourish',fingers(.57,-16,10,.937),fingers(.52,14,4,.936))
S(65.18,'silkDance',C(-.24,1.59,2.48,27,-3,-7),C(.13,1.51,4.45,6,-3),C(-.06,1.47,3.76,-18,5,6))
S(VERSE,'master',allbody(4.),allbody(4.))
# The physical score opens into images of birds, ice, silver and silk.
S(REPRISE,'bird',C(-.91,1.26,2.91,-18),C(.12,1.59,1.57,11,z=.24),C(1.16,1.62,2.72,32))
S(92.49,'stream',C(-1.61,0,2.24,51,23,-12),C(-.72,0,1.79,3,52,-17),C(.12,0,.87,-27,66,-31))
S(95.60,'frost',C(.084,1.036,.43,-24,25,51,.235,.018),C(.050,.969,.26,22,9,27,.233,.012))
S(98.38,'release',fingers(.63,-4,10,.968),C(.047,1.019,.53,44,17,6,.277,.014))
S(101.34,'silence',face(1.18,-11,5,.103,1.33),face(.68,-4,1,.076,1.351),face(.72,9,1,.082,1.35))
S(105.69,'hover',C(.031,1.028,.42,61,5,-6,.260,.015),C(.075,1.011,.64,39,7,9,.253,.017),C(.148,.997,.78,-4,10,9,.241,.016))
S(110.48,'silver',C(.0,.74,3.07,-24,10),C(.04,.66,1.20,28,8))
S(113.18,'silver',C(.04,.71,1.18,28,8),C(0.,.80,2.23,8,9),C(-.12,1.12,3.42,-24,6))
S(116.81,'charge',river(-.41,1.19,10.68,-6,3),river(.64,1.18,6.83,21,0))
S(119.50,'charge',river(.2,.47,3.45,-12,2),river(-.86,1.31,8.06,-31,8))
S(122.69,'gather',allbody(2.09,26),C(.12,1.251,1.43,6,4,z=.11),fingers(.77,-13,17,1.03))
S(125.72,'stroke',C(.089,1.036,.58,-21,8,31,.235,.022),fingers(.56,17,6,.952))
S(127.548,'pluck',C(.035,.94,.37,-11,33,51,.245,.021),C(.02,.87,.28,29,21,75,.24,.027))
S(128.82,'rend',C(.1,1.,1.12,27,6,21),C(0,1.,3.62,-8,4,4),river(0,1.24,6.7,8,2))
S(133.82,'fleet',river(.66,1.12,14.21,13,6),river(1.85,.91,22.24,3,10))
S(139.02,'moon',river(-4.8,.13,11.62,18,14),river(-5.13,2.88,15.,17,-3),river(-6.37,5.18,18.,17,-9))
# A speaking voice leads into the warm, crowded city of her youth.
S(144.62,'sheathe',C(.105,.978,.53,-24,13,28,.236,.017),C(.114,.937,.52,8,22,13,.245,.016),C(.167,1.03,.73,18,7,3,.222,.014))
S(147.44,'smooth',C(.055,1.19,1.32,-8,0),C(.05,1.37,1.93,-4,3),C(.087,1.59,2.02,14,1))
S(149.85,'speak',face(1.24,-15,1,.063,1.78),face(.81,10,2,.083,1.79))
S(151.76,'capital',river(-3,3.23,17.,-23,7,-9.),river(.08,4.83,13.1,11,1,-11.5))
S(155.54,'salon',C(.0,1.2,6.55,15),allbody(2.38,-12,3))
S(158.56,'salon',fingers(.62,-28,37),allbody(2.03,22))
S(161.30,'theatre',C(0,1.32,6.56,18,7),C(.025,1.46,5.17,-9,1))
S(163.76,'glass',C(-.15,.86,2.30,-22),C(.0,1.06,1.59,9))
S(166.62,'festival',river(-2.,2.18,7.52,-21,3,-1.),river(.43,3.47,11.78,16,5,-2.4))
S(169.01,'danceCourt',allbody(3.56,27,-3),face(1.32,-18))
S(171.79,'pin',C(.03,1.045,1.42,36,2,-18),C(0,1.06,1.14,-14,4,22))
S(174.08,'stain',C(-.38,.925,2.,12,1,32),C(.14,.99,1.29,-26,3,53))
S(177.49,'spring',C(-.51,1.43,3.75,-16),C(.47,1.72,7.69,12))
S(180.43,'gate',C(-.71,1.35,8.76,-15),C(.19,1.48,5.70,6))
S(183.79,'leaving',river(-.59,1.22,7.39,16,4),river(-1.78,1.12,12.75,-9,8))
S(185.09,'oldGlass',C(-.02,1.05,1.49,-15),C(.084,.99,1.94,17))
S(188.49,'threshold',C(.071,1.74,1.63,54,3),C(-.013,1.54,2.87,18,3),C(.01,1.53,4.96,4,1))
S(193.23,'bride',face(1.32,21),face(.92,-6,1,.056,1.356),allbody(2.65,-23))
S(198.92,'cargo',C(.71,.861,1.212,23,4,0,.355),C(.91,1.06,2.78,-19,13),C(.03,1.46,6.87,-28,11))
S(203.44,'sail',river(2.43,2.47,12.07,-9,3,-3.22),river(2.02,1.23,17.74,16,5,-1.88))
S(209.86,'waiting',river(-.036,1.22,7.82,21,3),river(-1.34,1.11,20.3,-12,22))
S(214.68,'winterBoat',river(-1.1,1.12,16.79,-21,11),river(-.01,1.36,5.65,9,1))
S(218.26,'waiting',face(1.19,-14,1),face(.71,11,2,.091,1.348))
S(221.36,'dream',C(.04,1.09,1.55,27),C(-.045,1.05,.82,-8))
S(224.08,'danceCourt',allbody(2.71,-26),face(1.20,14,2))
S(226.26,'awaken',face(.82,2,1,.074,1.37),face(.62,-9,2,.087,1.353),face(.78,-17,1,.089,1.346),face(1.08,3,2,.097,1.308))
S(231.60,'ash',C(.0,1.045,1.25,9),C(.14,.66,2.75,-24,16))
# The poet answers. The shot of two faces is given the couplet entire.
S(235.62,'witness',C(-.055,1.842,1.46,-29,3),C(-.068,1.932,1.05,-44,3),C(-.109,1.915,.79,-33,2))
S(240.41,'exchange',C(1.29,1.47,6.37,-18,2,0,.82),C(1.40,1.52,5.90,-9,1,0,1.13))
S(243.68,'capitalDusk',river(0,3.75,11.,20,1,-9),river(-2.7,2.60,19.,-9,6,-5))
S(247.32,'residence',river(.04,1.18,9.41,-16),river(-.16,1.51,5.85,19))
S(252.07,'canes',river(-2.2,1.64,4.78,23),river(-.36,1.64,7.48,-12))
S(255.59,'wild',river(-.317,1.33,3.62,-5),river(1.02,1.7,6.68,26))
S(259.49,'singleCup',cup(.54,26,12),cup(.34,-19,37))
S(263.35,'residence',C(.04,1.42,3.62,25),C(.01,1.85,1.81,-19))
S(266.77,'attend',fingers(.67,-13,21),face(1.45,18,0))
S(270.27,'exchange',river(1.39,1.31,7.62,5,2,.99),river(2.45,1.62,3.71,-17,2,2.17))
S(274.91,'write',scroll(.624,.02,1.41,-36,51,-23),scroll(.40,.018,.98,12,64,11),scroll(-.05,.0,2.15,22,56))
S(281.73,'reply',C(.04,1.39,2.98,-24,4),face(1.02,5,1,.068,1.769),face(.71,-9,1,.079,1.775))
S(286.16,'encore',C(.07,1.42,2.38,-19,0),C(.127,1.17,1.69,10,3))
S(287.76,'quick',fingers(.59,29,26),fingers(.43,-27,5))
S(290.37,'quick',C(.279,1.25,.57,15,2,17,.22,.022),C(.145,1.055,.81,-26,2,-16,.218,.024))
S(294.07,'lament',face(.78,-7,2,.072,1.347),allbody(2.16,17,0))
S(297.60,'exchange',C(2.43,1.72,3.37,-46,3,0,2.16),C(2.48,1.926,1.64,-22,1,0,2.23))
S(301.46,'compassion',face(.73,-4,1,.065,1.361),face(.94,3,2,.08,1.329))
S(304.63,'witness',C(-.088,1.82,1.98,-31),C(-.074,1.926,.92,-44,3),C(-.116,1.901,.66,-20,2))
S(309.73,'raiment',C(-.151,1.755,.54,-39,4,z=.091),C(-.156,1.646,.40,-30,10,z=.099),C(-.154,1.643,.59,-53,3,z=.097))
S(313.45,'witness',C(-.10,1.70,1.08,-39,9),C(-.082,1.91,1.06,-25,1))
S(315.61,'exchange',C(1.30,1.47,5.84,-19,3,0,.96),river(.71,1.28,12.7,6,5))
S(320.78,'written',scroll(-.61,.0,1.22,-12,57,-9),scroll(.01,.0,2.69,9,69))
S(325.54,'farewell',river(.04,1.21,12.68,14,4),river(-1.78,1.28,18.97,6,3),river(-2.04,2.22,27.64,12,5))
S(END,'end',river(),river())
times=[a for a,_,_ in shots]
def index(t):return min(len(shots)-2,max(0,bisect_right(times,t)-1))
def camera(t,n,reflection=False):
    start,name,keys=shots[n]
    u=(t-start)/(shots[n+1][0]-start)
    u=max(0.,min(1.,u))
    travel=.73*u+.27*u*u*(3.-2.*u)
    x,y,z,d,angle,elevation,roll,f=keys(travel)
    if reflection:
        x,y,z,d,angle,elevation,roll,f=face(1.35,-9+16*sin(t*.63),3)
    az,el,roll=np.radians([angle,elevation,roll])
    target=np.array([x,y,z])
    dir=np.array([sin(az)*cos(el),sin(el),cos(az)*cos(el)])
    eye=target+d*dir
    right=unit(np.cross(-dir,[0,1,0]))
    up=np.cross(right,-dir)
    return dict(eye=eye,ahead=-dir,rightward=right*cos(roll)+up*sin(roll),upward=up*cos(roll)-right*sin(roll),
                focal=.246,aperture=f,focus=d)
