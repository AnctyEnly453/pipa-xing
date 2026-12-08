"""Find the exposed eye contour on the sculpted mesh, projected onto its frontal plane."""
import numpy as np
from scipy.ndimage import gaussian_filter1d
from pathlib import Path
p=Path('assets/anatomy/actor.npz')
with np.load(p) as asset:
    mesh=asset['mesh']
    joints=asset['joints']
zs=np.linspace(.005,.057,321)
ys=np.linspace(.126,.163,301)
def depth(kind):
    tris=mesh[mesh[:,9]==kind,:3].reshape(-1,3,3)
    keep=(tris[:,:,0].max(1)>.035)&(tris[:,:,2].min(1)<zs[-1])&(tris[:,:,2].max(1)>zs[0])&(tris[:,:,1].min(1)<ys[-1])&(tris[:,:,1].max(1)>ys[0])
    depth=np.full((len(ys),len(zs)),-np.inf)
    for tri in tris[keep]:
        s=slice(*np.searchsorted(zs,[tri[:,2].min(),tri[:,2].max()]))
        t=slice(*np.searchsorted(ys,[tri[:,1].min(),tri[:,1].max()]))
        a,b=tri[1]-tri[0],tri[2]-tri[0]
        dz=zs[None,s]-tri[0,2]
        dy=ys[t,None]-tri[0,1]
        det=a[2]*b[1]-b[2]*a[1]
        if abs(det)<1e-15:continue
        u=(dz*b[1]-dy*b[2])/det
        v=(dy*a[2]-dz*a[1])/det
        val=np.where((u>=0)&(v>=0)&(u+v<=1),tri[0,0]+a[0]*u+b[0]*v,-np.inf)
        depth[t,s]=np.maximum(val,depth[t,s])
    return depth
eyedepth=depth(701)
mask=eyedepth>depth(700)
good=np.any(mask,axis=0)
z=zs[good]
bottom=gaussian_filter1d(ys[mask[:,good].argmax(0)],1.6)
top=gaussian_filter1d(ys[-1-mask[::-1,good].argmax(0)],1.6)
print('width and lid edges', np.round(np.stack([z,bottom,top])[:,::16]*1000,1))
for tag in (700,703):
    indices=mesh[:,9]==tag
    points=abs(mesh[indices,2])
    mesh[indices,10]=np.interp(points,z,top)
    mesh[indices,11]=np.interp(points,z,bottom)
np.savez_compressed(p,mesh=mesh,joints=joints)
Path('work/actor.npy').unlink(missing_ok=True)
