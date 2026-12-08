if(mat>=400 && mat<=411){
    surface=norm;
    p=pos;
    if(mat==400){
        float a=pos.x,v=pos.y;
        float hem=.49*v*v;
        float side=cos(a);
        float reveal=veilUp*smoothstep(-.71,.293,side);
        float f=.013*sin(21.*a+v*4.)+.005*sin(39.*a-4.*v);
        float radius=(.152+.037*v*v)*sin(min(1.,v*2.47)*1.5708)+f*v;
        p=vec3(-.043+cos(a)*(radius-.020*reveal*v),.327-hem*(1.-.844*reveal)+.009*cos(a*11.)*v*v,
          sin(a)*radius*.94);
        p.z+=.015*reveal*sin(a*2.)*v;
        // The lifted front panel slips over the bun, folding toward the back.
        float roll=smoothstep(.934,1.,veilUp);
        p.x-=roll*.207*smoothstep(-.58,.41,side)*smoothstep(.22,.96,v);
        p.y+=smoothstep(.73,.99,veilUp)*.095*smoothstep(-.60,.13,side)*v;
        p.z*=1.-.17*roll*v;
        float settle=smoothstep(195.53,196.62,tm);
        vec3 draped=vec3(-.079-.101*v+.028*cos(a)+.007*sin(11.*a),
            .25-.465*v+.017*cos(a*4.),sin(a)*(.040+.068*v));
        p=mix(p,draped,settle);

    }
    if(mat==402){
        float fill=smoothstep(204.99,206.64,tm);
        p.z+=.146*fill*sin((p.x+2.71)*1.11)+.019*sin(tm*2.18+p.y*7.1);
    }
    if(mat==406)p.x+=-.114*pos.y*sin(7.*tm+pos.y*13.);
    if(stage==25. && (mat==407 ||mat==408||mat==409)){
        if(mat==409)p.y+=.00053*sin(pos.x*117.+.47*sin(tm*3.)+tm*2.);
    }
}
