from pathlib import Path
source=Path('../portrait-study/work')
exec((source/'bodydata.py').read_text('utf8').split("if __name__")[0].replace('asian-female-young','asian-male-young'))
morph(p,'macrodetails/universal-male-young-averagemuscle-averageweight')
morph(p,'head/head-oval',.16)
morph(p,'mouth/mouth-scale-horiz-decr',.15)
morph(p,'nose/nose-greek-incr',.16)
morph(p,'nose/nose-scale-horiz-decr',.22)
for side in ['l','r']:
    morph(p,'eyes/'+side+'-eye-scale-incr',.25)
    morph(p,'eyes/'+side+'-eye-bag-incr',.21)
eye=center('helper-r-eye')
def head(pos):
    return np.stack([.053+.110*(pos[:,2]-eye[2]),.145+.109*(pos[:,1]-eye[1]),-.02935*pos[:,0]/abs(eye[0])],-1)
sculpt=(source/'sculpt.py').read_text('utf8')
exec(sculpt[sculpt.index('actor=[]'):sculpt.index('def head(')])
sk=[f for f in groups['body'] if min(head(p[[v for v,_ in f]])[:,1])>-.026]
part(head(p),uv,sk,700)
for side in ['l','r']:part(head(p),uv,groups['helper-'+side+'-eye'],701)
np.savez_compressed('assets/anatomy/poet.npz',mesh=np.concatenate(actor),joints=[])
exec(Path('../glance-study/work/eyelid_guides.py').read_text('utf8').replace('actor.npz','poet.npz').replace('actor.npy','poet.npy'))
