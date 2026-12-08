from pathlib import Path
def edit(file,a,b):
    p=Path(file)
    s=p.read_text('utf8')
    assert a in s,a
    p.write_text(s.replace(a,b),'utf8')
def cut(file,a,b,replacement=''):
    s=Path(file).read_text('utf8')
    edit(file,s[s.index(a):s.index(b,s.index(a)+len(a))],replacement)
edit('stage.py','import places,player','import coiffure\nimport places,player')
edit('stage.py','registry=dict(woman','registry=dict(styled=coiffure.styled,woman')
edit('stage.py','"woman actor"','"woman actor styled"')
cut('player.py','    # A braided loop','    for j in range(2):')
cut('player.py','    profile(m,[(.45','    for j in range(2):')
cut('player.py','        m.grid([[np.array(p)+','        m.grid([[(-.079')
edit('shaders/motion.glsl','tag==161||tag==167||tag==168','tag==161||tag==167||tag==168||tag==169')
edit('shaders/motion.glsl','            if(tag==168)', '''            if(tag==169){
                float u=1.-smoothstep(-.18,.155,p.y);
                p.z+=u*(.023*sin(tm*2.35+p.y*11.)+.021);
                p.x-=u*(.026+.017*sin(tm*2.72+p.y*14.));
            }
            if(tag==167){
                float swing=1.-smoothstep(.034,.115,p.y);
                if(p.x<-.062)swing=1.-smoothstep(.136,.25,p.y);
                p.x+=.015*sin(tm*3.1+p.z*36.)*swing;
            }
            if(tag==168)''')
edit('shaders/aboard.glsl','float dy=p.y-.143;', 'float dy=p.y-.143-.16*(abs(p.z)-.030);')
edit('shaders/aboard.glsl','(.21+.78*blink)', '(.02+.96*blink)')
edit('shaders/base.glsl','vec3(-1.3,1.34,-.32)','vec3(.0,1.5,.02)')
edit('shaders/base.glsl','vec3(-.64,.75,-.68)','vec3(1.,.36,.38)')
edit('shaders/base.glsl','dot(p,r)/4.6,dot(p,u)/3.5,-dot(p,L)/6.9','dot(p,r)/1.08,dot(p,u)/1.08,-dot(p,L)/1.6')
edit('film.py','        self.haveWindow=False','''        self.lightDepth=ctx.depth_texture((1536,1536))
        self.lightDepth.compare_func=''
        self.lightBuffer=ctx.framebuffer(depth_attachment=self.lightDepth)
        self.lightDepth.use(7)
        self.haveWindow=False''')
edit('film.py','        self.ref.use();self.ref.clear()', '''        self.lightBuffer.use()
        self.lightBuffer.clear()
        self.model['shadowPass']=1
        self.cast([n for n in objects if n in ('woman','styled','actor','lute')],t)
        self.model['shadowPass']=0
        self.ref.use();self.ref.clear()''')
edit('shaders/open_model.frag','    // TIMBER', '''    if(mat==169)col=braids(N,V,dye);
    if(mat==167)col=dye*(.46+.68*max(0.,dot(N,keyLight)))+.86*moonlight*pow(max(0.,dot(N,normalize(V+backLight))),13.)+.75*lampcolor*pow(max(0.,dot(N,normalize(V+keyLight))),18.);
    if(mat==160||mat==163||mat==164){
        float textile=.25+.59*max(0.,dot(N,keyLight))+.14*rim;
        vec3 silk=(mat==160?vec3(.48,.051,.106):vec3(.56,.113,.148));
        if(stage==6.)silk=vec3(.15,.46,.43);
        vec2 tex=vec2(local.z+local.x*.41,local.y)*15.;
        tex.x+=.5*mod(floor(tex.y),2.);
        vec2 petal=fract(tex)-.5;
        float r=length(petal),a=atan(petal.x,petal.y);
        float line=abs(r-.196-.044*sin(5.*a));
        float pet=exp(-line*77.)+.53*exp(-abs(r-.108-.039*sin(5.*a+1.3))*68.);
        silk+=vec3(.46,.27,.12)*pet;
        if(mat==160){
            float cut=local.y-.325-abs(local.z+.010)*1.83;
            if(cut>.041)silk=vec3(.831,.593,.463);
            else if(cut>.008)silk=vec3(.905,.754,.651);
            else if(cut>-.003)silk=vec3(.907,.55,.234);
        }
        if(mat!=160 && local.y<-.439)silk=vec3(.661,.379,.337);
        col=silk*textile+.13*moonlight*rim+.10*lampcolor*spec;
    }
    if(mat>=170&&mat<180)col*=.73;
    // TIMBER''')
edit('shaders/world.glsl','    result=vec4(col,d);', '''    if(tm>=40.62&&tm<67.87 && stage<.5){
        float lum=dot(col,vec3(.21,.64,.15));
        col*=mix(vec3(.34,.39,.55),vec3(.79,.81,.93),smoothstep(.51,1.12,lum));
    }
    result=vec4(col,d);''')
edit('shaders/post.glsl','min(.032,aperture','min(.060,1.58*aperture')
edit('shaders/post.glsl','col+=grain*.025','col+=grain*.013')
# Screen-left space in the portrait, and a gentler angle on the second look.
edit('story.py','face(.62,0,2,.046,1.789),face(.84,0,3,.059,1.77)','face(.68,0,2,.019,1.807),face(.81,0,3,.036,1.798)')
edit('story.py','face(1.15,24,3,.073,1.345),face(.54,16,1,.061,1.354),face(.66,9,0,.111,1.35)','face(1.01,11,4,.073,1.372),face(.66,3,2,.133,1.373),face(.73,-7,1,.181,1.37)')
