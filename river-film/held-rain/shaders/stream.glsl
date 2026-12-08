// Refracted stream under a growing rim of ice. Camera coordinates are in metres.
vec3 facet(vec2 p){
    vec2 id=floor(p);
    float f=9.,g=9.,tint=0.;
    for(int i=-1;i<=1;i++) for(int j=-1;j<=1;j++){
        vec2 c=id+vec2(i,j);
        vec3 seed=textureLod(grit,(c+.5)/256.,0.).rgb;
        vec2 delta=p-(c+.14+.72*seed.xy);
        float d=length(delta);
        if(d<f)tint=seed.z;
        g=min(g,max(f,d));f=min(f,d);
    }
    return vec3(f,g-f,tint);
}
vec3 winter(vec3 ray,vec3 pt){
    vec2 p=pt.xz;
    float form=smoothstep(92.28,96.42,tm);
    float flow=(tm-92.)*.54;
    vec2 q=p*vec2(4.1,10.)+vec2(-flow*4.5,0.);
    float h=noise(q)+.28*noise(q*3.52+flow);
    float channel=abs(p.y-.17*sin(p.x*3.3+.4)-.047*sin(p.x*7.9));
    float distanceToIce=channel-.62+.61*form+(fb(p*8.65)-.5)*.30;
    float ice=smoothstep(-.008,.013,distanceToIce);
    vec2 distortion=.025*(1.-ice*.84)*vec2(cos(h*8.),sin(h*6.));
    vec3 stones=facet((p+distortion)*8.52);
    vec3 bed=mix(vec3(.061,.089,.126),vec3(.24,.228,.205),stones.z*stones.z);
    bed*=.29+.75*exp(-stones.x*stones.x*3.55);
    float streak=noise(vec2(p.x*9.-flow*14.,p.y*75.+h*4.7));
    float shine=pow(max(0.,1.-abs(streak-.54)*2.3),12.);
    vec3 sky=env(reflect(ray,normalize(vec3(.10*sin(h*6.),1.,.16*cos(h*6.)))));
    vec3 col=bed+.31*sky+vec3(.58,.76,1.)*(.65*shine*pow(h,3.));
    vec2 shard=p*3.37+(fb(p*9.)-.46)*.19;
    vec3 tile=facet(shard);
    float crack=exp(-tile.y*96.);
    float frost=fb(p*61.)*fb(p*5.8+.3)*1.44;
    vec3 frozen=bed*.44+.20*sky+vec3(.36,.59,.76)*(.34+.31*tile.z+frost);
    frozen+=vec3(.63,.86,1.)*crack*(.44+.43*noise(p*44.));
    vec3 air=facet((p+distortion*.18+vec2(-flow*(1.-form*.64),0.))*37.);
    frozen+=.41*step(.76,air.z)*exp(-abs(air.x-.13)*40.);
    col=mix(col,frozen,ice);
    col+=vec3(.82,.93,1.)*exp(-abs(distanceToIce)*68.)*(.28+frost);
    return col;
}
