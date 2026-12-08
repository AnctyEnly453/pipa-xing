from functools import lru_cache
from story import C,S,shots
import stage,story,direction,chambers,salon_set,table_scene as acting,after_party
from table_scene import START,END
stage.registry.update(salon_set.registry)
stage.registry.update(chambers.registry)
for names,place,look in [('glimpse answer held whisper','party',18),('blossom','bloomRoom',19),('leave','departure',20),('bare','bareRoom',21),('doorway','door',22)]:
    stage.add(names,look,'bloomRoom' if place=='departure' else place)
    for name in names.split():direction.scene[name]=place
@lru_cache(maxsize=8)
def company(n,setName):
    t=n/60
    if setName=='party':figures,guests,props=acting.banquet(t)
    elif setName=='departure':figures,guests,props=after_party.leaving(t)
    elif setName=='door':figures,guests,props=after_party.threshold(t)
    else:figures,guests,props=after_party.dressing(t,setName=='bareRoom')
    for p in figures:p.pack()
    return figures,guests,props
direction.company_frame=company
shots.clear()
# The interruption takes place within a single camera move. First he has a clear
# sight line. The sleeve, then the newcomer's body enter without a cut.
S(START,'glimpse',C(-.14,1.109,3.99,-21,9,z=-.35,f=.014),
  C(-.242,1.302,2.61,-32,3,z=-.174,f=.012),C(-.19,1.409,1.461,-39,1,z=-.058,f=.012),
  C(-.236,1.394,1.87,-35,0,z=.067,f=.012))
S(168.865,'answer',C(-.682,1.424,1.38,41,1,z=.145,f=.027),C(-.819,1.466,1.03,31,1,z=.36,f=.022),
  C(-.95,1.443,1.21,16,1,z=.68,f=.025),C(-.926,1.392,1.51,-9,2,z=.89,f=.017))
S(170.836,'held',C(.064,1.37,1.67,-59,1,z=-.011,f=.019),C(.06,1.417,1.12,-55,2,z=-.02,f=.023),
  C(.133,1.247,1.84,-56,5,z=.002,f=.02))
S(173.397,'whisper',C(-2.78,1.23,3.32,25,8,z=1.39,f=.013),C(-3.21,1.246,2.659,18,4,z=1.38,f=.014),
  C(-3.398,1.091,1.767,7,3,z=1.453,f=.020),C(-3.383,1.111,1.294,-12,1,z=1.485,f=.023),
  C(-3.23,1.137,1.31,-18,1,z=1.479,f=.022))
S(179.317,'blossom',C(-.061,1.116,1.31,-18,1,z=.11,f=.022),
  C(-.219,1.216,1.894,2,2,z=.072,f=.015),C(-.249,1.193,2.47,11,5,z=.0,f=.016))
S(182.729,'leave',C(-.544,1.237,2.298,20,2,z=-.73,f=.012),C(-.989,1.27,2.51,9,3,z=-1.72,f=.017),
  C(-1.25,1.246,4.31,-3,7,z=-3.7,f=.015))
S(184.548,'bare',C(-.526,.53,1.174,-39,13,z=-.211,f=.019),C(-.313,.927,2.174,-10,2,z=-.074,f=.015),
  C(-.052,1.107,1.17,0,0,z=.084,f=.02),C(.037,1.102,1.03,-17,2,z=.106,f=.024))
S(188.59,'doorway',C(-.263,1.278,2.453,-37,3,z=-.249,f=.013),C(-.274,1.192,1.51,-31,5,z=-.272,f=.013),
  C(-.334,1.338,2.87,-15,1,z=-.285,f=.011),C(-.234,1.319,2.98,3,2,z=-.311,f=.014),
  C(.102,1.398,1.47,-62,2,z=-.082,f=.017))
S(END,'end',C(0,1,1),C(0,1,1))
story.times=[s[0] for s in shots]
def camera(t,index):
    cam=direction.original(t,index)
    name=shots[index][1]
    if name in ('glimpse','held','leave','whisper','answer'):
        import numpy as np
        actors,_,_=company(round(t*60),direction.scene[name])
        i=1 if name in ('glimpse','held','leave') else 0
        if name=='glimpse':cam['aperture']=.007
        aim=(actors[i].bones[1]@np.array([.061,.139,0.,1.]))[:3]
        cam['focus']=float(np.dot(aim-cam['eye'],cam['ahead']))
    if name=='doorway':cam['aperture']=.017
    return cam
story.camera=camera
def place(t):
    if t>179.316:return 0.
    if t>173.397:return -3.37
    return -.4
