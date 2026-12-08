from pathlib import Path
def edit(file,a,b):
    f=Path(file)
    s=f.read_text('utf8')
    assert a in s,a
    f.write_text(s.replace(a,b),'utf8')
edit('film.py','from functools import lru_cache','import take,embrace,maple\nfrom functools import lru_cache')
edit('film.py',"read('aboard.glsl')","read('maple.vert')+'\\n'+read('aboard.glsl')")
edit('film.py',"read('timber.glsl')","read('timber.glsl')+'\\n'+read('maple.frag')")
f=Path('film.py')
text=f.read_text('utf8')
edit('film.py',text[text.index('        cam=story.camera'):text.index('        pos=np.array(settings')],'''        cam=take.lens_camera(t) if reflection else story.camera(t,index)
        s=t-embrace.BASE
        settings=stage.settings(t,name)
        look,objects=stage.stages[name]
        macro=name in ('dew','follow','pool')
        if name in ('dew','follow'):
            self.draw(t,take.main,self.window,True)
        p,phase=story.note(t)
        bones,digits,osc=embrace.frame(round(t*60))
        self.model['digits'].write(digits)
        self.model['playerBones'].write(bones.transpose(0,2,1).tobytes())
        self.model['gravity'].write(pendants.directions(t,'perform'))
        eyeControl,emotion=embrace.eyes(s)
        self.model['eyes']=eyeControl
        self.model['feeling']=emotion
        settings.update(shakes=osc,clockTime=s,leafSway=maple.breeze(s),falling=maple.drop(min(s,maple.LAND)),
                        impactOne=maple.pool,impactTwo=maple.second,near=.00062 if macro else .0075)
''')
edit('film.py',"        dust=stage.particles(t,name,cam,settings['warmth'])","        dust=maple.spray(s) if name=='pool' else None")
edit('film.py',"        if old=='master':duration=0", "        if new in ('dew','final'):duration=.13\n        if old=='master':duration=0")
edit('shaders/base.glsl','uniform int shadowPass;', 'uniform float near,clockTime;uniform vec3 leafSway,falling,impactOne,impactTwo;\nuniform int shadowPass;')
edit('shaders/base.glsl','z*1.000006-(.015)','z*1.000006-2.*near')
edit('shaders/world.glsl','(.0075)/d','near/d')
edit('shaders/world.glsl','        vec3 normal=', '''        if(near<.001){
            vec2 q=hit.xz-impactOne.xz;
            n*=.25;
            n+=vec2(.007,.011)*sin(q*vec2(92.,218.)+tm*.88);
            for(int i=0;i<2;i++){
                float dt=clockTime-(i==0?17.551:18.914);
                vec2 point=hit.xz-(i==0?impactOne.xz:impactTwo.xz);
                float r=length(point);
                if(dt>0.){
                    float front=r-dt*.074;
                    n+=point/(r+.00013)*.299*exp(-dt*.84-front*front/(.00024+.000066*dt))*sin(front*304.+1.9);
                }
            }
        }
        vec3 normal=''')
edit('shaders/world.glsl','tm<67.87','tm<90.')
edit('shaders/world.glsl','float lum=dot','float lum=dot')
edit('shaders/world.glsl','if(tm>=40.62&&tm<90. && stage<.5)', 'if(tm>=40.62&&tm<90. && stage<.5 && near>.001)')
text=Path('shaders/motion.glsl').read_text('utf8')
line=next(x for x in text.splitlines() if 'if(tag>=180' in x)
edit('shaders/motion.glsl',line,'            if(tag>=180&&tag<184)p.x+=shakes[tag-180]*sin(clamp((p.y+.92)/3.32,0.,1.)*3.14159);')
edit('shaders/skin.glsl','        col+=bloom;', '''        if(kind==705||kind==706){
            float polish=smoothstep(.107,.139,local.x);
            col*=.77;
            col+=.04*polish*pow(max(0.,dot(N,normalize(V+keyLight))),11.);
        }
        col+=bloom;''')
edit('shaders/open_model.frag','    // TIMBER', '''    if(mat>=180&&mat<184){
        vec3 groove=normalize(normalize(vec3(.73,.23,.18))+V);
        col+=vec3(.99,.84,.50)*pow(max(0.,dot(N,groove)),8.);
        float sparkle=exp(-pow((local.y-.94)*82.,2.))*exp(-pow((clockTime-6.639)*6.3,2.));
        if(mat==182)col+=vec3(2.71,2.23,1.5)*sparkle;
    }
    // TIMBER''')
