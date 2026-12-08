exec(open('work/arrange.py',encoding='utf8').read().split("edit('embrace.py'")[0])
edit('drumming.py','from voices import','from models import Mesh\nfrom voices import')
edit('drumming.py','g=rng.random((5500,6))','g=rng.random((11900,6))')
edit('drumming.py','1.2<event.t<5.0','3.01<event.t<5.0')
edit('drumming.py','+.010,1.62','+.014,1.62')
edit('drumming.py','    center=-.75+1.27*np.clip((event.t-2.45)/2.65,0.,1.)\n    for j in range(5):\n        x=center+rng.uniform(-.19,.19) if j==0 else center+rng.uniform(-.85,.85)','''    u=np.clip((event.t-3.17)/1.948,0.,1.)
    u=u*u*(3.-2*u)
    center=(-.752+1.38*u)*.82
    for j in range(10):
        x=center+rng.uniform(-.13,.13) if j==0 else center+rng.uniform(-.57,.57)''')
edit('drumming.py','width=(1. if j==0 else rng.uniform(.33,.76))*event.strength','width=(1. if j==0 else rng.uniform(.30,.72))*(.41+.59*event.strength)')
edit('drumming.py','params[:,0]*.86+.27','params[:,0]*.71+.21')
edit('drumming.py','.00065+.0018*p[3]**3)*scale,0.','.00048+.0012*p[3]**3)*scale,13.')
edit('drumming.py','360+4600*amount','360+11200*amount')
edit('drumming.py','1.425+.56*pts[:,2]','1.397+.301*pts[:,2]')
edit('drumming.py','.012+.014*pts[:,3]','.009+.008*pts[:,3]')
edit('drumming.py','def drops(s,absolute):','''def crowns():
    m=Mesh()
    for stamp,x,w,data in wet:
        y,z=rail(x)
        m.grid([[(np.cos(q),h,np.sin(q)) for q in np.linspace(0,2*np.pi,57)] for h in [0.,.5,1.]],(x,stamp,w),380)
    return m
def drops(s,absolute):''')
edit('take.py','import story,stage,maple,embrace','import story,stage,maple,embrace,drumming')
edit('take.py','stage.registry.update(tip','stage.registry.update(beads=drumming.crowns,tip')
edit('take.py',"stage.add('pool'", "stage.add('rainRail',0,stage.singer+' beads')\nstage.add('pool'")
edit('take.py','-1.19+1.89*u,.393+.018*sin(1.39*t)+.10*u,2.207-.108*u','-.752+1.38*u,.410+.018*sin(1.39*t)-.016*u,1.97+.123*u')
edit('take.py','.93+.21*u','.94+.023*u')
edit('take.py','focal=.275,focus=.73+1.33*u,aperture=.006','focal=.296,focus=.38+.08*u,aperture=.007')
edit('shaders/maple.vert','if(mat==370', '''if(mat==380){
        float dt=clockTime-color.y;
        float x=color.x;
        float q=(x+.55)/5.9;
        vec3 peg=vec3(x,.465+.65*q*q*q*q+.084*q*q*q+.018*sin(tm*1.39),1.62*pow(1.-pow(abs(q),2.5),.59));
        float a=atan(p.z,p.x);
        float age=clamp(dt/.113,0.,1.);
        float crown=sin(age*3.14159)*(.0052+.008*pow(.5+.5*sin(a*7.+cos(a*3.)+color.y),2.));
        float r=(.0026+.011*age)*(.62+.61*p.y*p.y);
        p=peg+vec3(p.x*r,p.y*crown,p.z*r)*(.52+.48*color.z);
        if(dt<0.||dt>.113)p.y=-.12;
    }else if(mat==370''')
edit('shaders/maple.frag','if(mat==370', '''if(mat==380){
        vec3 normal=normalize(cross(dFdx(world),dFdy(world)));
        vec3 reflection=reflect(-V,normal);
        float sheen=pow(max(dot(reflection,normalize(vec3(.49,.28,-.61))),0.),3.);
        col=env(reflection)*.67+vec3(1.33,.881,.451)*(.13+sheen*.76);
        col+=vec3(.68,.82,.97)*pow(1.-abs(dot(normal,V)),2.);
    }
    if(mat==251 && local.z>1.35 && clockTime>3.22 && clockTime<5.12){
        float bead=fb(local.xy*vec2(137.,961.));
        float wet=pow(.5+.5*dot(normalize(vec3(-.27,.91,.08)),N),9.);
        col*=.60;
        col+=vec3(.53,.591,.642)*wet*(.24+bead);
        col+=vec3(.96,.52,.176)*wet*pow(max(0.,.51+.49*cos(local.x*5.9)),6.);
    }
    if(mat==370''')
edit('shaders/particle.frag','    result=vec4(col,depth-rad', '    if(type==13.)col+=vec3(.72,.51,.32);\n    result=vec4(col,depth-rad')
edit('embrace.py','curl+=flex[k]','curl+=flex[k]\n                if k==0:curl-=.14+.113*quiet')
edit('embrace.py','.024+.012*abs(sweep)','.027+.010*abs(sweep)')
edit('take.py','C(.019,-.142,.251,72','C(.019,-.142,.244,62')
