from pathlib import Path
exec(Path('configure.py').read_text().split("patch('film.py'")[0])
patch('film.py',[("textures.append((14,atlas.convert(\"RGBA\")))","from paper_shadow import mask\n        textures.append((14,mask()))"),
("['scholar','guest']","['scholar','guest','traveller','elder','visitor']")])
patch('recital.py',[('pole=A([-.59,-1.24,-.31]) if j==0 else A([.59,-1.24,-.29])','pole=body@A([-.47,-1.36,.39*(1 if j==0 else -1)])')])
patch('table_scene.py',[
('-.074+.111*seat','-.196+.234*seat'),
('p.p+[-.099,.433,.095]','p.p+turn(yaw)@np.array([.11,.433,-.051])'),
('            g.pack()', '''            if gender in ['scholar','guest']:
                g.mesh='extra_visitor' if (k+j)%3 else 'extra_elder'
            g.pack()'''),
('2.38,2.09,.027','2.38,2.09,.027'),
('171.59,-.192,.899,.463','171.59,-.075,.899,.554'),
('172.25,-.167,.882,.514','172.25,-.021,.882,.586')])
patch('blocking_days.py',[('else -.079,.143*s','else -.191,.145*s')])
patch('after_party.py',[
('    brother.hands[0]','    brother.mesh="person_traveller"\n    brother.hands[0]'),
('-.074,.13','-.202,.14'),
('p.hands[1]=mix(rest,[-.282,1.149,-.362],step(188.543,189.65,t)*(1-letgo)),[-.818,-.228,-.31]','hold=step(188.543,189.65,t)*(1-letgo)\n    p.hands[1]=mix(rest,[-.282,1.149,-.362],hold),mix([-.13,-.923,-.19],[-.818,-.228,-.31],hold)')])
patch('year.py',[
("    if name=='glimpse':\n        cam['focus']+=.128*acting.span(t,166.83,167.16,168.07,168.31)","""    if name in ('glimpse','held','leave','whisper','answer'):
        import numpy as np
        actors,_,_=company(round(t*60),direction.scene[name])
        i=1 if name in ('glimpse','held','leave') else 0
        if name=='glimpse':cam['aperture']=.007
        aim=(actors[i].bones[1]@np.array([.061,.139,0.,1.]))[:3]
        cam['focus']=float(np.dot(aim-cam['eye'],cam['ahead']))
    if name=='doorway':cam['aperture']=.017"""),
("C(.084,1.327,2.34,-43,4,z=-.082,f=.017)","C(.102,1.398,1.47,-62,2,z=-.082,f=.017)")])
p=Path('chambers.py')
s=p.read_text()
x=s.index("    a=np.load('../river-cut/work/horse.npy')")
s=s[:x]+s[s.index("    return m",x):]
s=s.replace("m.ellipsoid((-.178,.273,.063),(.112,.153,.156),(.233,.335,.37),355,16)", """profile(m,[(.093,-.167,.031,.052),(.13,-.172,.086,.139),(.237,-.172,.099,.152),(.322,-.176,.077,.126),(.365,-.171,.033,.042)],(.336,.477,.505),355,24,.08)
    for z in (-.087,.082):
        m.tube([(-.243,.17,z),(-.265,.235,z),(-.219,.343,z),(-.179,.385,z)],.007,(.749,.561,.392),350,6)""")
p.write_text(s)
patch('shaders/guests.glsl',[
('col+=.051*noise(world.xy*7.12);','''col+=.051*noise(world.xy*7.12);
            vec2 q=world.xy-vec2(-.54+(tm-190.39)*2.37,.18+.031*cos(tm*8.91));
            vec2 st=(q/.753+vec2(1.86,.19))/vec2(3.52,2.72);
            float shadow=texture(shopSigns,clamp(st,.001,.999)).r;
            col*=mix(vec3(1.),vec3(.62,.63,.73),shadow);'''),
('if(mat==700)col+=vec3(.080,.047,.024)', 'if(mat==700)col+=vec3(.141,.094,.061)'),
("if(stage==21.){","""if(stage>=21.&&role==2&&mat==700){
        float z=abs(local.z);
        float mark=bell2((local.y-.136+.08*z)/.0017)*bell2((z-.030)/.014);
        col*=1.-.13*mark;
        col=mix(col,vec3(.79,.692,.626)*(.70+.26*max(N.x,0.)),.19);
    }
    if(stage==21.){""")])
