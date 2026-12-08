if(stage==28.||stage==29.){
    float evening=stage==29.?1.:0.;
    vec3 mist=mix(vec3(.763,.842,.889),vec3(.193,.278,.426),evening);
    float bright=.47+.49*abs(dot(N,normalize(vec3(.842,.502,.179))));
    if(mat==421){
        float grain=noise(vec2(local.x*7.+local.z*27.,local.y*347.+noise(local.yz*11.)));
        col=dye*bright*(.73+.27*grain);
    }
    if(mat==422){
        float field=fb(world.xy*4.9);
        col=dye*(.492+.147*field+.021*noise(local.xy*430.));
        col*=1.-.42*(1.-smoothstep(.31,.72,world.y+.39*field));
    }
    if(mat==423){
        vec2 q=vec2(local.z,local.y);
        float wind=.024*sin(tm*3.78)+.017*sin(tm*1.721);
        col=vec3(.923,.892,.784)*(.89+.072*noise(q*777.));
        float b=0.;
        for(int i=0;i<8;i++){
            float u=float(i);
            vec2 at=q-vec2(-.95+.235*u,-.608+.135*sin(u*17.336));
            float x=at.x+(.14+sin(3.7*u)*.26)*at.y-(at.y+.55)*wind*2.1;
            b+=.26*exp(-abs(x)*79.)*(1.-smoothstep(.035,.065,at.y));
            b+=.35*exp(-pow(x/.024,2.)-pow((at.y-.071)/.145,2.));
        }
        col*=1.-min(.66,b);
    }
    if(mat==424)col=dye*bright+(.085+.06*sin(local.y*7.))*vec3(.81,.822,.634);
    if(mat>=425&&mat<=428)col=dye*(.65+.522*bright);
    if(role>0)col+=vec3(.391,.496,.614)*.28*max(0.,N.x);
    if(evening>.5){
        if(mat==409)col=vec3(.134,.083,.068)+.183*env(reflect(-V,N));
        col*=mix(vec3(.962,.85,.79),vec3(.365,.554,.917),smoothstep(-.14,.71,world.x));
    }
    if(world.x>.756)col=mix(col,mist,1.-exp(-.23*max(0.,world.x-1.17)));
}
