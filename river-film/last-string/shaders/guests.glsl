if(role==5 || role==6){
    if(mat==700){
        vec3 skin=texture(guestSkin,dye.xy).rgb;
        // The warm silk lamps are broad, with a reflected cool fill.
        float y=local.y,x=local.x,z=abs(local.z);
        vec3 fill=normalize(vec3(.57,.28,-.75));
        vec3 key=normalize(vec3(-.86,.54,.47));
        float base=smoothstep(-.69,.96,dot(key,N));
        vec3 diffuse=vec3(.354,.336,.35)+vec3(.66,.589,.514)*base;
        diffuse+=vec3(.169,.207,.267)*pow(max(dot(N,fill),0.),1.87);
        skin=mix(skin,vec3(.921,.742,.639),.356);
        float front=smoothstep(.001,.048,x);
        // Tapered individual brows and a narrow dark edge at the upper eyelid.
        float u=(z-.012)/.036;
        float yy=.1567+.0027*sin(clamp(u,0.,1.)*2.2)+.0017*u;
        if(role==6)yy+=.0034*u;
        float brow=bell2((y-yy)/mix(.00319,.00123,clamp(u,0.,1.)))*smoothstep(-.10,.11,u)*(1.-smoothstep(.84,1.12,u));
        float lid=bell2((y-rimGuide.x-.00014)/.00072)*bell2((z-.030)/.012);
        float crease=bell2((y-rimGuide.x-.0041)/.0016)*bell2((z-.032)/.011);
        float bristles=.88+.12*cos((local.z+.436*y)*3607.);
        skin=mix(skin,vec3(.12,.074,.05),front*min(1.,1.18*brow*bristles+.91*lid+.23*crease));
        float blush=bell2((y-.124)/.012)*bell2((z-.044)/.022);
        skin=mix(skin,vec3(.87,.495,.401),.21*blush*front);
        // The native lip pigmentation is retained from the diffuse material.
        float lip=bell2((y-.084)/.0055)*(1.-smoothstep(.010,.025,z))*front;
        skin=mix(skin,vec3(.67,.351,.31),.24*lip);
        if(role==5)skin*=1.-.66*bell2((local.z+.037)/.00093)*bell2((y-.130)/.00088)*front;
        col=skin*diffuse+vec3(.151,.115,.089)*pow(max(0.,dot(normalize(V+key),N)),29.);
        col+=.18*vec3(.67,.74,.96)*rim;
        // Fine tonal hairline: dark over the ears and down the nape.
        float line=.094+.101*smoothstep(-.086,.039,x)-.006*bell2(z/.016)-.022*bell2((x-.014)/.010);
        col=mix(col,vec3(.055,.053,.058)+.032*base+.018*sin(local.z*2704.+local.y*216.),smoothstep(line-.004,line+.002,y));
    }
    if(mat==160||mat==163||mat==164||mat==340){
        // Dark layered lapels on the open outer robe.
        if(mat==160){
            float cut=local.y-.265-1.63*abs(local.z);
            if(cut>.0)col=mix(col,vec3(.78,.683,.539),.51);
            if(cut>-.023&&cut<.018)col=mix(col,costume*.49,.91);
            col+=vec3(.331,.227,.105)*exp(-abs(cut+.019)*831.);
        }
        if(role==6)col+=vec3(.351,.213,.062)*pow(.5+.5*cos(local.y*118.+sin(local.z*134.)*3.),23.)*.18;
    }
}
if(stage==18.){
    if(role==5||role==6)col*=mix(1.02,.51,smoothstep(1.3,4.63,length(world.xz)));
    if(role==8 && world.x<-3.26)col*=1.22;
    if(mat==700&&role==2) col+=vec3(.026,.009,.005);
    if(mat==233)col*=.82;
}
if(stage>=20.){
    if(stage>=21.&&role==2&&mat==700){
        float z=abs(local.z);
        float mark=bell2((local.y-.136+.08*z)/.0017)*bell2((z-.030)/.014);
        col*=1.-.13*mark;
        col=mix(col,vec3(.79,.692,.626)*(.70+.26*max(N.x,0.)),.19);
    }
    if(stage==21.){
        col*=vec3(.74,.76,.82);
        if(mat==167 && role==2)discard;
        if(mat==700)col+=vec3(.141,.094,.061)*max(.0,N.x);
    }
    if(stage==22.){
        if(mat==391){
            float edge=exp(-pow((local.x+.79)/1.56,2.));
            float y=smoothstep(.71,1.91,world.y);
            col=mix(vec3(.411,.383,.383),vec3(1.,.831,.54),edge)*(.82+.22*y);
            col*=.94+.072*noise(world.xy*226.);
            col+=.051*noise(world.xy*7.12);
            vec2 q=world.xy-vec2(-.54+(tm-190.39)*2.37,.18+.031*cos(tm*8.91));
            vec2 st=(q/.753+vec2(1.86,.19))/vec2(3.52,2.72);
            float shadow=texture(shopSigns,clamp(st,.001,.999)).r;
            col*=mix(vec3(1.),vec3(.62,.63,.73),shadow);
        }else if(mat==392){
            if(world.y<.788)discard;
            col=vec3(.587,.512,.445)+vec3(.027)*fb(world.xy*92.);
        }else{
            col*=vec3(.57,.58,.669);
            col+=vec3(.48,.318,.158)*pow(max(dot(N,normalize(vec3(-.69,.47,-.81))),0.),2.);
            if(mat==167&&role==2)discard;
        }
    }
}

if(mat==394){
    float light=.57+.33*abs(dot(N,normalize(vec3(.41,.69,.46))));
    vec2 q=vec2(local.x+local.z,local.y)*31.;
    vec2 t=fract(q)-.5;
    float flower=exp(-abs(length(t)-.22-.06*cos(5.*atan(t.y,t.x)))*39.);
    col=vec3(.834,.397,.327)*light+vec3(.54,.39,.15)*flower*.61;
}
