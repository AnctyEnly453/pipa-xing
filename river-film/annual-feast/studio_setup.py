from pathlib import Path
def edit(path,changes):
    f=Path(path)
    s=f.read_text(encoding='utf-8')
    for old,new in changes:
        if isinstance(old,tuple):
            a=s.index(old[0])
            b=s.index(old[1],a)
            s=s[:a]+new+s[b:]
        else:
            assert old in s,old
            s=s.replace(old,new)
    f.write_text(s,encoding='utf-8')
edit('film.py',[
('import passage,movement,drumming,jets','import direction,blocking_days as movement\nfrom PIL import ImageFont\nidentity=np.eye(4,dtype="f4").tobytes()'),
("'lashMap']","'lashMap','shopSigns']"),
("read('open_model.vert').replace","read('open_model.vert').replace('    rimGuide=articulation.xy;',read('capital.vert')+'\\n    rimGuide=articulation.xy;').replace"),
("read('open_model.frag').replace","read('open_model.frag').replace('    // TIMBER',read('capital.frag')+'\\n    // TIMBER').replace"),
('        for slot,im in textures:', '''        atlas=Image.new('RGB',(384,320))
        label=ImageDraw.Draw(atlas)
        font=ImageFont.truetype('C:/Windows/Fonts/simkai.ttf',85)
        for j,word in enumerate(['鮮果','花市','綾羅']):
            for i,ch in enumerate(word):label.text((64+128*j,97+i*116),ch,fill='white',anchor='mm',font=font)
        textures.append((14,atlas))
        for slot,im in textures:'''),
('source=stage.registry[name]','person=name.startswith(("person_","extra_"))\n            source=None if person else stage.registry[name]'),
("if not cache.exists() or Path(source.__module__+'.py').stat().st_mtime>cache.stat().st_mtime:", "if source and (not cache.exists() or Path(source.__module__+'.py').stat().st_mtime>cache.stat().st_mtime):"),
("if name in ('actor','poet') else", "if person or name in ('actor','poet') else"),
('    def draw(self,t,index,target,reflection=False):','''    def ensemble(self,cast,props):
        shader=self.model
        shader['propPlacement'].write(identity)
        for p in cast:
            shader['role']=movement.roles[p.name]
            shader['seating']=float(p.seated)
            shader['costume']=p.tint
            shader['stride']=p.walk
            shader['delight']=p.joy
            shader['eyes']=(p.look,-.0018,.19+p.close,p.bl)
            shader['feeling']=(.06,.065,.10,.1)
            shader['digits'].write(p.data[1])
            shader['playerBones'].write(p.data[0])
            self.model_for(p.mesh).render()
            if p.lute:self.model_for('lute').render()
        shader['role']=0
        for asset,matrix in props:
            shader['propPlacement'].write(matrix)
            self.model_for(asset).render()
        shader['propPlacement'].write(identity)

    def draw(self,t,index,target,reflection=False):'''),
(("        if 'woman' in objects:",'        pos=np.array'),'''        environment=direction.scene.get(name)
        cast,guests,props=direction.company_frame(round(t*60),environment) if environment else ([],[],[])
        self.model['propPlacement'].write(identity)
        self.model['role']=0
        self.model['delight']=0.
        if 'woman' in objects:
            bones=remember.pose(t,name,0.)
            self.model['digits'].write(movement.fingers('offer')[1])
            self.model['playerBones'].write(bones.transpose(0,2,1).tobytes())
            self.model['gravity'].write(pendants.directions(t,'perform'))
            self.model['eyes'],self.model['feeling']=remember.eyes(t,name)
        settings.update(clockTime=t,near=.0075,warmth=.65 if environment else 0.)
        def visible(p):
            delta=p.p-cam['eye']
            z=np.dot(cam['ahead'],delta)
            return z>-.5 and abs(np.dot(cam['rightward'],delta))<z*.56+.79 and abs(np.dot(cam['upward'],delta))<z*.26+1.1
        guests=[p for p in guests if visible(p)]
'''),
("        self.model['shadowPass']=0","        if environment:self.ensemble(cast,props)\n        self.model['shadowPass']=0"),
(('        dust=jets.', '        ctx.enable_only(0)'),'''        if environment:self.ensemble(guests+cast,props)
'''),
(('        duration={','        mixed=dt'),'''        duration={'smooth':.09,'street':.21,'lesson':.11,'curtain':.10,'powder':.09,'offer':.09}.get(new,0.)
''')])
edit('shaders/base.glsl',[('uniform vec4 noteAge;', 'uniform mat4 propPlacement;uniform float stride,seating,delight;uniform vec3 costume;uniform int role;uniform sampler2D shopSigns;\nuniform vec4 noteAge;'),('return vec3(dot(p,r)/1.08','if(role>0 || (tm>=150.606 && tm<178.))return vec3(dot(p,r)/3.85,dot(p,u)/2.92,-dot(p,L)/5.1);\n    return vec3(dot(p,r)/1.08')])
# tm is declared after lightFrame. Use a dedicated size switch instead.
edit('shaders/base.glsl',[('uniform mat4 propPlacement;', 'uniform float capitalLight;uniform mat4 propPlacement;'),('role>0 || (tm>=150.606 && tm<178.)','capitalLight>.5')])
edit('film.py',[('settings.update(clockTime=t','settings.update(capitalLight=float(bool(environment)),clockTime=t')])
edit('shaders/mimic.glsl',[('    return p;', '''    float corners=mound((y-.089)/.016)*mound((z-.018)/.013)*front;
    p.y+=.0067*delight*corners;
    p.z+=sign(p.z)*.0045*delight*corners;
    p.y+=.0028*delight*mound((y-.123)/.013)*mound((z-.032)/.019)*front;
    p.y-=.0023*delight*mound((y-.079)/.009)*mound(z/.016)*front;
    return p;''')])
edit('shaders/world.glsl',[('    if(stage==11.){','''    if(stage>=12.){
        vec3 sky=stage<=13.?mix(vec3(.99,.86,.68),vec3(.44,.70,.95),smoothstep(0.,.43,ray.y)):mix(vec3(.46,.36,.533),vec3(.071,.178,.366),smoothstep(-.08,.29,ray.y));
        if(stage==14.||stage==15.)sky=vec3(.163,.087,.126);
        result=vec4(sky,200.);gl_FragDepth=1.;return;
    }
    if(stage==11.){''')])
