from pathlib import Path
exec(Path('configure.py').read_text().split("patch('film.py'")[0])
patch('shaders/tide.vert',[
('mat<=410','mat<=411'),('float radius=(.139+.059*v*v)','float radius=(.131+.036*v*v)'),
("p.z+=.042*reveal*sin(a*2.)*v;","""p.z+=.015*reveal*sin(a*2.)*v;
        // The lifted front panel slips over the bun, folding toward the back.
        float roll=smoothstep(.67,1.,veilUp);
        p.x-=roll*.207*smoothstep(-.58,.41,side)*smoothstep(.22,.96,v);
        p.y+=roll*.065*smoothstep(-.60,.13,side)*v;
        p.z*=1.-.17*roll*v;
""")])
patch('currents.py',[
('step(193.83,196.16,t)','step(193.57,195.85,t)'),
('193.47,194.02,196.15,196.93','193.22,193.78,195.74,196.63'),
('hem=(wife.bones[1]@np.r_[.139-.019*lift,-.162+.412*lift,.069,1.])[:3]',
 'hem=(wife.bones[1]@np.r_[.112-.159*step(.70,1.,lift),-.155+.441*lift,.099,1.])[:3]'),
('wife.hands[0]=mix(rest,hem,early),[.44,.77,-.32]','wife.hands[0]=mix(rest,hem,early),[.20,.66,-.49]'),
('    husband.pack()\n    tie','    husband.pack()\n    tie'),
('invoice+[-.05,.012,.004]', 'invoice+[-.035,.049,.032]'),
('invoice+[-.031,.066,.009]', 'invoice+[-.056,.074,.057]'),
("props.append(wrap(wife))","props.append(boneProp('mantle',wife.bones[0]))"),
("wife.hands[0]=fingers,[.573,.744,-.096]","wife.hands[0]=fingers,[.327,.821,-.202]"),
("fingers=mix(fingers,wife.p+[-.16,.559,.169],reach)", "fingers=mix(fingers,wife.p+[-.105,.581,.149],reach)\n    if t>=226.:wife.mode='pluck'+str(-round(9*step(226.15,227.72,t)))")])
patch('recollection.py',[
('-.397+.061*toward','-.401+.006*toward'),('.277+.135*toward','.221+.081*toward'),
('.031,.205-.081*turnTo,.063','.034,.201-.044*turnTo,-.059'),
('at,[.65,.546,-.22]','at,[.411,.842,-.155]'),
('wrist,catch','wrist+[.006,.008,.025],catch')])
patch('year.py',[
("C(-.122,1.826,1.831,-53,2,z=-1.391),C(.216,1.792,2.14,-43,4,z=-1.604),C(.34,1.708,1.7,-24,7,z=-1.664)",
 "C(.11,1.804,2.327,24,4,z=-1.624),C(.293,1.816,1.782,11,2,z=-1.697),C(.42,1.78,1.702,6,4,z=-1.735)"),
("S(204.178,'book'","S(202.79,'unheard',C(-.217,1.931,1.27,139,3,z=-1.053),C(-.23,1.926,1.07,118,2,z=-1.043))\nS(204.178,'book'"),
("knot interrupt book gap","knot interrupt unheard book gap"),
("C(.535,1.571,1.513,20,7","C(.532,1.699,1.813,18,7"),
("C(-.074,1.153,.785,-8,8,z=.085),C(-.119,1.13,.641,9,2,z=.117)",
 "C(-.091,1.089,.91,-31,4,z=.12),C(-.098,1.071,.737,-19,2,z=.134)"),
("C(1.188,1.440,.973,-129,3,z=2.28)","C(1.188,1.440,1.093,-116,3,z=2.28)")])
patch('river_people.py',[
('y>.224','y>.195'),
("(.189,-.025,.101,.085),(.20,-.026,.101,.088)","(.184,-.020,.109,.088),(.20,-.018,.109,.090)"),
('for j in range(140 if i else 60):','for j in range(252 if i else 132):'),
("rng.uniform(-.014,.014)","rng.uniform(-.021,.021)"),
("y=.059+rng.uniform","y=.065+rng.uniform"),
('(.028+.055*i)','(.032+.033*i)')])
patch('film.py',[("        for pr in (self.world,self.model", "        if 231.63<t<237.49:options['lineAlpha']*=1.-movement.step(231.63,232.12,t)\n        for pr in (self.world,self.model")])
patch('shaders/tide.frag',[
("if(mat==400){","""if(mat==411){
        vec2 q=vec2(local.z+.33*local.x,local.y)*27.;
        q.x+=.5*floor(q.y);
        vec2 tile=fract(q)-.5;
        float bloom=exp(-abs(length(tile)-.217-.053*cos(5.*atan(tile.y,tile.x)))*47.);
        col=dye*(.50+.48*lit)+vec3(.527,.292,.175)*.32*bloom+vec3(.28,.31,.52)*back;
        col*=.93+.08*noise(local.zy*1034.);
    }
    if(mat==400){"""),
("vec3(.84,.92,.95)*light","vec3(.54,.67,.73)*light"),
("if(role>0){","""if(mat==700&&(role==5||role==6)){
        float beard=(1.-smoothstep(.057,.074,local.y))*(1.-smoothstep(.016,.027,abs(local.z)));
        col=mix(col,vec3(.18,.134,.107),beard*smoothstep(.036,.062,local.x)*.73);
    }
    if(role>0){""")])
with open('mooring.py','a') as f:f.write("""
def mantle():
    m=Mesh()
    cloth=(.64,.297,.328)
    def pt(u,v):
        radius=.058+.10*v+.009*sin(16*u)*v
        width=.071+.136*v+.008*cos(13*u)*v
        x=-.021+radius*cos(u)
        z=width*sin(u)
        fall=.127+.071*(1.-cos(u))+.038*sin(u)
        y=.497-fall*v**1.49
        return (x,y,z)
    angle=np.linspace(-pi,pi,89)
    for a,b,c in [(0.,.024,(.85,.539,.271)),(.024,.941,cloth),(.941,.953,(.871,.556,.326)),(.953,1.,cloth)]:
        m.grid([[pt(u,v) for u in angle] for v in np.linspace(a,b,22 if b-a>.6 else 3)],c,411)
    m.grid([[(.109+.025*t+.013*cos(v*6+t*1.3),.405-.436*t+.026*v,.023+.092*t+v*(.049-.018*t)) for v in np.linspace(-1.,1.,14)] for t in np.linspace(0,1,20)],cloth,411)
    return m
registry['mantle']=mantle
""")
