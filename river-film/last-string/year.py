"""From the guest's history to the two boats at rest."""
import stage,story,direction,mooring,chambers
from ending_cast import *
from story import C,S,shots
START=14626/60
END=20109/60
stage.registry.update(mooring.registry)
stage.registry.update(chambers.registry)
def scenes(names,place,look,objects):
    stage.add(names,look,objects)
    for n in names.split():direction.scene[n]=place
scenes('confide notice clearer depart call halt vow cross still settle picking run voice returned audience nearer tear collar realise dab see rest thanks water','encounter',27,'skiff other')
for shot in ('audience','water'):direction.scene[shot]='guests'
@lru_cache(maxsize=6)
def cast(n,place):
    if place in ('encounter','guests'):
        team,props=encounter(n/60,place=='guests')
    else:
        team,props=history.cast(n/60,place)
    return team,[],props
direction.company_frame=cast
def H(d,a=-105,y=1.44,e=2):
    return C(1.18,y,d,a,e,z=2.28,f=.021)
def W(d,a=7,y=1.353,x=.064,z=.158):
    return C(x,y,d,a,3,z=z,f=.019)
def F(d,a=21,y=1.0,x=.09):
    return C(x,y,d,a,7,-6,z=.289,f=.014)
def B(d,a=19,y=1.917):
    return W(d,a,y,-.223,.294)
shots.clear()
S(START,'confide',H(1.82,-109,1.38),H(1.13,-117))
try:
    import history
except ModuleNotFoundError as ex:
    if ex.name!='history':raise
else:history.plan(scenes)
S(262.74,'notice',W(1.02,-15),W(.782,-9),W(.93,4))
S(266.785,'clearer',H(1.34,-104),H(1.15,-118))
S(269.16,'depart',W(2.19,-14,1.23),W(2.54,-28,1.5),B(3.15,-23,1.61))
S(272.095,'call',H(2.08,-125,1.267),H(1.68,-112,1.41))
S(273.47,'halt',B(1.766,-32,1.75),B(1.23,-12,1.9))
S(276.895,'vow',H(1.65,-94,1.317),H(1.024,-112,1.43))
S(279.53,'cross',C(.548,1.648,5.1,-39,2,z=1.11),C(.47,1.68,4.34,-43,2,z=1.02))
S(282.78,'still',B(1.48,-11,1.89),B(.985,-6),B(.996,-3))
S(287.02,'settle',B(2.42,-19,1.66),W(2.47,-14,1.51),W(1.69,-9,1.18))
S(289.18,'picking',F(.68,11),F(.478,-13))
S(291.18,'run',F(.68,21,1.207,.223),F(.614,38,1.214,.235),W(1.91,9,1.21))
S(294.205,'voice',W(1.186,5),W(.787,-13),W(1.01,-18))
S(298.705,'audience',C(2.52,1.369,1.51,-153,2,z=2.46),C(2.34,1.379,1.29,-149,2,z=2.51),C(3.12,1.371,1.264,-138,2,z=2.14))
S(304.745,'nearer',H(2.40,-91,1.28),H(1.1,-103),H(.831,-111))
S(309.61,'tear',H(.651,-106,1.423),H(.59,-104,1.395),H(.678,-100,1.32))
S(312.19,'collar',C(1.099,1.196,.411,-98,9,z=2.263),C(1.094,1.188,.35,-117,6,z=2.253),H(.94,-105,1.35))
S(315.865,'realise',W(1.70,1,1.22),W(.98,11))
S(318.72,'dab',H(1.192,-101,1.413),H(.925,-108,1.413))
S(321.75,'see',W(.834,10),W(1.27,18,1.287))
S(323.38,'rest',F(.731,-12),F(.503,12),F(.588,22))
S(326.63,'thanks',W(1.358,1,1.31),W(1.59,7,1.34))
S(328.05,'water',C(1.59,1.26,7.51,-42,7,z=1.14),C(4.64,1.23,23.64,-41,12,z=1.42,f=.003),C(6.29,1.68,28.5,-36,10,z=1.88,f=.001))
S(END,'end',H(1),H(1))
story.times=[s[0] for s in shots]
def camera(t,index):
    cam=direction.original(t,index)
    name=shots[index][1]
    if name in ('notice','still','voice','realise','see','thanks','tear','dab','nearer','vow','clearer','confide','collar'):
        team,_,_=cast(round(t*60),'encounter')
        p=team[0 if name in ('notice','still','voice','realise','see','thanks') else 1]
        eye=(p.bones[1]@np.r_[.065,.141,-.033,1.])[:3]
        if name=='collar':
            target=(p.bones[0]@np.r_[.104,.316,-.047,1.])[:3]
            a=step(314.15,315.9,t)
            eye=mix(target,eye,a)
        if name in ('tear','still','collar'):
            off=eye-cam['eye']
            cam['eye']+=off-np.dot(off,cam['ahead'])*cam['ahead']
            if name=='tear':cam['eye'][1]-=.028+.031*step(310.75,312.42,t)
        cam['focus']=float(np.dot(eye-cam['eye'],cam['ahead']))
    return cam
story.camera=camera
def settings(t,name):
    return dict(axisX=0.,capitalLight=1.,clockTime=t,near=.006,veilUp=0.,shipAt=(0.,0.,0.),torchAt=(0.,0.,0.),visitorShift=(2.25,0.,2.41),warmth=0.)




