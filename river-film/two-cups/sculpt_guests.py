"""Two separate young adult sculpts with a jaw-opening and cheek-lifting shape key.
Anatomical source and surface texture are from the local CC0 pack."""
from pathlib import Path
from zipfile import ZipFile
from math import sin,cos,pi
import numpy as np
from models import Mesh
from landing import profile
from company import cluster
from coiffure import lock
from io import BytesIO
from PIL import Image
context={}
code=Path('../portrait-study/work/bodydata.py').read_text(encoding='utf8')
exec(code[:code.index("morph(p,'macrodetails/asian-female")],context)
morph=context['morph']
groups=context['groups']
points=context['p']
uv=np.asarray(context['uv'])
lid=Path('../glance-study/work/eyelid_guides.py').read_text()
lid=lid[lid.index('zs=np.linspace'):lid.index('np.savez_compressed')]
from scipy.ndimage import gaussian_filter1d

def hair(j):
    m=Mesh()
    ink=(.057,.047,.038)
    bronze=(.87,.615,.261)
    white=(.626,.833,.727)
    # Brushed-back sweeps end under a tied crown, exposing both brows.
    m.ellipsoid((-.045,.208,0),(.092,.043,.071),ink,169,16)
    for s in (-1,1):
        for k in range(9):
            u=k/8
            lock(m,[(.069-.009*u,.190+.027*u,s*(.002+.021*u)),
                 (.044,.187+.053*u,s*(.052-.018*u)),
                 (-.007,.151+.080*u,s*(.076-.012*u)),
                 (-.087,.148+.09*u,s*.059),
                 (-.113,.211+.029*u,s*.033),
                 (-.059,.251,s*.009)],.014,.005,[0,1,0],u)
        lock(m,[(.034,.192,s*.056),(.015,.162,s*.072),(.011,.126,s*.068),(.015,.099,s*.058)],.0049,.002,[1,0,0],.8)
        for k in range(3):
            lock(m,[(-.09,.202,s*.051),(-.116,.14,s*.046),(-.125,.054,s*(.032+.007*k)),(-.103,-.053+.021*k,s*.063)],
                 .014,.008,[0,0,1],k)
    # Continue the swept roots across the whole frontal hairline.
    for i in range(15):
        z=(i-7)/7
        front=.072-.033*z*z
        lock(m,[(front,.191+.006*abs(z),z*.050),
            (front+.005,.206,z*.056),
            (.042-.02*z*z,.229+.003*cos(z*2),z*.052),
            (.004,.247,z*.042),
            (-.055,.258,z*.017)],.007,.005,[0,0,1],sin(i))
    if j==0:
        m.ellipsoid((-.058,.258,0),(.042,.052,.037),ink,169,15)
        profile(m,[(.252,-.058,.044,.040),(.267,-.058,.044,.04)],(.289,.54,.467),342,32)
        m.tube([(-.052,.271,-.087),(-.055,.276,.096)],.0036,white,342)
        m.ellipsoid((-.054,.276,.098),(.006,.006,.017),white,342,8)
        for s in (-1,1):
            m.grid([[(-.108-.039*u-.02*sin(u*4),.252-.25*u,s*.055+w*.008) for w in [-1,1]] for u in np.linspace(0,1,19)],(.29,.483,.416),342)
    else:
        # Small openwork crown with chased ribs over the gathered hair.
        m.ellipsoid((-.056,.269,0),(.039,.049,.035),ink,169,12)
        profile(m,[(.247,-.053,.042,.043),(.262,-.053,.04,.041)],bronze,342,26)
        for a in np.arange(7)*2*pi/7:
            m.tube([(-.054+.041*cos(a),.256,.04*sin(a)),(-.06+.046*cos(a),.283,.044*sin(a)),(-.063+.034*cos(a),.307,.031*sin(a)),(-.068,.322,0)],.0027,bronze,342,5)
        m.ellipsoid((-.015,.258,0),(.005,.009,.008),(.78,.205,.12),342,8)
    return np.pad(m.array(),((0,0),(0,9)))

