exec(open('work/install.py',encoding='utf8').read().split("edit('film.py'")[0])
edit('embrace.py','[.15,.94,1.34,1.50,1.46]','[.12,.56,.72,.89,.96]')
edit('embrace.py','-.69*play','-.42*play')
edit('embrace.py','moving[2]-=.141*play*size','moving[2]-=.24*play*size')
edit('take.py','C(-.023,-.093,.51,-31,16,6),C(.009,-.101,.35,-16,9,23),C(-.014,-.126,.33,12,0,43)','C(-.023,-.093,.54,19,16,6),C(-.011,-.108,.38,51,6,19),C(-.022,-.121,.43,35,-3,31)')
edit('shaders/maple.frag','vec3 n=normalize(surface);','vec3 n=N;')
edit('film.py',"        if name in ('dew','follow'):", "        if name in ('dew','follow','pool'):")
edit('film.py',"            self.cast(objects,t)\n            self.model['flipY']=1.","            self.cast([obj for obj in objects if obj not in ('crown','tip','drop')],t)\n            self.model['flipY']=1.\n            if macro:self.ref.color_attachments[0].build_mipmaps()")
edit('shaders/world.glsl','n+=vec2(.007,.011)','n+=vec2(.005,.023)')
edit('shaders/world.glsl','        col=mix(col,ref.rgb', '''        if(near<.001){
            vec2 st=uv+n*vec2(.64,2.7);
            ref=textureLod(reflection,clamp(st,vec2(.01),vec2(.99)),4.3);
            ref.a*=.60;
        }
        col=mix(col,ref.rgb''')
edit('shaders/maple.frag','col=env(R)*.86+vec3(.073,.135,.197)+vec3(.81,.92,1.)*edge;', '''vec3 bend=refract(-V,n,.752);
        vec2 st=vec2(.49,.48)+vec2(bend.x*.61,bend.y*.85);
        vec3 through=texture(windowTex,clamp(st,.001,.999)).rgb;
        col=env(R)*(.30+.23*edge)+through*.64+vec3(.016,.024,.053)+vec3(.89,.95,1.)*edge;
        col+=vec3(.93,.95,1.)*pow(max(0.,dot(R,normalize(vec3(-.27,.23,-.72)))),21.);''')
edit('shaders/maple.vert','(a*10.+.77*sin(4.*a)),3.5','(a*10.+1.31*sin(4.*a)+.83*cos(a)),2.6')
edit('shaders/maple.vert','(.0093+.0089*peak+.0023*cos(3.*a))','(.0059+.0101*peak+.00196*cos(3.*a))')
edit('shaders/maple.vert','p.x*rad,h*p.y-.00021,p.z*rad','p.x*rad+.0029*p.y*p.y,h*p.y-.00021,p.z*rad')
edit('maple.py','[.00025,-.0058','[.00005,-.0056')
edit('maple.py','        m.grid([[line','''        for j,u in enumerate([.293,.481,.62,.737,.851,.899]):
            v=.43*np.cos(j+i*2)
            site=line(u,v)
            r=(.00038+.00081*(.51+.49*np.sin(j*16+i))) * (1.-.44*u)
            m.ellipsoid(site+[0,0,r*.44],(r,r*.86,r*.815),(.5,.7,.8),375,7)
        m.grid([[line''')
edit('shaders/maple.vert','if(mat==370 || mat==372)','if(mat==370 || mat==372||mat==375)')
edit('shaders/maple.frag','    if(mat==371)','''    if(mat==375){
        vec3 R=reflect(-V,N);
        col=vec3(.362,.101,.037)+env(R)*.45+vec3(.96)*pow(max(dot(R,normalize(vec3(-.3,.50,.08))),0.),10.);
    }
    if(mat==371)''')
edit('shaders/maple.frag','(.55+.62*strength)','(.41+.50*strength)')
edit('shaders/post.glsl','if(radius*size.y>.63){', 'if(near<.001 && base.a>.9)radius=.060;\n    if(radius*size.y>.63){')
edit('maple.py','scatter=rng.random((44,4))','''scatter=rng.random((62,4))
streaks=rng.random((1090,5))
def rain(t):
    g=streaks
    # Always outside the cabin, on its far side.
    x=np.mod(g[:,0]*9.-t*.76,9.)-4.5
    y=np.mod(g[:,1]*4.-t*(2.53+g[:,4]),4.)
    z=-1.9-g[:,2]*4.5
    return np.column_stack([x,y,z,.021+g[:,3]*.034,np.full(len(g),3.),g[:,3]])''')
edit('film.py','        if dust is not None:self.drops(dust)','''        if dust is not None:self.drops(dust)
        if not macro:
            ctx.enable(gl.BLEND)
            ctx.blend_func=(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ZERO,gl.ONE)
            self.raw.depth_mask=False
            self.drops(maple.rain(s))
            self.raw.depth_mask=True
            ctx.disable(gl.BLEND)''')
