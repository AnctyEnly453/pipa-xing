from pathlib import Path
exec(Path('studio_setup.py').read_text(encoding='utf8').split("edit('film.py'")[0])
edit('company.py',[
('>=700,.014,.024','>=700,.009,.019'),
(('    a=a[(a[:,0,9]!=162)', '    profile(m,[(-.863'),'''    # Sleeves survive from the river figure. The torso is recut to end in
    # a sloping collar with a closed inner return around the neck root.
    a=a[np.isin(a[:,0,9],[163,164])]
    m.chunks.append(a.reshape(-1,10))
    u=np.linspace(0,2*pi,73)
    torso=[(.214,-.009,.104,.121),(.266,-.008,.114,.126),(.316,-.004,.119,.142),
           (.382,-.012,.121,.154),(.424,-.019,.112,.165),(.452,-.024,.092,.148),
           (.474,-.031,.069,.105),(.488,-.035,.052,.062),(.493,-.036,.046,.052),
           (.489,-.036,.027,.026)]
    rings=[]
    for height,x,rx,rz in torso:
        y=height-.017*np.maximum(0,np.cos(u))**2*min(1,max(0,(height-.427)/.06))
        rings.append(np.column_stack((x+rx*np.cos(u),y,rz*np.sin(u))))
    m.grid(rings,red,160)
'''),
(('    for s in [-1,1]:\n        pts=np.array', '    profile(m,[(.219'), ''),
('profile(m,[(.184,-.02,.091,.084),(.205,-.019,.092,.081)','profile(m,[(.186,-.014,.104,.090),(.205,-.016,.103,.089)'),
(('        keep=(a[:,0,9]==169)', '        if kind==\'pupil\':'),'''        # Keep complete swept locks (including the roots). Cropping by
        # individual triangles left small gaps around both temples.
        hair=a[a[:,0,9]==169].reshape(-1,10).copy()
        high=hair[:,1]>.238
        hair[high,1]=.238+(hair[high,1]-.238)*.43
        low=hair[:,1]<.072
        hair[low,1]=.072+(hair[low,1]-.072)*.37
        hair[low,0]=np.maximum(hair[low,0],-.155)
        m.chunks.append(hair)
'''),
("    face[mask,2]*=zscale","""    y=face[:,1]
    width=1.+(zscale-1.)*np.exp(-((y-.102)/.062)**2)
    face[mask,2]*=width[mask]
    if kind=='aunt':
        face[mask,0]+=.005*np.exp(-((y[mask]-.111)/.021)**2)
    if male:
        face[mask,2]*=1.+.10*np.exp(-((y[mask]-.068)/.026)**2)
        face[mask,0]+=.008*np.exp(-((y[mask]-.121)/.022)**2)
        for s in [-1,1]:
            m.ellipsoid((-.046,.169,s*.059),(.051,.048,.022),ink,169,13)
""")])
edit('film.py',[("read('maple.vert')+'\\n'+read('aboard.glsl')","read('aboard.glsl')"),
("read('timber.glsl')+'\\n'+read('maple.frag')","read('timber.glsl')"),
("read('capital.frag')+'\\n    // TIMBER'","'    // TIMBER\\n'+read('capital.frag')")])
edit('shaders/aboard.glsl',[(('                float r=length(p.xz);\n                float width','                p.x-=.0037'),'''                // At the base of the throat the rotation comes from the chest.
                // Retain the actual anatomical jaw and upper neck as one mesh.
                float neck=1.-smoothstep(.002,.065,p.y);
                neck*=1.-smoothstep(.014,.036,p.x)*smoothstep(.039,.050,p.y);
                mat4 lower=playerBones[0];
                lower[3]=playerBones[0]*vec4(-.021,.481,0.,1.);
                b=b*(1.-neck)+lower*neck;
                float widen=1.-smoothstep(-.005,.044,p.y);
                p.x+=.026*neck;
                vec2 radial=p.xz-vec2(-.018,0.);
                float original=length(radial);
                float bound=.044+.020*widen;
                float keep=mix(original,min(original,bound),neck);
                p.xz=vec2(-.018,0.)+radial*(keep/max(original,.0001));
                p.y-=.022*widen;
''')])
edit('shaders/capital.frag',[
('        col=shade*light+', '''        if(mat==160){
            float cut=local.y-.309-1.78*abs(local.z+.013);
            float fold=local.y-.438+.66*local.z;
            if(cut>0.)shade=mix(costume,vec3(.982,.837,.655),.8);
            if(cut>.026)shade=vec3(.897,.716,.539)+.063*costume;
            if(cut>.026 && abs(fold)<.009)shade=costume*.91;
            if(cut>-.012&&cut<0.)shade=vec3(.944,.553,.214);
            if(local.y>.475)shade=mix(costume,vec3(.982,.86,.708),.72);
        }
        col=shade*light+'''),
('            col+=vec3(.089,.063,.043);','''            col+=vec3(.052,.039,.035);
            if(role==4){
                float brow=bell2((local.y-.159)/.0039)*bell2((abs(local.z)-.029)/.019);
                col=mix(col,vec3(.63,.62,.55),brow*.68);
            }'''),
('float silk=.5+.5*cos(49.*local.x+local.y*7.);','float silk=.5+.5*cos(49.*local.x+local.y*7.);'),
('col=dye*(.67+.29*silk)+vec3(.72,.34,.128)*pow(silk,11.)*.68;', '''col=dye*(.46+.40*silk)+vec3(.69,.38,.19)*pow(silk,8.)*.25;
            vec2 q=fract(local.xy*22.+vec2(.5*floor(local.y*22.),0))-.5;
            col+=vec3(.23,.107,.047)*exp(-abs(length(q)-.19-.05*cos(5.*atan(q.y,q.x)))*52.);'''),
('world.z>3.52)col*=.68','world.z>3.52)col*=.50')])
edit('properties.py',[('length=[.55,.28,.35]','length=[.32,.177,.16]'),
('u*x,-length*v,.035','u*x*(1.-.32*v)-.086*v,-length*v,-.035'),
('(.961,.085,.168),(.99,.336,.194),(.71,.031,.161)','(.904,.109,.18),(.916,.264,.182),(.719,.087,.209)')])
edit('blocking_days.py',[
('pos=mix([-.715,1.34,.057],pos+', 'incoming=-1.64+.996*step(166.4,168.21,t)\n        pos=mix([incoming+.058,1.187,.032],pos+'),
('if j==0 and t>169.71:', 'if j==0:'),
('man.hands[0]=mix(roll','man.hands[1]=mix(roll'),
('range(3 if t>169.73 else 2)','range(3)'),
('[175.91,-.12,1.25,.255]','[175.91,-.235,1.268,.235]'),
('155.76,156.43,157.13,157.477,157.819','155.721,156.357,157.02,157.369,157.712'),
('tint=(.20,.566,.61)','tint=(.20,.566,.61)')])
edit('direction.py',[
("C(.031,.825,.796,-12,0,z=.18)","C(.102,.888,.665,28,4,z=.157)"),
("C(.13,.984,.684,6,6,z=.191)","C(.152,.988,.681,38,5,z=.198)"),
("C(.291,1.465,1.68,-5,2,z=.012)","C(.294,1.491,1.32,-8,2,z=.012)"),
("C(2.21,1.298,1.26,5,3,z=.31)","C(2.21,1.327,1.10,11,3,z=.31)"),
("action in ['trade','call','toast','admire']","action in ['trade','call','toast','admire','audience']"),
("if action=='call':","if action=='audience':p.hands[0]=hand(-.104,.027,.279)\n    if action=='call':"),
("x=-3.95+.719*j+.16*(row%2)","x=-3.95+.719*j+.39*(row%2)+.07*sin(j*14+row)"),
("abs(x+.51)<.48","abs(x+.51)<.69")])
