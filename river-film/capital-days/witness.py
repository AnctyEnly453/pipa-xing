"""The poet at the far gunwale, and the response of his garment to falling tears."""
from models import Mesh
from wardrobe import person
import numpy as np
from recital import curve,blink
from performance import step,bell
def robe():
    mesh=person().array().reshape(-1,3,10)
    center=mesh[:,:,:3].mean(axis=1)
    x,y,z=center.T
    cap=(mesh[:,0,6]<.32)&((y>.19)|(x<0))
    keep=(mesh[:,0,9]!=122)|cap
    m=Mesh();m.chunks=[mesh[keep].reshape(-1,10)]
    r=np.random.default_rng(243)
    for i in range(120):
        z=r.uniform(-.024,.024)
        x=.066-.19*abs(z)
        height=.063+.012*r.random()
        size=(1.-abs(z)*17)*(.037+r.random()*.048)
        m.tube([(x,height,z),(x+.007,height-.012,z*.92),(x+.008,height-size*.60,z*.66),(x+.002,height-size,z*.48)],[.0012,.002,.0014,.0002],(.08,.059,.055) if i%13 else (.26,.225,.194),122,4)
    return m
def poet():
    m=Mesh()
    a=np.load('assets/anatomy/poet.npz')['mesh']
    a[:,9]+=20
    m.chunks=[a]
    return m
# yaw, pitch, torso tilt
keys=curve([
 [235.28,2.56,.21,.14],[236.59,2.44,.31,.16],[237.74,2.47,.29,.154],[239.52,2.83,.107,.077],
 [241.3,3.28,.236,.12],[243.9,3.21,.248,.132],
 [247.48,2.58,.11,.14],[251.94,2.92,.321,.13],[265.88,2.52,.216,.097],
 [270.14,2.89,.26,.149],[272.76,3.25,.185,.12],[276.28,3.18,.27,.13],
 [297.32,2.87,.127,.07],[299.36,2.64,.20,.09],[300.84,2.74,.36,.13],
 [304.41,2.66,.194,.098],[305.37,2.68,.217,.102],[306.87,2.82,.101,.051],
 [307.73,2.84,.109,.042],[308.87,2.62,.31,.106],[310.44,2.52,.47,.161],
 [313.53,2.61,.41,.143],[315.93,2.91,.248,.082],[317.43,3.21,.177,.124],
 [320.88,3.28,.25,.122],[335.,3.40,.14,.07]])
def eyes(t):
    air=bell(239.25,1.33,t)+bell(306.42,1.37,t)
    blinked=blink(t,[236.83,239.03,242.62,250.63,266.02,271.23,299.76,306.27,308.21,313.61,316.09])
    return (.002,-.0025+.0036*air,.27,blinked)
