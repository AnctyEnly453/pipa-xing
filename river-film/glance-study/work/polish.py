exec(open('work/direct.py',encoding='utf8').read().split("edit('phrasing.py'")[0])
edit('glance.py','[51.06,1.27,.28],[51.26,1.35,.45],[51.56,1.44,.58]','[51.06,1.035,.30],[51.26,1.11,.53],[51.56,1.20,.63]')
edit('glance.py','[52.70,1.46,.64]','[52.70,1.275,.65]')
edit('glance.py','[57.65,1.25,.44],[57.90,1.41,.67]','[57.65,1.18,.44],[57.90,1.25,.67]')
edit('shaders/mimic.glsl','-.22*press*(y-.088)','-.42*press*(y-.088)')
edit('shaders/mimic.glsl','p.y+=.0033*inner','p.y+=.00285*inner')
edit('shaders/aboard.glsl','                p=express(p,articulation.xy);','''                vec3 base=express(p,articulation.xy);
                if(mat==700 && p.x>.018 && p.y<.115){
                    vec3 ex=vec3(1.,0.,0.);
                    vec3 dy=(express(p+vec3(0,.0002,0),articulation.xy)-base)/.0002;
                    vec3 dz=(express(p+vec3(0,0,.0002),articulation.xy)-base)/.0002;
                    surface=normalize(mat3(cross(dy,dz),cross(dz,ex),cross(ex,dy))*surface);
                }
                p=base;''')
