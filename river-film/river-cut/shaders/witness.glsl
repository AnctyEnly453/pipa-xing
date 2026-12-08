uniform vec4 witnessEyes;
vec3 poetSkin(int kind,vec3 N,vec3 V){
    float z=abs(local.z),y=local.y;
    vec3 lamp=normalize(vec3(-.76,.31,.30));
    vec3 cold=normalize(vec3(.85,.28,-.71));
    float side=max(0.,dot(N,cold)),key=smoothstep(-.4,.96,dot(N,lamp));
    if(kind==721){
        vec2 p=vec2(local.z-.02935*sign(local.z),y-.145);
        float iris=1.-smoothstep(.0058,.0066,length(p-witnessEyes.xy));
        return mix(vec3(.541,.422,.361),vec3(.097,.060,.042),iris)+vec3(.93,.74,.528)*exp(-dot(p,p)/.00000079);
    }
    vec3 skin=mix(texture(skinMap,dye.xy).rgb,vec3(.81,.642,.523),.42);
    float front=smoothstep(.016,.052,local.x);
    float u=clamp((z-.012)/.046,0.,1.);
    float angle=.157+.005*sin(u*2.73)+.003*exp(-pow((tm-307.)/2.,2.))*(1.-u);
    float brow=bell2((y-angle)/(.0039-.0027*u))*smoothstep(.009,.016,z)*(1.-smoothstep(.041,.057,z));
    float dark=bell2((y-.093+z*.30)/.0046)*(1.-smoothstep(.019,.031,z));
    float beard=smoothstep(.084,.056,y)*(1.-smoothstep(.012,.033,z));
    float whiskers=.83+.17*sin(z*3417.+sin(y*338.)*2.);
    float lid=bell2((y-rimGuide.x)/.00076)*bell2((z-.031)/.01);
    skin=mix(skin,vec3(.081,.057,.050),clamp(1.1*brow+.89*(beard+dark)*whiskers+.74*lid,0.,1.)*front);
    float hairline=.204-.076*pow(clamp(z/.076,0.,1.),3.);
    if(y>hairline)skin=vec3(.078,.059,.053);
    vec3 col=skin*(vec3(.26,.262,.322)+vec3(.71,.56,.449)*key)+vec3(.41,.61,.839)*pow(side,2.3)*.55;
    if(tm>305.){
        float h=.139-.095*smoothstep(306.23,309.70,tm);
        float line=-.038+.010*smoothstep(.10,.043,y);
        float water=bell2((local.z-line)/.00079)*smoothstep(h-.002,h+.006,y)*(1.-smoothstep(.132,.14,y));
        col+=vec3(.537,.691,.935)*water*.21;
        col+=vec3(.89,.94,1.)*bell2((local.z-line)/.00092)*bell2((y-h)/.0016);
    }
    return col;
}
