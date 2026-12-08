exec(open('work/act1.py',encoding='utf8').read().split('edit("stage.py"')[0])
edit('stage.py','import coiffure','import witness\nimport coiffure')
edit('stage.py','def shift(t,name):', '''registry.update(poet=witness.poet,robe=witness.robe)
add('witness raiment',0,'other robe poet')
add('exchange',0,'skiff woman lute chair other robe poet')
add('residence',9,'cottage bamboo robe poet')
def shift(t,name):''')
edit('stage.py',"if name=='listener':","if name in ('listener','witness','raiment'):")
edit('stage.py','    pelvis=base+A','''    faceYaw=yaw-.24+.17*cos(.73*t)
    if t>=235.5:
        faceYaw,nod,pitch=witness.keys(t)
        yaw=2.59+.032*sin(t*.77)
    pelvis=base+A''')
edit('stage.py','transform(turn(yaw-.24+.17*cos(.73*t))@tilt(nod)','transform(turn(faceYaw)@tilt(nod)')
edit('stage.py','    if name==\'wet\' and t<310.58:', '''    if name=='raiment':
        from performance import transform
        for i,start in enumerate([309.91,311.56,312.45]):
            dt=(t-start)/.47
            if 0<=dt<=1.:
                bone=listener(t,shift(t,name),False)[1]
                mark=bone@A([.138+.004*dt,.526-.161*dt*dt,-.029-.009*i,1.])
                items.append(stream([mark[:3]],.0044,0))
    if name=='wet' and t<310.58:''')
edit('film.py','pendants,recital,remember','pendants,recital,remember,witness')
edit('film.py',"if name=='actor' else","if name in ('actor','poet') else")
edit('film.py',"read('skin.glsl')","read('skin.glsl')+'\\n'+read('witness.glsl')")
edit('film.py',"        if 'host' in objects:", """        if 'host' in objects or 'poet' in objects:
            self.model['witnessEyes']=witness.eyes(t)""")
edit('shaders/open_model.vert','// ACTING','uniform vec4 witnessEyes;\n// ACTING')
edit('shaders/aboard.glsl','if(mat>=700){','''if(mat>=720){
        mat4 b=joints[2];
        if(mat==720){
            float span=articulation.x-articulation.y;
            float amount=mix(witnessEyes.z,1.,witnessEyes.w);
            float mask=exp(-pow(abs(p.y-.145)/.011,2.))*exp(-pow(abs(abs(p.z)-.030)/.015,4.))*smoothstep(.04,.053,p.x);
            p.y-=clamp(p.y-articulation.y,0.,span)*amount*mask;
            p.x+=.002*amount*mask;
            if(p.y<.032){float r=length(p.xz);p.xz*=min(1.,.046/max(.00001,r));}
        }
        p.y+=.014;
        p=(b*vec4(p,1.)).xyz;
        surface=mat3(b)*surface;
    }else if(mat>=700){''')
edit('shaders/timber.glsl','if(mat>=700)col','if(mat>=720)col=poetSkin(mat,N,V);else if(mat>=700)col')
edit('shaders/open_model.frag','    // TIMBER', '''    if(mat==121 && tm>=304.63){
        vec2 pos=local.zy;
        float cloth=fb(pos*167.);
        vec3 dye=vec3(.099,.322,.503)+vec3(.081)*cloth;
        float fiber=.017*cos((pos.y+pos.x)*3941.)*.019;
        float wet=0.;
        for(int i=0;i<3;i++){
            float start=i==0?310.38:(i==1?312.03:312.92);
            float spread=.040*sqrt(clamp((tm-start)/2.,0.,1.));
            vec2 q=pos-vec2(-.029-.009*float(i),.365-.009*float(i));
            q.y+=spread*.59;
            float d=length(q*vec2(1.03,.66))+.008*(cloth-.23);
            wet=max(wet,1.-smoothstep(spread-.002,spread+.002,d));
        }
        col=(dye+fiber)*(.55+.53*max(0.,dot(N,normalize(vec3(-.66,.54,.41)))))*(1.-.70*wet)+rim*moonlight*.14;
    }
    // TIMBER''')
edit('shaders/world.glsl','(tm>=281.6 && tm<=304.66)','(tm>=235.6 && tm<=243.6)||(tm>=281.6 && tm<=318.46)')
cut('story.py',"S(235.62","S(243.68","""S(235.62,'witness',C(-.055,1.842,1.46,-29,3),C(-.068,1.932,1.05,-44,3),C(-.109,1.915,.79,-33,2))
S(240.41,'exchange',C(1.29,1.47,6.37,-18,2,0,.82),C(1.40,1.52,5.90,-9,1,0,1.13))
""")
edit('story.py',"'hut'","'residence'")
edit('story.py',"S(266.77,'perform'","S(266.77,'attend'")
edit('story.py',"S(270.27,'listeners'","S(270.27,'exchange'")
cut('story.py','S(281.73','S(320.78',"""S(281.73,'reply',C(.04,1.39,2.98,-24,4),face(1.02,5,1,.068,1.769),face(.71,-9,1,.079,1.775))
S(286.16,'encore',C(.07,1.42,2.38,-19,0),C(.127,1.17,1.69,10,3))
S(287.76,'quick',fingers(.59,29,26),fingers(.43,-27,5))
S(290.37,'quick',C(.279,1.25,.57,15,2,17,.22,.022),C(.145,1.055,.81,-26,2,-16,.218,.024))
S(294.07,'lament',face(.78,-7,2,.072,1.347),allbody(2.16,17,0))
S(297.60,'exchange',C(2.43,1.72,3.37,-46,3,0,2.16),C(2.48,1.926,1.64,-22,1,0,2.23))
S(301.46,'compassion',face(.73,-4,1,.065,1.361),face(.94,3,2,.08,1.329))
S(304.63,'witness',C(-.088,1.82,1.98,-31),C(-.074,1.926,.92,-44,3),C(-.116,1.901,.66,-20,2))
S(309.73,'raiment',C(-.151,1.755,.54,-39,4,z=.091),C(-.156,1.646,.40,-30,10,z=.099),C(-.154,1.643,.59,-53,3,z=.097))
S(313.45,'witness',C(-.10,1.70,1.08,-39,9),C(-.082,1.91,1.06,-25,1))
S(315.61,'exchange',C(1.30,1.47,5.84,-19,3,0,.96),river(.71,1.28,12.7,6,5))
""")
edit('remember.py',"if scene=='attend':stand=0.","if scene=='attend':stand=0.\n        elif scene=='reply':stand*=step(281.33,282.86,t)")
edit('anatomy.py','275.86<t<286.51','275.86<t<287.54')
