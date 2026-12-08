import numpy as np
from story import C,S,shots
import stage,story,direction,salon_set,annual_actors as acting
from annual_actors import START,END,CUT,place
stage.registry.update(salon_set.registry)
for label,setName in [('enter favors smile passing friends','gallery'),('spring','courtyard')]:
    stage.add(label,18 if setName=='gallery' else 19,setName)
    for name in label.split():direction.scene[name]=setName
direction.company_frame=acting.group
shots.clear()
# Camera coordinates travel with the woman. Her admirers enter and exit the frame.
S(START,'enter',C(.56,1.334,2.41,-73,-2,z=-.11,f=.017),
  C(.83,1.246,2.67,-78,7,z=-.087,f=.008),C(.83,1.194,3.90,-86,11,z=-.04,f=.005))
S(168.271,'favors',C(.022,1.288,2.91,93,2,z=.016,f=.008),
  C(.036,1.343,2.38,90,4,z=-.046,f=.015),C(.081,1.414,1.61,81,2,z=.02,f=.026),
  C(.068,1.462,1.16,73,1,z=.025,f=.024))
S(172.021,'smile',C(.362,1.306,1.86,53,3,z=-.118,f=.021),
  C(.212,1.355,1.51,33,3,z=-.074,f=.027),C(.077,1.39,1.76,19,1,z=0,f=.027))
S(174.42,'passing',C(.077,1.39,1.76,19,1,z=0,f=.027),C(.0,1.104,1.381,11,2,z=.11,f=.027),C(-.147,.893,1.32,4,2,z=.099,f=.037),C(-.084,.923,1.41,12,1,z=.085,f=.032))
S(176.43,'friends',C(.244,1.40,1.91,80,2,z=-.137,f=.018),C(.046,1.463,1.45,85,1,z=-.225,f=.018),
  C(.109,1.449,1.31,67,1,z=-.154,f=.019),C(.109,1.401,1.79,38,2,z=-.098,f=.015))
S(CUT,'spring',C(.109,1.401,1.79,38,2,z=-.098,f=.015),C(.102,1.372,2.16,24,1,z=-.096,f=.013),
  C(.296,1.211,3.42,3,3,z=-.10,f=.008),C(.099,1.323,2.67,-17,3,z=-.09,f=.013))
S(END,'end',C(0,1,1),C(0,1,1))
story.times=[i[0] for i in shots]
def camera(t,index):
    cam=direction.original(t,index+1 if shots[index][1]=='friends' and t>=CUT else index)
    cam['eye'][0]+=place(t)
    if shots[index][1]=='enter':cam['focus']+=.23
    if shots[index][1]=='passing':cam['focal']+=.107*acting.step(174.42,175.13,t)
    return cam
story.camera=camera

def flakes(t):
    seeds=stage.seeds[:267]
    age=t-CUT
    pts=np.column_stack((5.32+seeds[:,0]*6.24+age*.479,
       (seeds[:,1]*4.16-.35*age+.193*np.cos(age*2.65+seeds[:,4]*21.))%4.16,
       seeds[:,2]*6.-4.32))
    return stage.stream(pts,.014+.016*seeds[:,5],8,seeds[:,4]*19+age*2.83)
