"""The knot, the empty cup, the wrist and the mutual gaze."""
import stage,story,direction,mooring,chambers
from recollection import *
from story import C,S,shots
stage.registry.update(mooring.registry)
stage.registry.update(chambers.registry)
for names,location,look,surround in [
    ('veil pair','wedding',23,'skiff'),
    ('knot interrupt unheard book gap','work',24,'homeBow'),
    ('setCup watch cold dozing wake held','alone',25,'skiff'),
    ('flower palm','garden',26,'bloomRoom'),
    ('talk listen alike','return',27,'skiff other')]:
    stage.add(names,look,surround)
    for n in names.split():direction.scene[n]=location
@lru_cache(maxsize=6)
def cast(n,place):
    team,props={'wedding':bridal,'work':trade,'alone':waiting,'garden':dream,'return':river}[place](n/60)
    return team,[],props
direction.company_frame=cast
shots.clear()
S(START,'veil',C(-.264,1.28,1.08,-13,1,z=.144),C(-.232,1.447,.87,4,1,z=.12),C(-.219,1.52,.76,15,4,z=.127))
S(195.915,'pair',C(-.222,1.506,.88,12,2,z=.135),C(.021,1.472,1.69,-8,1,z=.092),C(.084,1.22,1.427,-23,6,z=.16))
S(198.783,'knot',C(-.045,1.606,.643,72,18,-7,z=-1.532),C(.025,1.62,.54,60,14,3,z=-1.519),C(-.056,1.741,1.55,76,5,z=-1.407))
S(200.755,'interrupt',C(.11,1.804,2.327,24,4,z=-1.624),C(.293,1.816,1.782,11,2,z=-1.697),C(.42,1.78,1.702,6,4,z=-1.735))
S(202.79,'unheard',C(-.217,1.931,1.27,139,3,z=-1.053),C(-.185,1.921,1.14,105,1,z=-1.043))
S(204.178,'book',C(.308,1.612,.839,7,21,-5,z=-1.453),C(.532,1.699,1.813,18,7,z=-1.612),C(.63,1.526,3.62,32,4,z=-1.887))
S(206.874,'gap',C(.362,1.59,3.8,83,7,z=-1.41),C(.61,.909,7.70,64,25,z=-2.33),C(1.59,.922,12.41,29,15,z=-3.06))
S(210.573,'setCup',C(-.09,.995,.99,-12,16,z=.41),C(-.009,1.04,.734,13,9,z=.36),C(.129,1.017,.816,34,4,z=.348),C(.18,1.333,1.71,13,3,z=.22))
S(214.433,'watch',C(.134,1.42,2.1,-12,2,z=.081),C(.146,1.36,2.36,6,1,z=.062),C(.072,1.142,1.64,23,1,z=.218))
S(217.712,'cold',C(.292,.979,.491,25,16,-16,z=.34,f=.014),C(.287,.973,.258,19,34,-13,z=.34,f=.015),C(.290,.972,.254,-2,49,-5,z=.341,f=.014))
S(219.54,'dozing',C(-.057,1.366,1.147,-12,2,z=.113),C(-.061,1.494,.878,4,1,z=.114))
S(221.325,'flower',C(.047,1.101,.909,4,1,z=.115),C(-.133,1.221,1.66,11,4,z=.065),C(-.13,1.209,1.457,-12,4,z=.035))
S(224.148,'palm',C(-.091,1.089,.91,-31,4,z=.12),C(-.098,1.071,.737,-19,2,z=.134))
S(225.942,'wake',C(-.175,1.483,.766,11,2,z=.159),C(-.112,1.528,.901,-13,2,z=.101),C(-.04,1.524,.671,-21,2,z=.086),C(-.064,1.50,.742,-12,-1,z=.105))
S(230.279,'held',C(-.067,1.49,.882,-14,-1,z=.117),C(-.109,1.32,.562,13,3,z=.149))
S(232.014,'talk',C(.029,1.067,.612,26,4,z=.292),C(.109,1.323,1.266,10,2,z=.205),C(.117,1.37,1.032,-6,3,z=.17))
S(235.113,'listen',C(1.29,1.693,2.09,-88,1,z=2.29),C(1.19,1.429,1.513,-102,3,z=2.29),C(1.188,1.440,1.093,-116,3,z=2.28))
S(240.695,'alike',C(.11,1.344,1.14,4,2,z=.108),C(.379,1.349,2.91,-30,2,z=.71),C(.721,1.365,4.47,-34,2,z=1.22))
S(END,'end',C(0,1,1),C(0,1,1))
story.times=[s[0] for s in shots]
def camera(t,index):
    cam=direction.original(t,index)
    name=shots[index][1]
    if name=='cold':cam['eye'][1]+=bob(t)
    if name in ('veil','dozing','wake','flower','listen'):
        actors,_,_=cast(round(t*60),direction.scene[name])
        p=actors[1 if name=='listen' else 0]
        eye=(p.bones[1]@np.r_[.057,.139,.025,1.])[:3]
        cam['focus']=float(np.dot(eye-cam['eye'],cam['ahead']))
    return cam
story.camera=camera
def settings(t,name):
    scene=direction.scene.get(name)
    return dict(axisX=0.,capitalLight=1.,clockTime=t,near=.0075,veilUp=raiseVeil(t),
        shipAt=ship(t),torchAt=lightboat(t)+[.554,1.159,.343],visitorShift=(2.25,0.,2.41),
        warmth={'work':.72,'wedding':.29,'garden':.73}.get(scene,0.))
