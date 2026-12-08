if(mat==370 || mat==372){
        vec2 q=(local.xy-vec2(-1.42,.214))*100.;
        float patches=fb(q*1.19+.14*noise(q*9.));
        float cells=noise(q*51.);
        vec3 vermilion=mix(vec3(.37,.028,.026),vec3(.981,.337,.061),smoothstep(.14,.82,patches+.11*cells));
        float strength=smoothstep(-.49,.75,dot(N,normalize(vec3(.27,.38,.73))));
        col=vermilion*(.41+.50*strength)+vec3(.712,.362,.115)*pow(max(0.,dot(N,normalize(vec3(-.31,.43,1.)))),61.)*.41;
        if(mat==372)col=dye*(.48+.37*strength);
    }
    if(mat==375){
        vec3 R=reflect(-V,N);
        col=vec3(.362,.101,.037)+env(R)*.45+vec3(.96)*pow(max(dot(R,normalize(vec3(-.3,.50,.08))),0.),10.);
    }
    if(mat==371){
        vec3 n=N;
        vec2 p=vec2(dot(n,rightward),dot(n,upward));
        float r=length(p);
        float fill=smoothstep(8.35,8.682,clockTime)*(1.-step(10.,clockTime));
        vec2 portal=vec2(.502,.516)+p*(.42+.15*r*r)*vec2(.94,1.73);
        portal=mix(portal,gl_FragCoord.xy/size,fill);
        vec3 cabin=texture(windowTex,clamp(portal,.002,.998)).rgb;
        vec3 water=cabin*(.90+.06*r);
        vec3 reflection=env(reflect(-V,n));
        float edge=pow(1.-max(0.,dot(V,n)),2.2);
        float strip=exp(-pow((r-.925)/.055,2.));
        water+=reflection*edge*.59+vec3(.61,.79,1.)*strip*(.37+.38*p.y);
        float spark=exp(-pow((r-.82)/.034,2.))*smoothstep(.71,1.07,p.y-p.x*.81);
        water+=vec3(1.25,1.32,1.52)*spark;
        water+=vec3(.83,.5,.107)*exp(-length(p-vec2(.526,-.69))*34.);
        col=mix(water,cabin,fill);
    }
    if(mat==373||mat==374){
        vec3 n=N;
        vec3 R=reflect(-V,n);
        float edge=pow(1.-abs(dot(V,n)),2.8);
        vec3 bend=refract(-V,n,.752);
        vec2 st=vec2(.49,.48)+vec2(bend.x*.61,bend.y*.85);
        vec3 through=texture(windowTex,clamp(st,.001,.999)).rgb;
        col=env(R)*(.48+.23*edge)+through*.53+vec3(.016,.024,.053)+vec3(.89,.95,1.)*edge;
        col+=vec3(.93,.95,1.)*pow(max(0.,dot(R,normalize(vec3(-.27,.23,-.72)))),21.);
        col+=vec3(.69,.327,.052)*pow(max(0.,dot(R,normalize(vec3(.49,.3,-.65)))),22.);
    }
