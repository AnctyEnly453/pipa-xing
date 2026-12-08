from pathlib import Path
exec(Path('configure.py').read_text().split("patch('film.py'")[0])
patch('sculpt_guests.py',[
('(.23 if not j else .167)','(.087 if not j else .057)'),
('(.23,.31)','(.077,.16)'),
('(.26,.13)','(.127,.115)'),
('(.40,.34)','(.65,.56)'),
('(.14,.07)','(.27,.14)'),
('(.09,.04)','(-.00,.00)'),
('    def local(v):','    def local(v):'),
('        return q','''        # The chin must stay above the independently moving root of the neck.
        # Align the lower face to the eyelid and jaw guides used in the rig.
        lower=np.clip((.14-q[:,1])/.104,0.,1.)
        q[:,1]+=(.024 if j==0 else .021)*lower
        q[:,0]-=.005*np.exp(-((q[:,1]-.084)/.014)**2)*np.exp(-(q[:,2]/.019)**2)
        q[:,2]*=1.+.11*np.exp(-((q[:,1]-.085)/.014)**2)*np.exp(-(q[:,2]/.028)**2)
        return q'''),
("('mouth-open',.73),('mouth-parling',.32)","('mouth-open',.23),('mouth-parling',.041)"),
("('mouth-corner-puller',.71)","('mouth-corner-puller',.83)"),
('(.068-.009*u,.200+.026*u','(.069-.009*u,.190+.027*u')])
patch('shaders/guests.glsl',[
('.094+.107*smoothstep(-.086,.039,x)', '.094+.101*smoothstep(-.086,.039,x)-.006*bell2(z/.016)'),
('0.+29.','29.'),
('warm Japanese-paper','warm silk'),
('(.461,.421,.419)','(.587,.512,.445)')])
patch('table_scene.py',[
('[-.367,.381,.142]','[-.374,.457,.137]'),
('pos,[-.67+.56*adjust,.53+.29*adjust','pos,[-.71+.57*adjust,.37+.40*adjust'),
('p.talk=.56*','p.talk=.47*'),
('p.brow=.43*','p.brow=.19*'),
('+.79*span(t,168.18','+.43*span(t,168.18'),
('2.41,2.07,-.073','2.41,2.49,-.064'),
('2.26,1.58,-.11','2.26,1.95,-.053')])
patch('year.py',[
('C(-.195,1.413,1.64,-31,1,z=-.071,f=.016)','C(-.19,1.409,1.461,-39,1,z=-.058,f=.012)'),
('C(-.283,1.394,1.90,-16,0,z=.038,f=.015)','C(-.236,1.394,1.87,-35,0,z=.067,f=.012)'),
('C(-.072,1.376,2.14,-33,1,z=.054,f=.018)','C(.064,1.37,1.67,-59,1,z=-.011,f=.019)'),
('C(.03,1.417,1.366,-44,2','C(.06,1.417,1.12,-55,2'),
("S(171.183,'held'","S(170.836,'held'"),
('C(-.943,1.384,1.703,-9,2,z=.97','C(-.926,1.392,1.51,-9,2,z=.89'),
('C(-.442,.602,1.339,-21,9','C(-.526,.53,1.174,-39,13'),
('story.camera=direction.original','''def camera(t,index):
    cam=direction.original(t,index)
    name=shots[index][1]
    if name=='glimpse':
        cam['focus']+=.128*acting.span(t,166.83,167.16,168.07,168.31)
    return cam
story.camera=camera''')])
patch('after_party.py',[
('[-.26,1.018,.15]','[-.22,1.071,.112]'),
('[-.117,1.195,.11]','[-.093,1.213,.051]'),
('+=.067*bell','+=.035*bell'),
('[-.073,1.186,.067]','[-.062,1.217,.066]'),
('-.1','-.1')])
