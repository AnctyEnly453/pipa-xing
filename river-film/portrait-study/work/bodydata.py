import numpy as np
from zipfile import ZipFile
from collections import defaultdict
import json
z=ZipFile('../work/human.zip')
base='makehuman-master/makehuman/data/'
def text(n):return z.read(base+n).decode('utf8')
p=[];uv=[];groups=defaultdict(list)
for row in text('3dobjs/base.obj').splitlines():
 a=row.split()
 if not a:continue
 if a[0]=='g':name=a[1]
 if a[0]=='v':p.append(list(map(float,a[1:4])))
 if a[0]=='vt':uv.append(list(map(float,a[1:3])))
 if a[0]=='f':groups[name].append([tuple(int(x)-1 for x in s.split('/')[:2]) for s in a[1:]])
p=np.array(p,float)
def morph(data,target,w=1.):
 for row in text('targets/'+target+'.target').splitlines():
    if row and row[0].isdigit():
        i,x,y,z=row.split()
        data[int(i)]+=np.array([float(x),float(y),float(z)])*w
morph(p,'macrodetails/asian-female-young')
def points(key):return np.unique([q[0] for face in groups[key] for q in face])
def center(key):return p[points(key)].mean(0)
weights=json.loads(text('rigs/default_weights.mhw'))
if __name__=='__main__':
 print(list(groups)[:35])
 for key in groups:
    if ('joint' in key and ('eye' in key or 'head' in key or 'finger-2' in key or 'hand' in key)) or 'helper' in key and 'eye' in key: print(key,center(key).round(2))
 print(weights.keys())
 print([p.split('/')[-1] for p in z.namelist() if 'eye' in p and ('close' in p or 'blink' in p)][:11])
 print([p for p in z.namelist() if 'macrodetails' in p and 'female-young-averagemuscle-averageweight' in p][:4])
 print([k for k in groups if 'finger' in k][:14])
