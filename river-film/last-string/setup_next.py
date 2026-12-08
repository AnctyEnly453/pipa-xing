from pathlib import Path
def edit(path,changes):
    f=Path(path)
    s=f.read_text(encoding='utf-8')
    for old,new in changes:
        if isinstance(old,tuple):
            a=s.index(old[0])
            b=s.index(old[1],a) if old[1] else len(s)
            s=s[:a]+new+s[b:]
        else:
            assert old in s,old
            s=s.replace(old,new)
    f.write_text(s,encoding='utf-8')
edit('film.py',[
('import take,embrace,maple,drumming,voices','import passage,movement,drumming'),
('range(5 if t<150 else 2)','range(4)'),
(('        cam=take.','        pos=np.array'),'''        cam=story.camera(t,index)
        settings=stage.settings(t,name)
        look,objects=stage.stages[name]
        p,_=story.note(t)
        macro=False
        if 'woman' in objects:
            bones,digits=movement.frame(round(t*60))
            self.model['digits'].write(digits)
            self.model['playerBones'].write(bones.transpose(0,2,1).tobytes())
            self.model['gravity'].write(pendants.directions(t,'perform'))
            self.model['eyes'],self.model['feeling']=movement.eyes(t)
        if 'poet' in objects:
            self.model['witnessEyes']=witness.eyes(t)
            self.model['joints'].write(host(round(t*60),name,False))
        bend,_,osc,light,age=movement.playing(t)
        settings.update(excite=light,noteAge=age,shakes=osc,clockTime=t,near=.0075,
                        birdAt=passage.bird(t),stringPush=bend/.248,stopAt=movement.neck(t)[0]/.248)
'''),
(('        dust=maple.','        ctx.enable_only(0)'),'''        dust=passage.spray(t) if name=='charge' else stage.particles(t,name,cam,0.)
        if dust is not None and len(dust):self.drops(dust)
        if name=='resume':
            ctx.enable(gl.BLEND)
            ctx.blend_func=(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ZERO,gl.ONE)
            self.raw.depth_mask=False
            self.drops(drumming.rain(t-4072/60.))
            self.raw.depth_mask=True
            ctx.disable(gl.BLEND)
'''),
(('        duration=.0','        mixed=dt'),'''        duration={'bird':.095,'stream':.19,'catch':.14,'grief':.17,
                  'witness':.27,'poised':.18,'rend':.13,'fleet':.24,'moon':.41}.get(new,0.)
'''),
('default=story.OPEN','default=movement.START'),('default=story.VERSE','default=movement.END')])
edit('shaders/motion.glsl',[
('uniform vec3 gravity','uniform float stringPush, stopAt;\nuniform vec3 gravity'),
('            if(tag==221)', '            if(tag==182)p.x+=stringPush*clamp(min((p.y+.9)/(stopAt+.9),(2.4-p.y)/(2.4-stopAt)),0.,1.);\n            if(tag==221)'),
(('        float tear=smoothstep','    }else if(tag==216)'),'''        float u=max(0.,tm-129.407-.106*(1.26-p.y));
        float tear=1.-exp(-u*5.6);
        p.z+=2.65+.055*sin(tm*2.8+p.x*6.4+p.y*2.)+.013*sin(p.x*14.+tm*4.);
        p.x+=s*tear*(1.58+.19*p.y);
        p.y+=s*tear*.29*freeEnd;
        p.z+=tear*freeEnd*.30*cos(p.y*7.+tm*5.);
'''),
(('    float t=tm-(tm<150.', '    float a=-.36'),'''    float t=tm-116.814;
    float phase=t/.682-i*.23;
    float g=phase*6.283185;
    float bob=.058+.070*cos(g-4.);
    if(p.y<1.06 && mat==60){
        bool front=p.x>.012;
        float cycle=fract(phase-(front?0.:.44)-(p.z<0.?.12:0.));
        float lower=1.-smoothstep(.04,1.10,p.y);
        float swing=clamp((cycle-.265)/.735,0.,1.);
        float lift=pow(max(0.,sin(PI*swing)),1.12);
        float x=.47-3.41*cycle+3.41*swing*swing*(3.-2.*swing);
        float knee=exp(-pow((p.y-.53)/.24,2.));
        p.x+=x*lower+(front?.21:-.14)*knee*lift;
        p.y+=lower*((front?.49:.37)*lift-bob-.008);
    }
'''),
('p.y+=.029+.063*sin(g-.71);','p.y+=bob;'),
('p.x+=mod(t*4.31+i*4.457,23.)-8.;','p.x+=t*5.-i*2.53;'),
('p.z-=mod(i*3.16,7.4);','p.z-=mod(i*1.56,3.97);')])
edit('shaders/world.glsl',[('tm<90. && stage','tm<133. && stage'),('tm<90.)||','tm<134.67)||')])
edit('shaders/stream.glsl',[('92.28,96.42','92.28,95.60'),
('    col=mix(col,frozen,ice);','''    // A fallen blossom rides the current into the narrowing seam. Its
    // shadow and soft reflection remain visible through the thin ice.
    float progress=clamp((tm-92.535)/2.25,0.,1.);
    for(int i=0;i<3;i++){
        float id=float(i);
        float x=-1.63*pow(1.-progress,1.91)+.013*sin(tm*10.-id)*(1.-form)-.093*id;
        float z=.17*sin(x*3.3+.4)+.047*sin(x*7.9)+.021*sin(tm*7.4+id*13.)*(1.-form);
        vec2 petal=rot(4.7*progress+id*7.)*(p-vec2(x,z));
        petal/=vec2(.061,.032)*(1.-.22*id);
        petal.y*=1.+.34*petal.x;
        float d=length(petal)+.108*exp(-24.*petal.y*petal.y);
        float edge=1.-smoothstep(.93,1.,d);
        vec3 rose=mix(vec3(.53,.071,.113),vec3(1.37,.64,.69),clamp(.45+.47*petal.x+.32*d,0.,1.));
        col=mix(col,rose,edge);
        frozen=mix(frozen,rose,.32*edge);
    }
    col=mix(col,frozen,ice);''')])