def sculpt(j):
    p=points.copy()
    factor=[.67,.91][j]
    for sex,w in [('male',factor),('female',1.-factor)]:
        morph(p,'macrodetails/asian-'+sex+'-young',w)
        morph(p,'macrodetails/universal-'+sex+'-young-averagemuscle-averageweight',w)
    settings={'mouth/mouth-lowerlip-height-decr':(.21,.25),'mouth/mouth-lowerlip-volume-decr':(.28,.25),
              'head/head-oval':(.44,.24),'head/head-fat-decr':(.077,.16),
              'chin/chin-width-decr':(.127,.115),'nose/nose-greek-incr':(.20,.37),
              'nose/nose-scale-horiz-decr':(.26,.38),'mouth/mouth-scale-horiz-decr':(-.00,.00)}
    for side in ('l','r'):
        settings['cheek/'+side+'-cheek-volume-decr']=(.04,.18)
        settings['eyes/'+side+'-eye-scale-incr']=(.65,.56)
        settings['eyes/'+side+'-eye-height2-incr']=(.27,.14)
    for key,w in settings.items():morph(p,key,w[j])
    eye=p[np.unique([q[0] for f in groups['helper-r-eye'] for q in f])].mean(0)
    def local(v):
        q=np.stack([.053+(v[:,2]-eye[2])*.103,.145+(v[:,1]-eye[1])*.112,-v[:,0]*.02935/abs(eye[0])],-1)
        # Soften the mandibular angle while preserving the lips' width.
        q[:,2]*=1.-(.087 if not j else .057)*np.exp(-((q[:,1]-.069)/.039)**2)
        # The chin must stay above the independently moving root of the neck.
        # Align the lower face to the eyelid and jaw guides used in the rig.
        lower=np.clip((.14-q[:,1])/.104,0.,1.)
        q[:,1]+=(.024 if j==0 else .021)*lower
        q[:,0]-=.005*np.exp(-((q[:,1]-.084)/.014)**2)*np.exp(-(q[:,2]/.019)**2)
        q[:,2]*=1.+.11*np.exp(-((q[:,1]-.085)/.014)**2)*np.exp(-(q[:,2]/.028)**2)
        return q
    a=local(p)
    targets=[]
    for keys in [[('mouth-open',.23),('mouth-parling',.041)],[('mouth-corner-puller',.83),('eye-left-slit',.098),('eye-right-slit',.08)]]:
        pos=p.copy()
        for name,w in keys:morph(pos,'expression/units/asian/'+name,w)
        targets.append(local(pos)-a)
    pieces=[]
    for key,tag in [('body',700),('helper-l-eye',701),('helper-r-eye',701)]:
        tri=[]
        for face in groups[key]:
            if min(a[v,1] for v,_ in face)<-.031:continue
            for k in range(1,len(face)-1):tri.extend([face[0],face[k],face[k+1]])
        vid,tid=np.asarray(tri).T
        coords=a[vid].reshape(-1,3,3)
        cross=np.cross(coords[:,1]-coords[:,0],coords[:,2]-coords[:,0])
        normal=np.zeros_like(a)
        np.add.at(normal,vid,np.repeat(cross,3,axis=0))
        normal/=np.maximum(np.linalg.norm(normal,axis=1,keepdims=True),1.e-11)
        row=np.zeros((len(vid),19),'f4')
        row[:,:3]=a[vid];row[:,3:6]=normal[vid];row[:,6:8]=uv[tid];row[:,9]=tag
        row[:,13:16]=targets[0][vid]
        row[:,16:19]=targets[1][vid]
        pieces.append(row)
    mesh=np.concatenate(pieces)
    exec(lid,{'mesh':mesh,'np':np,'gaussian_filter1d':gaussian_filter1d})
    return mesh
if __name__=='__main__':
    with ZipFile('../work/materials.zip') as z:
        im=Image.open(BytesIO(z.read('skins/young_asian_male/young_lightskinned_male_diffuse3.png')))
        im.thumbnail((2048,2048));im.save('assets/anatomy/guestskin.png')
    for j,name in enumerate(['scholar','guest']):
        body=np.load('../annual-feast/work/person_'+name+'.npy')
        body=body[np.isin(body[:,9],[160,163,164,340,341,705,706])]
        body=np.pad(body,((0,0),(0,6)))
        a=np.concatenate([body,sculpt(j),hair(j)])
        np.save('work/person_'+name+'.npy',a)
        np.save('work/extra_'+name+'.npy',cluster(a))
