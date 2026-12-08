"""Contact-driven performance. Both wrists are solved in lute coordinates."""
import numpy as np
from math import sin,cos
from functools import lru_cache
import anatomy
from performance import turn,tilt,transform,step
from recital import build,blink,curve
import voices
BASE=4072/60
A=np.array
body=curve([
[0.,1.19,.217,.10,.47,.282],[.61,1.36,.293,.129,.54,.271],
[1.45,1.31,.245,.093,.48,.276],[2.04,1.43,.338,.166,.52,.270],
[3.05,1.25,.17,.074,.415,.291],[3.85,1.43,.333,.142,.48,.295],
[4.52,1.37,.265,.099,.43,.283],[5.45,1.37,.281,.098,.441,.279],
[6.7,1.15,.169,.069,.424,.280],[8.22,1.04,.101,.046,.446,.28],
[9.76,1.07,.13,.05,.49,.28],[11.36,1.38,.338,.138,.47,.275],
[12.20,1.43,.34,.166,.49,.265],[13.61,1.28,.227,.096,.428,.28],
[14.55,1.31,.154,.074,.462,.282],[15.49,1.38,.292,.112,.489,.28],
[16.51,1.21,.23,.089,.429,.281],[18.66,1.29,.254,.105,.446,.29],
[19.91,1.37,.261,.103,.435,.29],[20.92,1.04,.114,.061,.479,.279],
[21.94,1.14,.165,.072,.482,.28]])
neck=curve([[0,.174],[.43,.199],[1.12,.196],[1.47,.095],[2.18,.086],[2.41,.212],[3.41,.24],
            [3.79,.172],[4.45,.166],[5.02,.257],[6.23,.262],[7.91,.229],[9.11,.15],[10.47,.171],
            [11.32,.271],[12.17,.267],[12.54,.131],[13.37,.134],[13.61,.183],[14.15,.20],[14.45,.117],
            [15.36,.137],[16.1,.194],[17.89,.167],[18.67,.20],[19.58,.26],[20.34,.22],[21.9,.142]])
def digit(hand,finger,angle,spread):
    r=np.eye(4);joints=anatomy.joints[hand,finger]
    transforms=[]
    for j,pivot in enumerate(joints[:3]):
        rot=tilt(spread if j==0 else 0.)@turn(-angle*[.24,.52,.24][j])
        r=r@transform(rot,pivot-rot@pivot)
        transforms.append(r)
    tip=(r@np.r_[joints[-1],1.])[:3]
    return transforms,tip
spread=[.34,.233,-.02,-.21,-.30]
angles=[[.12,.56,.72,.89,.96],[.29,.89,1.03,1.16,1.02]]
indexTip=digit(0,1,angles[0][1],spread[1])[1]
leftTip=digit(1,1,angles[1][1],spread[1])[1]
@lru_cache(maxsize=8)
def frame(n):
    s=n/60.-BASE
    sweep,weight,flex,tap,pressure=voices.motion(s)
    vibration=voices.activation(s)[0]
    quiet=voices.focus(s)
    mixed=step(10.73,11.48,s)*(1.-step(15.61,16.12,s))
    digits=[]
    for hand in (0,1):
        digits.append(np.eye(4))
        for k in range(5):
            curl=angles[hand][k]
            if not hand:
                curl+=flex[k]
                if k==0:curl-=.14+.113*quiet
                if k>1:curl+=.17*quiet
            else:
                curl+=.10*sin(6.*s+1.52*k)+.172*weight*(k==1)+.17*tap*(k==2)
            fan=spread[k]-(.21*flex[k] if hand==0 and k==0 else 0.)
            matrices,tip=digit(hand,k,curl,fan)
            digits.extend(matrices)
    # The thumb hovers over the first course, the index over the last.
    # Broad rakes originate at the wrist; fine pairs originate at the last joint.
    roll=.52+.165*sweep+.047*tap-.32*mixed-.18*quiet
    rot=tilt(roll)@turn(.156*mixed+.055*quiet-.033)
    x=(-.003+.069*sweep)*(1.-mixed)+(.019+.026*sweep)*mixed+.026*quiet
    tip=A([x+.005*tap,-.102-.031*sweep-.041*quiet,.027+.010*abs(sweep)+.003*tap])
    right=(tip-rot@indexTip,rot)
    lr=tilt(-2.77+.032*tap)@turn(.08)
    vibrato=quiet*.0027*sin(s*24.)
    location=A([.004+vibrato+.002*tap,neck(s)[0],.023])
    left=(location-lr@leftTip,lr)
    pose=body(s)
    pose[2]+=.047*weight
    pose[3]+=.019*weight
    pose[1]+=.109*quiet
    pose[4]+=.023*quiet
    rig=build(s+BASE,pose,[right,left],offset=A([.106,pose[4],.172]))
    return rig,np.asarray(digits,'f4').transpose(0,2,1).tobytes(),vibration
def eyes(s):
    a=step(6.18,6.31,s)*(1.-step(9.34,9.56,s))+step(20.34,20.50,s)*(1.-step(21.38,21.61,s))
    return ((-.0017*a,-.00366+.0039*a,.372-.215*a,blink(s,[.97,3.80,5.742,9.62,11.152,14.22,20.305])),
             (.24+.32*a,.10+.16*a,.27,.06))
