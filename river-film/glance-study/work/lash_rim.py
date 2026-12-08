exec(open('work/eyelid_guides.py',encoding='utf8').read().split('for tag in')[0])
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from models import Mesh
mesh=mesh[mesh[:,9]!=703]
front=depth(700)
j=np.searchsorted(ys,top+.00055)
xs=gaussian_filter1d(front[j,np.flatnonzero(good)],2)
rims=Mesh()
u=np.linspace(0,1,44)
z0=np.interp(u,[0,1],[z.min(),z.max()])
x0=np.interp(z0,z,xs)
y0=np.interp(z0,z,top)
for side in [-1,1]:
    pts=np.stack([x0+.00046,y0+.00029,z0*side],-1)
    radius=.00053*(.01+np.sin(np.pi*u)**.52)*(.43+u)
    rims.tube(pts,radius,(.16,.056,.03),703,6)
    for n in range(17):
        i=int(12+n*1.76)
        a=pts[i]
        size=.52+.5*u[i]+.12*np.cos(n*21)
        out=np.array([.0015,.00056,side*.0009])*size
        tip=out+[.0006,.00069,.00029*side]
        rims.tube([a,a+out*.5,a+out,a+tip],[.00012,.00011,.00007,.00001],(.12,.049,.026),703,4)
layer=rims.array()
layer=np.column_stack([layer,np.interp(abs(layer[:,2]),z,top),np.interp(abs(layer[:,2]),z,bottom),np.zeros(len(layer))]).astype('f4')
np.savez_compressed(p,mesh=np.concatenate([mesh,layer]),joints=joints)
Path('work/actor.npy').unlink(missing_ok=True)
