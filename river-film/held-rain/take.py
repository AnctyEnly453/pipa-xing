"""Shots on the barge and at the maple tip, on one absolute audio clock."""
import numpy as np
from story import S,C,face,river,shots,camera as original
import story,stage,maple,embrace
from performance import step
from math import sin,cos
from models import unit
from embrace import BASE
def shot(t,tag,*keys):S(BASE+t,tag,*keys)
stage.registry.update(tip=maple.leaf,drop=maple.hanging,crown=maple.crowns)
stage.add('opening flying touching turn portrait chase player bridge pearl final',0,stage.singer)
stage.add('dew follow',0,stage.singer+' tip drop crown')
stage.add('pool',0,stage.singer+' crown')
shots.clear()
shot(0.,'opening',C(.101,1.155,2.49,-20,2,z=.11),C(.129,1.164,2.00,-3,3,z=.128),C(.097,1.094,1.27,16,5,z=.12))
# Position close-up shots relative to the instrument frame, following the strings.
shot(1.866,'flying',C(-.023,-.093,.54,19,16,6),C(-.011,-.108,.38,51,6,19),C(-.022,-.121,.43,35,-3,31))
shot(4.594,'touching',C(.0,.212,.61,34,6,7),C(.0,.226,.48,11,4,13),C(.0,.237,.38,-25,4,25))
def macro(rx,ry,d,az,el,f=.022):
    return C(rx,ry,d,az,el,0,f=f)
shot(6.640,'dew',macro(-.024,.024,.238,-1,-7),macro(-.006,.006,.122,-14,-6),
     macro(0,.0007,.044,-18,-4),macro(0.,0.,.0070,-18,-4))
barge=river(.018,1.357,9.74,-10,-1.8)
shot(8.682,'portrait',barge,C(.049,1.416,3.88,-9,0),face(1.39,-4,1,.09,1.29),C(.159,1.146,1.14,9,5,z=.106))
shot(11.413,'chase',C(.006,.221,.45,19,6,21),C(.012,.139,.46,12,2,28),C(.003,-.112,.63,-13,8,13))
shot(13.455,'player',C(.074,1.106,1.49,-17,-3,z=.10),C(.079,1.192,1.35,4,2,z=.127),C(.080,1.041,.83,19,6,z=.123))
shot(15.503,'follow',macro(-.007,.004,.092,-12,-4),macro(-.002,.001,.073,-17,-4),macro(.0,-.002,.065,-23,-1),macro(.0,-.001,.095,-23,11),macro(.0,.004,.124,-21,12))
# The camera is slightly below the leaf and above the water at impact.
shot(17.56,'pool',macro(0.,.006,.125,-21,12),macro(.0,.009,.149,-23,9),macro(.024,.002,.192,-20,10),macro(.056,.004,.219,-16,7),macro(.046,.009,.283,-11,5))
shot(19.594,'final',river(-.27,.483,6.92,-12,-2),C(.05,1.098,4.44,-12,1),C(.046,1.305,2.32,-8,1),C(.081,1.241,1.80,0,1))
shot(21.90,'end',face(1.),face(1.))
story.times=[s[0] for s in shots]
main=story.index(BASE+8.69)
def lens_camera(t):
    return original(BASE+8.682,main)
def camera(t,index,reflection=False):
    a=original(t,index)
    name=shots[index][1]
    elapsed=t-BASE
    if name in ('flying','chase','touching'):
        contact=a['eye']+a['focus']*a['ahead']
        contact[2]=.036
        rig=embrace.frame(round(t*60))[0][2]
        point=rig[:3,:3]@contact/.248+rig[:3,3]
        a['eye']=point-a['ahead']*a['focus']
        a['aperture']=.013
    elif name in ('dew','follow','pool'):
        pos=maple.pool if name=='pool' else maple.drop(min(elapsed,maple.LAND))
        a['eye']+=pos
        # For the last few frames, focus stays on the camera-facing skin of the drop.
        a['focus']=max(.0012,a['focus']-.0038)
        if name=='dew':
            a['aperture']*=1.-step(8.39,8.68,elapsed)
    return a
story.camera=camera
