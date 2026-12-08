from pathlib import Path
exec(Path('studio_setup.py').read_text(encoding='utf8').split("edit('film.py'")[0])
edit('company.py',[('    if male:\n        head=np.load', "    if male and kind!='tutor':\n        head=np.load"),
("width+=.043*np.exp", "if male:width=np.ones_like(y)*.98\n    width+=.043*np.exp"),
("face[mask,2]*=1.+.10*np.exp","face[mask,2]*=1.+.015*np.exp"),
("x=.065-.28*abs(z)","x=.064-.28*abs(z)")])
edit('direction.py',[('1.16,165,11,z=2.55','1.16,181,11,z=2.55'),('1.31,159,4,z=2.73','1.44,199,4,z=2.73'),('.919,154,1,z=2.72','1.16,204,2,z=2.72')])
edit('shaders/capital.frag',[
('vec3(.78,.34,-.41)','vec3(.88,.43,.19)'),
('vec3(.845,.692,.583)*(.48+.47*key)','vec3(.906,.728,.625)*(.43+.5*key)'),
('float mustache=bell2((y-.096+z*.38)/.0034)','float mustache=bell2((y-.097+z*.35)/.0043)'),
('col=mix(col,skin,.82);','col=mix(col,skin,.94);'),
('col=mix(col,vec3(.63,.62,.55),brow*.68)','col=mix(col,vec3(.33,.296,.24),brow*.38)'),
('col*=1.-age*.17','col*=1.-age*.11')])
