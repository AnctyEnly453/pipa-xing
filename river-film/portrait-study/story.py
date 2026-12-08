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
S(43.27,'arrival',face(1.65,16,1,.126,1.75),face(.96,4,-1,.058,1.78),face(.68,0,2,.019,1.807),face(.81,0,3,.036,1.798))
S(46.48,'adjust',C(.21,1.505,.49,-32,3,-6,.204,.018),C(.235,1.49,.46,-17,5,4,.208,.018))
S(47.21,'testNotes',fingers(.72,-9,10,.898),fingers(.52,18,2,.918))
S(48.85,'heldBreath',C(.033,1.061,1.22,21,7,z=.204),face(1.01,11,4,.073,1.372),face(.64,2,2,.115,1.374),face(.72,1,1,.142,1.369))
S(51.93,'pressure',C(.195,1.177,.66,42,7,17,.238,.020),C(.177,1.11,.49,9,5,6,.230,.019))
S(54.11,'shutOut',C(-.03,1.67,1.53,64,4,z=-.18),C(-.05,1.72,2.20,35,1),C(-.05,1.64,3.19,7,-2))
S(57.38,'bowHead',face(.76,24,4,.066,1.38),face(.78,5,-3,.143,1.30),C(.125,1.25,1.58,-16,2))
S(59.68,'leftBehind',C(3.62,1.82,1.45,59,-2,z=-.42),C(3.81,1.92,2.80,2,1,z=-.44),C(4.49,1.75,5.69,-9,4,z=-.42))
S(62.83,'flourish',C(.129,1.088,.78,37,12,15,.235,.02),fingers(.62,14,13,.975),fingers(.52,-11,16,.905))
S(65.18,'silkDance',C(-.24,1.59,2.48,27,-3,-7),C(.13,1.51,4.45,6,-3),C(-.06,1.47,3.76,-18,5,6))
S(VERSE,'master',allbody(4.),allbody(4.))
# The physical score opens into images of birds, ice, silver and silk.
S(REPRISE,'bird',C(-.91,1.26,2.91,-18),C(.12,1.59,1.57,11,z=.24),C(1.16,1.62,2.72,32))
S(93.68,'frost',fingers(.64,-24,31),fingers(.37,31,66),C(.105,.968,.21,54,2,80,.241,.031))
S(98.32,'frost',C(.055,1.03,.24,19,58,28,.253,.021),C(.068,1.03,.29,-22,47,8,.24,.024))
S(101.03,'hush',face(.98,8,4),face(.72,-25,-3))
S(105.63,'hush',fingers(.55,48,32),fingers(.38,20,61))
S(108.52,'silver',C(.0,.79,4.13,-32,18),C(.0,.82,2.60,8,4),C(.04,.66,1.20,28,8))
S(113.18,'silver',C(.04,.71,1.18,28,8),C(0.,.80,2.23,8,9),C(-.12,1.12,3.42,-24,6))
S(116.81,'charge',river(-.41,1.19,10.68,-6,3),river(.64,1.18,6.83,21,0))
S(119.50,'charge',river(.2,.47,3.45,-12,2),river(-.86,1.31,8.06,-31,8))
S(122.69,'perform',allbody(2.56,32),fingers(.61,-11,30))
S(125.90,'pluck',fingers(.47,-12,50),fingers(.34,27,78))
S(128.82,'rend',C(.1,1.,1.12,27,6,21),C(0,1.,3.62,-8,4,4),river(0,1.24,6.7,8,2))
S(133.82,'fleet',river(.66,1.12,14.21,13,6),river(1.85,.91,22.24,3,10))
S(139.02,'moon',river(-4.8,.13,11.62,18,14),river(-5.13,2.88,15.,17,-3),river(-6.37,5.18,18.,17,-9))
# A speaking voice leads into the warm, crowded city of her youth.
S(144.62,'perform',fingers(.75,31,7),allbody(2.09,-14,7))
S(147.38,'perform',C(.0,1.17,3.15,23),C(.04,1.85,2.29,4),face(1.14,-16,3,.036,1.89))
S(151.15,'capital',river(-3,3.23,17.,-23,7,-9.),river(.08,4.83,13.1,11,1,-11.5))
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
S(186.52,'gate',C(.29,1.43,4.16,27),C(-.11,1.36,2.74,-23))
S(190.61,'oldGlass',C(.11,1.,1.45,-20),C(-.139,1.04,2.27,19))
S(194.08,'marriage',face(1.07,14),allbody(3.65,-28))
S(198.92,'cargo',C(.71,.861,1.212,23,4,0,.355),C(.91,1.06,2.78,-19,13),C(.03,1.46,6.87,-28,11))
S(203.44,'sail',river(2.43,2.47,12.07,-9,3,-3.22),river(2.02,1.23,17.74,16,5,-1.88))
S(209.86,'alone',river(-.036,1.22,7.82,21,3),river(-1.34,1.11,20.3,-12,22))
S(214.68,'cold',river(-1.1,1.12,16.79,-21,11),river(-.01,1.36,5.65,9,1))
S(218.26,'alone',face(1.17,-20,1),face(.96,24,4))
S(221.36,'dream',C(.04,1.09,1.55,27),C(-.045,1.05,.82,-8))
S(224.08,'danceCourt',allbody(2.71,-26),face(1.20,14,2))
S(226.64,'tears',face(.91,17,0),face(.69,-6,2),face(1.31,-29))
S(231.60,'ash',C(.0,1.045,1.25,9),C(.14,.66,2.75,-24,16))
# The poet answers. The shot of two faces is given the couplet entire.
S(235.62,'listener',C(0,1.74,2.54,21),C(.05,1.92,1.46,-19))
S(240.41,'listeners',C(1.29,1.47,7.35,-18,2,0,.82),C(1.40,1.52,5.90,-9,1,0,1.13))
S(243.68,'capitalDusk',river(0,3.75,11.,20,1,-9),river(-2.7,2.60,19.,-9,6,-5))
S(247.32,'hut',river(.04,1.18,9.41,-16),river(-.16,1.51,5.85,19))
S(252.07,'canes',river(-2.2,1.64,4.78,23),river(-.36,1.64,7.48,-12))
S(255.59,'wild',river(-.317,1.33,3.62,-5),river(1.02,1.7,6.68,26))
S(259.49,'singleCup',cup(.54,26,12),cup(.34,-19,37))
S(263.35,'hut',C(.04,1.42,3.62,25),C(.01,1.85,1.81,-19))
S(266.77,'perform',fingers(.67,-13,21),face(1.45,18,0))
S(270.27,'listeners',river(1.39,1.31,7.62,5,2,.99),river(2.45,1.62,3.71,-17,2,2.17))
S(274.91,'write',scroll(.624,.02,1.41,-36,51,-23),scroll(.40,.018,.98,12,64,11),scroll(-.05,.0,2.15,22,56))
S(281.73,'perform',C(.04,1.37,3.56,-24,4),face(1.30,6,1,.04,1.82),C(.029,1.46,2.37,25,6))
S(287.46,'tune',fingers(.59,29,48),fingers(.38,-37,4))
S(290.37,'pluck',fingers(.31,-39,19),C(.175,1.14,.66,39,34,57,.247,.028))
S(294.07,'perform',face(.87,-11,2),allbody(2.45,28,0))
S(297.60,'listeners',C(2.39,1.68,3.71,-16,0,0,2.21),C(2.43,1.96,1.52,20,1,0,2.25))
S(301.46,'tears',face(.84,6,1),face(1.35,-26,-1))
S(304.63,'listener',C(.03,1.72,2.41,-29),C(.004,1.997,1.12,16,3))
S(309.41,'wet',C(.03,1.38,1.46,-11,2,-17),C(.0,1.08,1.06,24,-2,5),C(.027,1.,1.87,-11,6))
S(313.0,'listener',C(.057,1.53,.98,28,4),C(.02,1.89,1.37,4,1))
S(315.61,'listeners',C(1.31,1.52,6.25,-14,4,0,1.1),river(.71,1.28,12.7,6,5))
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
