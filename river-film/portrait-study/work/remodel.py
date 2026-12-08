from pathlib import Path
f=Path('work/bodydata.py')
s=f.read_text('utf8').replace("'work/human.zip'","'../work/human.zip'")
f.write_text(s,'utf8')
f=Path('work/sculpt.py')
s=f.read_text('utf8').replace("'work/materials.zip'","'../work/materials.zip'").replace('dest=Path',"""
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
dest=Path""")
s=s.replace(' ix=np.array(ix)',""" if kind in (700,701):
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
 ix=np.array(ix)""")
s='\n'.join(l for l in s.splitlines() if not l.startswith(("addon('eyebrows","addon('hair")))
s=s.replace("return np.stack([(p[:,2]-.62)*.104,(p[:,1]-5.7929)*.105+.145,-p[:,0]*.107],axis=-1)", """y=(p[:,1]-5.7929)*.105+.145
 z=-p[:,0]*.107
 z*=1.-.09*np.exp(-((y-.066)/.046)**2)
 y+=.010*np.exp(-((y-.052)/.047)**2)
 y+=.0027*np.tanh((abs(z)-.030)*135)*np.exp(-((y-.145)/.016)**2)
 return np.stack([(p[:,2]-.62)*.104,y,z],axis=-1)""")
s+="\nprint('center',head(np.array([center('helper-r-eye')])))\n"
f.write_text(s,'utf8')
