"""A fan of streams from the opening vessel; detached drops inherit the
direction of their parent jet at launch and then fall under gravity."""
import numpy as np
from stage import stream
rng=np.random.default_rng(603)
jets=37
samples=175
shape=(jets,samples)
az=np.arange(jets)[:,None]*2.39996+rng.normal(0,.036,shape)
start=rng.uniform(0,.057,(jets,1))+rng.random(shape)**1.26*.252
horizontal=rng.uniform(.70,3.25,(jets,1))*(1.05-start*1.84)+rng.normal(0,.12,shape)
vertical=rng.uniform(.7,4.61,(jets,1))*(1.03-start*1.09)+rng.normal(0,.21,shape)
height=rng.uniform(.55,.89,(jets,1))-.84*start+rng.normal(0,.009,shape)
radius=.0022+.0098*rng.random(shape)**2.14
def water(t):
    elapsed=(t-113.965)*.344
    if elapsed<=0:return
    age=elapsed-start
    distance=.095+horizontal*age
    y=height+vertical*age-4.905*age**2
    xyz=np.stack([distance*np.cos(az),y,distance*np.sin(az)],axis=-1)
    keep=(age>0)&(y>0)
    return stream(xyz[keep],radius[keep],0)
