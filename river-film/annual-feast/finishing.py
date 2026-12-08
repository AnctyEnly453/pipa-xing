from pathlib import Path
exec(Path('studio_setup.py').read_text(encoding='utf8').split("edit('film.py'")[0])
edit('company.py',[
("        a=np.load('work/styled.npy').reshape(-1,3,10)","        from coiffure import styled\n        a=styled().array().reshape(-1,3,10)"),
('    # Crossed collar', '''    # Raised fabric return, dipping over the breastbone. The narrow silk
    # border is modelled on the same continuous surface as the shoulder.
    collar=[]
    for v in np.linspace(0,1,6):
        rise=.486+.019*v
        x=-.038+.002*v
        rx=.055-.010*v
        rz=.059-.015*v
        y=rise-.021*np.maximum(0.,np.cos(u))**2
        collar.append(np.column_stack((x+rx*np.cos(u),y,rz*np.sin(u))))
    m.grid(collar,ivory,341)
    m.tube(collar[-1],.0013,gold,341,5)
    # Crossed collar'''),
('    if male:\n        if kind', '''    if male:
        if kind'''),
('face[mask,2]*=width[mask]','''width+=.043*np.exp(-((y-.066)/.022)**2)
    face[mask,2]*=width[mask]
    face[mask,1]+=.0021*np.exp(-((y[mask]-.055)/.015)**2)
    if kind=='companion':
        face[mask,2]*=1.+.12*np.exp(-((y[mask]-.090)/.05)**2)
        face[mask,0]-=.004*np.exp(-((y[mask]-.117)/.013)**2)'''),
('for k in range(71):','''profile(m,[(-.034,.058,.002,.002),(.012,.055,.017,.019),(.043,.058,.017,.025),(.067,.048,.011,.021)],(.391,.337,.286),342,30)
            for k in range(71):'''),
('(.56,.51,.46) if k%3','(.71,.66,.55) if k%3')])
edit('coiffure.py',[(('        # The few loose locks','        for i in range(6):'),'''        # Two soft side wisps are broad enough to survive a moving camera.
        for j in range(2):
            path=[(.072,.207,-.015),(.078,.192,s*.013),(.071,.174+j*.003,s*.039),
                  (.055,.147+j*.004,s*.057),(.031,.098+j*.012,s*.068)]
            lock(m,path,.0015,.00072,[0,1,0],.17)
''')])
edit('shaders/capital.vert',[('if(mat==342){','''if(mat==341){
    p=(playerBones[0]*vec4(pos,1.)).xyz;
    surface=mat3(playerBones[0])*surface;
}
if(mat==342){''')])
edit('shaders/capital.frag',[
('if(mat==342)col','if(mat==341)col=dye*light;\n    if(mat==342)col'),
('col=poetSkin(720,N,V);','''float z=abs(local.z), y=local.y;
            float front=smoothstep(.008,.044,local.x);
            float key=smoothstep(-.52,.83,dot(N,normalize(vec3(.78,.34,-.41))));
            vec3 skin=vec3(.844,.652,.527)*(.53+.51*key);
            float mustache=bell2((y-.096+z*.38)/.0034)*(1.-smoothstep(.016,.03,z));
            float brow=bell2((y-.159-.003*sin(z*86.))/.0031)*bell2((z-.031)/.018);
            skin=mix(skin,vec3(.135,.079,.058),front*(brow*.89+mustache*(role==5?.21:.78)));
            col=mix(col,skin,.87);
'''),
('float grin=smoothstep(.66,1.,delight);','''float grin=smoothstep(.76,1.,delight)*.47;
        if(role==3||role==8){
            col=col*.84+.16*vec3(.873,.692,.591);
        }'''),
('if(stage==14.&&role>0 && world.z>3.52)col*=.50;', '''if(stage==14.&&role>0 && world.z>3.52)col*=.50;
    if(stage==14.&&mat==233)col*=.61;''')])
edit('shaders/mimic.glsl',[('.0067*delight','.0041*delight'),('.0045*delight','.0036*delight')])
edit('shaders/skin.glsl',[('lip*.59','lip*(role==1?.36:.51)'),('vec3(.73,.182,.238)','vec3(.77,.263,.302)')])
edit('blocking_days.py',[
('self.look=0.','self.look=0.\n        self.lookY=-.0012'),
('        bones[:,:3,:]*=self.h','        bones[1,1,3]-=.020\n        bones[:,:3,:]*=self.h'),
('    p.playing(beat,.193','    p.look=.0019*end\n    p.lookY=-.0035+.003*end\n    p.close=.11*proud\n    p.playing(beat,.193'),
('    fan.close=.18*glance','    fan.close=.22*glance\n    fan.look=.0033*glance\n    girl.look=-.0013*lift'),
('    girl.close=.19*laugh','    girl.look=-.002*step(176.49,176.67,t)+.0015*bell(169.28,.4,t)\n    girl.lookY=-.0009-.0031*flinch\n    girl.close=.18*laugh'),
('    girl.bl=blink','    girl.bl=blink'),
('175.66,176.84','175.66,176.52'),
('    tutor.hands[0]=pos','    tutor.hands[0]=pos')])
edit('film.py',[("p.look,-.0018,.19+p.close","p.look,p.lookY,.164+p.close")])
edit('recital.py',[('pole=A([-.91,-.88,.42]) if j==0 else A([.87,-.94,-.23])','pole=A([-.59,-1.24,-.31]) if j==0 else A([.59,-1.24,-.29])')])
edit('direction.py',[
('C(.152,.988,.681,38,5,z=.198),C(.102,.888,.665,28,4,z=.157)','C(.113,.992,.727,1,16,z=.188),C(.043,.828,.764,1,4,z=.133)'),
('C(2.21,1.327,1.10,11,3,z=.31)','C(2.16,1.344,1.09,14,4,z=.31)'),
("face(.95,-21,2,.048,1.457),face(.81,-12,1,.022,1.453)","face(1.07,4,2,.064,1.42),face(.91,7,2,.041,1.439)"),
("C(.294,1.491,1.32,-8,2,z=.012)","C(.249,1.478,1.39,9,3,z=.012)"),
("    if place=='garden':","    if place=='lane':\n        for j in range(11):member(-15.8+j*1.076+.42*(t-151),2.25+.33*cos(j),.02 if j%2 else 2.71,'walk' if j%2 else 'trade')\n    if place=='garden':")])
edit('capital.py',[('def theatre():\n    m=Mesh()','''def theatre():
    m=Mesh()
    for x in [-2.2,-1.3,-.4,.5,1.4,2.3]:
        box(m,(x,1.74,-2.65),(.87,2.65,.028),(.239,.364,.397),359)
        lantern(m,x,2.19,-1.71)
''')])
