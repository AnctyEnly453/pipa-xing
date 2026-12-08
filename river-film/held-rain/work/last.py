exec(open('work/install.py',encoding='utf8').read().split("edit('film.py'")[0])
f=Path('shaders/maple.vert')
text=f.read_text('utf8')
start=text.index('        float peak=')
stop=text.index('        if(age<=')
func=text[start:stop]
func=func[:func.index('        p=(mat==')]
func=func.replace('p.y','up').replace('.0059+.0101*peak+.00196','.0065+.0082*peak+.00196').replace('.008*(1.','.009*(1.')
shape='vec3 rimshape(float a,float up,float age){\n'+func+'return vec3(cos(a)*rad+.0029*up*up,h*up-.00021,sin(a)*rad);\n}\n'
edit('shaders/open_model.vert','// MIMIC',shape+'// MIMIC')
edit('shaders/maple.vert',text[start:stop],'''        float u=p.y;
        vec3 d=rimshape(a,u,age);
        surface=normalize(cross(rimshape(a+.001,u,age)-rimshape(a-.001,u,age),rimshape(a,u+.001,age)-rimshape(a,u-.001,age)));
        p=(mat==373?impactOne:impactTwo)+d*s;
''')
edit('shaders/maple.frag','vec3 n=normalize(cross(dFdx(world),dFdy(world)));','vec3 n=N;')
edit('shaders/maple.frag','env(R)*(.30+.23*edge)+through*.64','env(R)*(.48+.23*edge)+through*.53')
edit('maple.py','2*pi,146','2*pi,242')
edit('shaders/post.glsl','if(near<.001 && base.a>.9)radius=.060;', 'if(near<.001 && base.a>.9)radius=.060*(1.-smoothstep(8.49,8.68,clockTime)*(1.-step(9.,clockTime)));')
