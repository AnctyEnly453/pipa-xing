"""Facial performance on the studio clock. Eye orientation is expressed in world
space during a fixation so that it is independent of the neck and shoulders."""
from math import sin,cos,exp
from functools import lru_cache
import numpy as np
from scipy.interpolate import PchipInterpolator
from performance import step,bell
def curve(rows):
    rows=np.asarray(rows,float)
    return PchipInterpolator(rows[:,0],rows[:,1:],axis=0)
# Torso heading, torso pitch, head heading, chin pitch, slight tilt to one side.
first=curve([
 [43.61,1.45,.035,1.45,.10,.00],
 [44.29,1.48,.055,1.58,.21,-.034],
 [44.65,1.46,.050,1.54,.21,-.066],
 [45.23,1.42,.047,1.24,.118,-.085],
 [45.62,1.40,.039,1.15,.084,-.089],
 [45.97,1.39,.043,1.13,.091,-.078],
 [46.28,1.39,.052,1.18,.172,-.063],
 [46.53,1.38,.073,1.23,.256,-.048]])
second=curve([
 [48.31,1.28,.125,1.44,.32,.0],
 [48.68,1.30,.105,1.39,.289,.028],
 [49.05,1.31,.109,1.36,.285,.041],
 [49.38,1.30,.101,1.33,.260,.028],
 [49.84,1.28,.077,1.18,.179,-.030],
 [50.24,1.247,.061,1.036,.107,-.066],
 [50.6,1.24,.061,1.016,.092,-.064],
 [51.04,1.25,.068,1.034,.094,-.051],
 [51.32,1.25,.076,1.064,.121,-.035],
 [51.87,1.27,.101,1.248,.257,.025],
 [52.27,1.29,.129,1.322,.316,.046],
 [52.65,1.31,.143,1.34,.327,.043],
 [53.50,1.33,.24,1.65,.40,0]])
third=curve([
 [57.20,1.27,.094,1.155,.148,-.014],
 [57.68,1.26,.10,1.143,.165,-.009],
 [58.23,1.28,.138,1.28,.317,.047],
 [58.64,1.29,.157,1.36,.351,.061],
 [59.70,1.30,.160,1.32,.346,.035]])
def pose(t,v):
    for path in (first,second,third):
        if path.x[0]<=t<=path.x[-1]:
            return path(t)
    return (*v,0.)
def breath(t):
    return (.0039*bell(45.52,.46,t)-.0014*bell(46.3,.37,t)
            +.0064*bell(50.24,.68,t)+.0017*bell(50.89,.35,t)-.0036*bell(51.86,.58,t))
def lowering(t):
    return .155*step(45.05,45.94,t)*(1.-.69*step(46.02,46.63,t))
# Relative to the current eyeline: a short lift, then a shift to the
# listener. There is a tiny corrective fixation before she looks away.
fixations=curve([
 [40.5,1.28,.37],[42.76,1.10,.21],[43.12,.86,.02],[43.41,.86,.02],
 [43.70,1.66,.52],[44.52,1.68,.49],[44.63,1.48,.22],
 [44.73,1.43,.17],[44.84,1.04,.012],[45.24,.946,-.026],
 [45.31,.88,-.041],[45.78,.88,-.041],[45.86,1.00,.044],
 [45.94,1.14,.35],[46.19,1.23,.56],[46.52,1.24,.62],
 [46.63,.68,-.27],[47.18,.68,-.10],[47.49,1.30,.58],
 [48.53,1.48,.61],[49.07,1.53,.56],[49.16,1.39,.325],
 [49.32,1.35,.296],[49.46,.978,.086],[49.72,.945,.061],
 [49.82,.847,-.016],[50.32,.848,-.015],[50.41,.80,-.045],
 [50.79,.801,-.043],[50.95,.84,.008],
 [51.06,1.035,.30],[51.26,1.11,.53],[51.56,1.20,.63],
 [52.70,1.275,.65],[54.15,1.60,.68],
 [57.24,1.09,.25],[57.51,1.08,.26],[57.65,1.18,.44],[57.90,1.25,.67],[60.1,1.38,.60]])
# Lid coverage, inner brow tension, parted lips, pressed lips.
emotion=curve([
 [40.5,.31,.01,0,.06],[42.8,.17,.11,.08,.03],[43.69,.43,.19,.03,.22],
 [44.49,.51,.16,.0,.31],[44.76,.27,.30,.04,.14],[45.08,.055,.48,.31,.05],
 [45.67,.12,.60,.54,.02],[45.84,.20,.59,.28,.11],[46.17,.54,.36,.0,.59],
 [46.51,.52,.25,.02,.28],[47.01,.17,.09,.0,.08],[48.45,.48,.13,.00,.05],
 [49.04,.57,.21,.03,.13],[49.35,.42,.22,.02,.16],[49.66,.17,.50,.17,.04],
 [50.12,.04,.73,.52,.02],[50.49,.10,.97,.86,.01],[50.77,.19,.91,.40,.04],
 [51.09,.31,.84,.027,.57],[51.36,.39,.77,.0,.84],[51.83,.43,.49,.0,.35],
 [52.24,.39,.35,.05,.18],[53.67,.49,.20,.10,.02],[57.28,.34,.45,.07,.12],
 [57.75,.48,.51,.02,.20],[58.31,.54,.36,.0,.23],[59.79,.41,.18,.03,.10]])
# Mechanical closure is faster than reopening. During the look-away
# the eye stays partly hooded after the lid releases.
def blink(t):
    val=0.
    for start,down,wait,up,depth in [(41.61,.062,.016,.133,.96),(43.47,.058,.025,.145,1),
            (45.88,.068,.044,.19,.98),(47.24,.058,.013,.12,.97),
            (48.77,.086,.047,.196,.87),(51.01,.076,.061,.255,1.),
            (53.16,.069,.013,.128,.97),(57.69,.055,.052,.23,.81)]:
        closed=start+down
        val+=depth*step(start,closed,t)*(1-step(closed+wait,closed+wait+up,t))
    return val
def controls(t,rotation):
    yaw,pitch=fixations(np.clip(t,*fixations.x[[0,-1]]))
    look=rotation.T@np.array([cos(yaw)*cos(pitch),-sin(pitch),sin(yaw)*cos(pitch)])
    # Keep the iris comfortably within the eye corners when she turns.
    local_z=.0069*np.tanh(look[2]*1.75)
    local_y=.0089*np.tanh(look[1]*1.48)
    lid,brow,part,press=emotion(np.clip(t,*emotion.x[[0,-1]]))
    return (local_z,local_y,float(lid),blink(t)), (float(brow),float(part),float(press),breath(t)*100)
