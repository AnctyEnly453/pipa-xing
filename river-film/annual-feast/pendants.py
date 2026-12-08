"""Baked pendulum response to the translation of each attachment point."""
from functools import lru_cache
import numpy as np
from scipy.ndimage import gaussian_filter1d
import phrasing

anchors=np.array([[-.031,.239,.113],[-.042,.242,.116],[-.053,.245,.119],
                  [-.010,.102,-.068],[-.010,.102,.068]])
lengths=np.array([.099,.132,.071,.052,.052])
@lru_cache(maxsize=4)
def bake(scene):
    # Separate moving and seated shots, so the edit is not a physical impulse.
    start,end={'arrival':(40.,46.6),'heldBreath':(46.48,54.5),'bowHead':(57.20,60.)}[scene]
    hz=90
    clock=np.arange(start,end,1/hz)
    heads=np.array([phrasing.pose(t,scene,0.)[1] for t in clock],float)
    sites=anchors[None,:,:]@heads[:,:3,:3].transpose(0,2,1)+heads[:,None,:3,3]
    accel=gaussian_filter1d(sites,2.6,axis=0)
    accel=np.gradient(np.gradient(accel,axis=0),axis=0)*hz**2
    wind=np.zeros((len(clock),5,3))
    wind[:,:,0]=-.23+.12*np.sin(3.38*clock[:,None])
    slope=np.zeros((5,3))
    speed=slope.copy()
    path=[]
    for force in wind-accel:
        force[:,1]=0.
        speed+=((force-9.81*slope)/lengths[:,None]-3.9*speed)/hz
        slope+=speed/hz
        gravity=np.c_[slope[:,0],-np.ones(5),slope[:,2]]
        path.append(gravity/np.linalg.norm(gravity,axis=-1,keepdims=True))
    return start,hz,np.array(path)
def directions(t,scene):
    if scene in ('adjust','testNotes','pressure'):
        scene='heldBreath'
    if scene not in ('arrival','heldBreath','bowHead'):
        return np.array([[0.,-1.,0.]]*5,'f4').tobytes()
    start,hz,p=bake(scene)
    i=np.clip((t-start)*hz,0,len(p)-1.001)
    result=p[int(i)]*(1-i%1)+p[int(i)+1]*(i%1)
    return result.astype('f4').tobytes()
