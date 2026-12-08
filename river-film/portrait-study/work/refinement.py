from pathlib import Path
exec(Path('work/lighting.py').read_text('utf8').split("edit('stage.py'")[0])
edit('shaders/skin.glsl','if(texture(lashMap,dye.xy).a<.29)discard;','discard;')
edit('shaders/skin.glsl','.43*blush+.62*rouge+.27*hollow','.24*blush+.39*rouge+.09*hollow')
edit('shaders/skin.glsl','.157+.0073*sin(clamp(u,0.,1.)*2.28)-.0015*u','.159+.0028*sin(clamp(u,0.,1.)*3.11)-.0009*u')
edit('shaders/skin.glsl','float wing=','''float linerY=.1455+.0042*max(0.,1.-pow((z-.031)/.015,2.))+.13*(z-.029);
            float liner=bell2((y-linerY)/.00145)*bell2((z-.038)/.011);
            skin=mix(skin,vec3(.163,.056,.043),.78*liner*front);
            float wing=''')
edit('shaders/skin.glsl','vec3(.77,.107,.197),lip*.86','vec3(.73,.182,.238),lip*.71')
edit('shaders/skin.glsl','float top=.0915','float top=.0947')
edit('shaders/skin.glsl','front*smoothstep(.17,.48,petal)','front*.78*smoothstep(.32,.59,petal)')
edit('shaders/skin.glsl','vec3(.295,.256,.301)+vec3(.852,.750,.675)','vec3(.366,.338,.359)+vec3(.681,.649,.569)')
edit('shaders/skin.glsl','vec3(.25,.148,.083)*thread','vec3(.16,.111,.084)*thread')
edit('shaders/skin.glsl','    return color;\n}', '''    color+=vec3(.67,.65,.83)*side*pow(fres,.62)*(.4+.60*thread);
    return color;
}''')
edit('coiffure.py','root=np.array([-.030,.224,.073])','root=np.array([.012,.215,.084])')
edit('coiffure.py','(.066-.044*u,.206+.056*u,s*.021-.015)','(.072-.050*u,.201+.060*u,s*.021-.009)')
edit('coiffure.py','(.057-.035*u,.178+.055*u,s*(.060+.009*u))','(.056-.039*u,.181+.058*u-.011*s+.007*sin(i*1.3),s*(.060+.009*u))')
edit('coiffure.py','(.026-.033*u,.042,.058*s),(.009-.057*u,.004-u*.061,.064*s)','(.026-.033*u,.042,.071*s),(-.008-.058*u,-.032-u*.069,.099*s)')
edit('coiffure.py','        for i in range(14):', '''        for i in range(9):
            u=i/8
            # Sweep free of the forehead before curving inward at the cheek.
            path=[(.071,.215,-.017),(.080,.187+u*.018,s*.008-.009),
                  (.078+.005*cos(i),.165+.027*u,s*(.030+.008*u)),
                  (.060,.142+.035*u,s*(.054+.014*u)),(.020,.078+u*.084,s*(.065+.032*u))]
            lock(m,path,.00045+.0012*u,.00035,[0,1,0],u)
        for i in range(14):''')
edit('shaders/motion.glsl','float u=1.-smoothstep(-.18,.155,p.y);','float u=1.-smoothstep(-.11,.157,p.y);')
edit('shaders/motion.glsl','p.z+=u*(.023*sin(tm*2.35+p.y*11.)+.021);','p.z+=u*(.043*sin(tm*2.35+p.y*11.)+.033);')
edit('player.py','    return m\ndef lute()', '''    # A soft white silk wrap draped over the two upper arms.
    from scipy.interpolate import CubicSpline
    for s in (-1,1):
        keys=[(.129,.28,s*.079),(.107,.397,s*.099),(.036,.46,s*.115),(-.034,.48,s*.121),
              (-.125,.414,s*.153),(-.209,.338,s*.186),(-.355,.391,s*.253),(-.582,.255,s*.39),(-.793,.18,s*.49)]
        curve=CubicSpline(np.linspace(0.,1.,len(keys)),keys)
        for left,right,col in [(-1.,.90,(.87,.669,.591)),(.90,1.,(.89,.52,.19))]:
            m.grid([[curve(u)+[.004*cos(v*10.+u*12.),v*.034*cos(u*7.),s*v*.032*sin(.83+u*7.)] for v in np.linspace(left,right,9)] for u in np.linspace(0,1,38)],col,162)
    return m
def lute()''')
edit('shaders/open_model.frag','if(cut>.041)silk=vec3(.831,.593,.463);','if(cut>.041)silk=vec3(.845,.705,.647);')
edit('shaders/world.glsl','    result=vec4(col,d);','''    if(stage==0. && tm>=40.62 && tm<67.87){
        // A few anchored boats, visible across the water as distant pinpricks of fire.
        float az=atan(ray.x,-ray.z);
        float sector=floor(az*7.);
        float rnd=fract(sin(sector*184.2)*1723.39);
        float sx=(sector+.30+.41*rnd)/7.;
        float y=-.045-.028*rnd;
        for(int n=0;n<2;n++){
            vec2 d=vec2(az-sx-.021*float(n),ray.y-y);
            float lamp=(.34+1.1*rnd)*(n==0?1.:.29);
            float rr=dot(d,d);
            float fire=exp(-rr/.000027)*4.3+.28*exp(-rr/.00035);
            vec2 drop=vec2(d.x+.0025*sin(d.y*472.+tm),d.y+.040);
            fire+=exp(-drop.x*drop.x/.000083-abs(drop.y)*25.)*.42*(.4+.6*sin(d.y*1073.-tm*2.));
            col+=vec3(1.,.57,.197)*fire*lamp;
        }
    }
    result=vec4(col,d);''')
# Hold a three-quarter profile while the gaze travels into the light.
edit('phrasing.py','50.33,1.13,-.014,.81,-.04','50.33,1.13,-.014,.72,.015')
edit('phrasing.py','51.10,1.11,.012,.74,-.02','51.10,1.11,.012,.41,.035')
edit('story.py','face(.66,3,2,.133,1.373),face(.73,-7,1,.181,1.37)','face(.57,-3,2,.124,1.374),face(.72,-9,1,.174,1.38)')
