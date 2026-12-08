from pathlib import Path
exec(Path('configure.py').read_text().split("patch('film.py'")[0])
patch('sculpt_guests.py',[
('    if j==0:\n        m.ellipsoid','''    # Continue the swept roots across the whole frontal hairline.
    for i in range(15):
        z=(i-7)/7
        front=.072-.033*z*z
        lock(m,[(front,.191+.006*abs(z),z*.050),
            (front+.005,.206,z*.056),
            (.042-.02*z*z,.229+.003*cos(z*2),z*.052),
            (.004,.247,z*.042),
            (-.055,.258,z*.017)],.007,.005,[0,0,1],sin(i))
    if j==0:
        m.ellipsoid'''),
("settings={'head/head-oval'", """settings={'mouth/mouth-lowerlip-height-decr':(.21,.25),'mouth/mouth-lowerlip-volume-decr':(.28,.25),
              'head/head-oval'""")])
patch('table_scene.py',[
('turn(yaw)@np.array([.11,.433,-.051])','turn(yaw)@np.array([.164,.433,-.091])'),
("p.hands[1]=pos,[-.71+.57*adjust,.37+.40*adjust,-.38*adjust]",
 "p.hands[1]=pos,mix([-.53,.61,-.178],turn(yaw)@np.array([-.31,.79,.41]),adjust)"),
('    p.talk=.47*','    p.talk=.37*')])
patch('shaders/guests.glsl',[
("float yy=.158+.0037*sin(clamp(u,0.,1.)*2.9)-.0009*u;","float yy=.1567+.0027*sin(clamp(u,0.,1.)*2.2)+.0017*u;"),
("mix(.00265,.00097","mix(.00319,.00123"),
("skin=mix(skin,vec3(.63,.30,.28),.36*lip);","skin=mix(skin,vec3(.67,.351,.31),.24*lip);"),
("vec3(.058,.051,.056)+.027*base","vec3(.055,.053,.058)+.032*base+.018*sin(local.z*2704.+local.y*216.)")])
