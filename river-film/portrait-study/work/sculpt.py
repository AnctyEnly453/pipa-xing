from bodydata import *
from pathlib import Path
from PIL import Image
import io
pack=ZipFile('../work/materials.zip')
morph(p,'macrodetails/universal-female-young-averagemuscle-averageweight')

for key,weight in {
 'head/head-oval':.42,
 'chin/chin-width-decr':.24,
 'chin/chin-prominent-decr':.15,
 'mouth/mouth-scale-horiz-decr':.40,
 'mouth/mouth-trans-up':.23,
 'mouth/mouth-angles-up':.10,
 'mouth/mouth-cupidsbow-incr':.22,
 'mouth/mouth-scale-vert-decr':.21,
 'nose/nose-scale-horiz-decr':.46,
 'nose/nose-flaring-decr':.44,
 'nose/nose-scale-vert-decr':.21,
 'nose/nose-point-width-decr':.16,
 'nose/nose-greek-incr':.13,
}.items():morph(p,key,weight)
for side in ['l','r']:
 for suffix,amount in [('scale-incr',.51),('height2-incr',.22),('bag-decr',.43)]:
    morph(p,'eyes/'+side+'-eye-'+suffix,amount)
 morph(p,'cheek/'+side+'-cheek-bones-decr',.38)
dest=Path('assets/anatomy');dest.mkdir(exist_ok=True)
def image(n,new):
 im=Image.open(io.BytesIO(pack.read(n)))
 im.thumbnail((2048,2048))
 im.save(dest/(new+'.png'))
image('skins/young_asian_female/young_lightskinned_female_diffuse3.png','skin')
actor=[]
def part(pos,uv,faces,kind,weights=None):
 ix=[];it=[]
 for f in faces:
    for i in range(1,len(f)-1):
        for a,b in [f[0],f[i],f[i+1]]:
            ix.append(a);it.append(b)
 if kind in (700,701):
    # One Loop refinement with shared vertices, retaining UV seams.
    triangles=np.array(ix).reshape(-1,3)
    tex=np.array(uv)[it].reshape(-1,3,2)
    adjacent=defaultdict(set)
    edges=defaultdict(list)
    for tri in triangles:
        for i in range(3):
            a,b,c=tri[i],tri[(i+1)%3],tri[(i+2)%3]
            adjacent[a].update([b,c])
            edges[tuple(sorted([a,b]))].append(c)
    rounded=pos.copy()
    for i,near in adjacent.items():
        rounded[i]=pos[i]*.625+np.mean(pos[list(near)],axis=0)*.375
    vertices=list(rounded)
    middle={}
    for k,op in edges.items():
        middle[k]=len(vertices)
        vertices.append(.375*sum(pos[list(k)])+.25*np.mean(pos[op],axis=0))
    pos=np.array(vertices)
    uv=[];ix=[]
    for tri,tx in zip(triangles,tex):
        ids=list(tri)+[middle[tuple(sorted((tri[i],tri[(i+1)%3])))] for i in range(3)]
        coords=list(tx)+[(tx[i]+tx[(i+1)%3])*.5 for i in range(3)]
        for i in [0,3,5,3,1,4,4,2,5,3,4,5]:
            ix.append(ids[i])
            uv.append(coords[i])
    it=np.arange(len(uv))
 ix=np.array(ix)
 pts=pos[ix].reshape(-1,3,3)
 norm=np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0])
 n=np.zeros_like(pos)
 np.add.at(n,ix,np.repeat(norm,3,axis=0))
 n/=np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-12)
 result=np.zeros((len(ix),13),'f4')
 result[:,:3]=pos[ix];result[:,3:6]=n[ix]
 result[:,6:8]=np.asarray(uv)[it]
 result[:,9]=kind
 if weights is not None:result[:,10:13]=weights[ix]
 actor.append(result)
def head(p):
 y=(p[:,1]-5.7929)*.105+.145
 z=-p[:,0]*.107
 z*=1.-.09*np.exp(-((y-.066)/.046)**2)
 y+=.010*np.exp(-((y-.052)/.047)**2)
 y+=.0027*np.tanh((abs(z)-.030)*135)*np.exp(-((y-.145)/.016)**2)
 return np.stack([(p[:,2]-.62)*.104,y,z],axis=-1)
sk=[f for f in groups['body'] if min(p[v,1] for v,_ in f)>4.233]
part(head(p),uv,sk,700)
for side in ['l','r']:
 part(head(p),uv,groups['helper-'+side+'-eye'],701)
def addon(path,kind,img,name):
 image(path.rsplit('/',1)[0]+'/'+img,name)
 tag=path.split('/')[-1]
 obj=pack.read(path+'.obj').decode('utf8')
 clo=pack.read(path+'.mhclo').decode('utf8')
 pts=[];fs=[];ut=[]
 for row in obj.splitlines():
    a=row.split()
    if not a:continue
    if a[0]=='vt':ut.append(list(map(float,a[1:3])))
    if a[0]=='f':fs.append([tuple(int(x)-1 for x in s.split('/')[:2]) for s in a[1:]])
 ready=False
 for row in clo.splitlines():
    a=row.split()
    if not a or a[0].startswith('#'):continue
    if a[0]=='verts':ready=True;continue
    if ready:
        if not a[0].isdigit():continue
        if len(a)==1:q=p[int(a[0])]
        else:q=np.array(a[3:6],float)@p[np.array(a[:3],int)]+np.array(a[6:9],float)
        pts.append(q)
 pos=head(np.asarray(pts))
 if kind in (702,703):pos[:,0]+=.00055
 if kind==704:
    pos[:,0]-=.002
    print('hair bounds',pos.min(0),pos.max(0))
 part(pos,ut,fs,kind)
addon('eyelashes/eyelashes01/eyelashes01',703,'eyelashes01.png','lash')
def unit(a):return a/np.linalg.norm(a)
handj=[]
for side in ['r','l']:
 hand=center(f'joint-{side}-hand')
 pivots=np.array([[center(f'joint-{side}-finger-{i}-{k}') for k in range(1,5)] for i in range(1,6)])
 x=unit(pivots[2,1]-hand)
 y0=unit(pivots[1,0]-pivots[4,0]);y=unit(y0-np.dot(y0,x)*x)
 axis=np.stack([x,y,np.cross(x,y)*(1 if side=='r' else -1)],axis=1)*.111
 coords=(p-hand)@axis
 sk=[f for f in groups['body'] if all(np.linalg.norm(p[v]-hand)<2.07 and coords[v,0]>-.071 for v,_ in f)]
 joints=(pivots-hand)@axis
 print(side,joints[:,[0,3]].round(3))
 handj.append(joints)
 wt=np.zeros((len(p),16),float)
 for i in range(15):
    for index,w in weights['weights'][f'finger{i//3+1}-{1+i%3}.'+side.upper()]:wt[index,i+1]=w
 wt[:,0]=np.clip(1.-wt.sum(axis=1),0,1)
 ids=np.argsort(-wt,axis=1)[:,:2];scores=np.take_along_axis(wt,ids,axis=1)
 binds=np.column_stack([ids,scores[:,1]/np.maximum(scores.sum(axis=1),1e-6)])
 part(coords,uv,sk,705 if side=='r' else 706,binds)
np.savez_compressed(dest/'actor.npz',mesh=np.concatenate(actor),joints=handj)
print('eyes',head(np.array([center('joint-r-eye')])))

print('center',head(np.array([center('helper-r-eye')])))
