"""Shots on the barge and at the maple tip, on one absolute audio clock."""
import numpy as np
from story import S,C,face,river,shots,camera as original
import story,stage,maple,embrace,drumming
from performance import step
from math import sin,cos
from models import unit
from embrace import BASE
def shot(t,tag,*keys):S(BASE+t,tag,*keys)
stage.registry.update(beads=drumming.crowns,tip=maple.leaf,drop=maple.hanging,crown=maple.crowns)
stage.add('opening flying touching turn portrait chase player bridge pearl final rainRail whisper weave',0,stage.singer)
stage.add('dew follow',0,stage.singer+' tip drop crown')
stage.add('rainRail',0,stage.singer+' beads')
stage.add('pool',0,stage.singer+' crown')
shots.clear()
shot(0.,'opening',C(.101,1.155,2.49,-20,2,z=.11),C(.129,1.164,2.00,-3,3,z=.128),C(.097,1.094,1.27,16,5,z=.12))
# Position close-up shots relative to the instrument frame, following the strings.
shot(1.188,'flying',C(-.023,-.101,.63,31,7,11),C(.0,-.105,.43,40,18,26),C(-.007,-.105,.47,52,-2,34))
shot(3.230,'rainRail',C(-.52,.69,2.2,-8,-8,z=.21),C(.16,.89,2.,15,-13,z=.22))
shot(5.104,'whisper',C(.021,-.126,.44,59,13,1),C(.019,-.142,.244,62,4,-12),C(.019,-.14,.229,64,-7,-15))
shot(7.321,'turn',C(.171,1.227,1.06,-17,-2,z=.161),face(.84,-11,3,.136,1.345))
def macro(rx,ry,d,az,el,f=.022):
    return C(rx,ry,d,az,el,0,f=f)
shot(8.486,'dew',macro(-.024,.024,.238,-1,-7),macro(-.006,.006,.122,-14,-6),
     macro(0,.0007,.044,-18,-4),macro(0.,0.,.0070,-18,-4))
barge=river(.018,1.357,9.74,-10,-1.8)
shot(10.729,'portrait',C(.13,1.125,1.97,-13,3,z=.122),C(.116,1.116,1.58,8,2,z=.122))
shot(11.413,'weave',C(.0,-.078,.47,27,21,8),C(.003,-.097,.39,41,39,22),
      C(.020,-.095,.34,55,18,8),C(.0,-.08,.375,63,3,-13),C(.001,-.066,.50,39,-12,-16))
shot(15.74,'follow',macro(-.007,.004,.092,-12,-4),macro(-.002,.001,.073,-17,-4),macro(.0,-.002,.065,-23,-1),macro(.0,-.001,.095,-23,11),macro(.0,.004,.124,-21,12))
# The camera is slightly below the leaf and above the water at impact.
shot(17.56,'pool',macro(0.,.006,.125,-21,12),macro(.0,.009,.149,-23,9),macro(.024,.002,.192,-20,10),macro(.056,.004,.219,-16,7),macro(.046,.009,.283,-11,5))
shot(19.594,'final',river(-.27,.483,6.92,-12,-2),C(.05,1.098,4.44,-12,1),C(.046,1.305,2.32,-8,1),C(.081,1.241,1.80,0,1))
shot(21.90,'end',face(1.),face(1.))
story.times=[s[0] for s in shots]
main=story.index(BASE+10.73)
def lens_camera(t):
    cam=original(BASE+10.729,main)
    s=t-BASE
    shift=(1.-step(9.53,10.729,s)) if s<12 else 1.
    cam['focus']+=7.77*shift
    cam['eye']-=cam['ahead']*7.77*shift
    cam['eye'][1]+=.20*shift
    return cam
def camera(t,index,reflection=False):
    a=original(t,index)
    name=shots[index][1]
    elapsed=t-BASE
    if name=='rainRail':
        u=step(3.17,5.118,elapsed)
        origin=np.array([-.752+1.38*u,.410+.018*sin(1.39*t)-.016*u,1.97+.123*u])
        target=np.array([.08,.94+.023*u,.004])
        forward=unit(target-origin)
        right=unit(np.cross(forward,[0.,1.,0.]))
        a.update(eye=origin,ahead=forward,rightward=right,upward=np.cross(right,forward),focal=.296,focus=.39+.11*u,aperture=.0038)
    elif name in ('flying','chase','touching','whisper','weave'):
        contact=a['eye']+a['focus']*a['ahead']
        contact[2]=.036
        rig=embrace.frame(round(t*60))[0][2]
        point=rig[:3,:3]@contact/.248+rig[:3,3]
        a['eye']=point-a['ahead']*a['focus']
        a['aperture']=.017 if name in ('weave','whisper') else .013
    elif name in ('dew','follow','pool'):
        pos=maple.pool if name=='pool' else maple.drop(min(elapsed,maple.LAND))
        a['eye']+=pos
        # For the last few frames, focus stays on the camera-facing skin of the drop.
        a['focus']=max(.0012,a['focus']-.0038)
        if name=='dew':
            a['aperture']*=1.-step(10.45,10.73,elapsed)
    return a
story.camera=camera
