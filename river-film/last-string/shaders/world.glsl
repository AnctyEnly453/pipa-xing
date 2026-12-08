in vec2 uv;
out vec4 result;
vec2 ripples(vec2 p, float t, float density){
    vec2 cell=floor(p);
    vec2 g=vec2(0.);
    for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){
        vec2 id=cell+vec2(i,j);
        vec3 h=textureLod(grit,(id+.5)/256.,0.).xyz;
        float a=fract(h.z+t*.92);
        vec2 diff=p-id-h.xy;
        float r=length(diff);
        float m=r-a*.97;
        g+=diff/(r+.02)*sin(m*39.)*exp(-m*m*94.)*(1.-a)*step(h.x,density);
    }
    return g;
}
void main(){
    vec3 ray=beam(uv);
    if((stage>=12.&&stage<23.)||stage==26.){
        vec3 sky=stage<=13.?mix(vec3(.99,.86,.68),vec3(.44,.70,.95),smoothstep(0.,.43,ray.y)):mix(vec3(.46,.36,.533),vec3(.071,.178,.366),smoothstep(-.08,.29,ray.y));
        if(stage==19.||stage==26.)sky=mix(vec3(1.,.89,.76),vec3(.407,.703,.965),smoothstep(0.,.48,ray.y));
        if(stage==18.)sky=mix(vec3(.39,.308,.448),vec3(.063,.148,.347),smoothstep(-.19,.41,ray.y));
        if(stage==14.||stage==15.)sky=vec3(.163,.087,.126);
        result=vec4(sky,200.);gl_FragDepth=1.;return;
    }
    if(stage==11.){
        float reach=-eye.y/min(-.005,ray.y);
        vec3 pt=eye+ray*reach;
        result=vec4(winter(ray,pt),reach*dot(ahead,ray));
        gl_FragDepth=.999;
        return;
    }
    vec3 col=env(ray);
    vec2 q=vec2(atan(ray.x,-ray.z),ray.y);
    float mist=fb(vec2(q.x*11.-tm*.058,q.y*125.));
    col=mix(col,vec3(.43,.56,.72),.36*smoothstep(.33,.73,mist)*exp(-pow((q.y-.025)/.032,2.)));
    float shaft=pow(noise(vec2((q.x+q.y*.72)*23.,tm*.061)),2.);
    col+=vec3(.16,.19,.21)*shaft*exp(-pow((q.x+.19)/.35,2.)-pow((q.y-.056)/.11,2.));
    float d=300.;
    if(ray.y<-.001){
        float t=-eye.y/ray.y;
        vec3 hit=eye+t*ray;
        d=dot(hit-eye,ahead);
        vec2 p=hit.xz;
        float detail=1./(1.+.011*t);
        float wave=noise(p*vec2(.72,2.1)+vec2(tm*.29,-tm*.36));
        vec2 n=vec2(.018*cos(p.x*3.+p.y*5.+tm+wave*5.),.024*cos(p.y*6.2+p.x*.82-tm*1.3+wave*5.));
        n+=vec2(.011,.017)*sin(vec2(p.x*9.-p.y*16.4+tm*1.5,p.y*14.+p.x*4.8+tm)+wave*7.);
        n+=(texture(grit,(p*vec2(8.,21.)+vec2(1.,-2.)*tm+.5)/256.).rg-.5)*vec2(.036,.065)*detail;
        n+=(texture(grit,(p*vec2(32.,61.)+tm*3.)/256.).rg-.5)*.019*detail;
        if(t<31.)n+=ripples(p*2.9,tm,.13+rain*.50)*.090*detail;
        vec2 dp=p-vec2(-1.03,7.4);
        if(stage<.5) {
            n+=dp/(.001+length(dp))*ring(dp,tm-3.202)*.61;
        }else if(stage>1.5){
            dp=p-vec2(.89,.6);
            n+=dp/(.001+length(dp))*ring(dp,(tm-17.35)*1.58)*.57;
        }
        if(near<.001){
            vec2 q=hit.xz-impactOne.xz;
            n*=.25;
            n+=vec2(.005,.023)*sin(q*vec2(92.,218.)+tm*.88);
            for(int i=0;i<2;i++){
                float dt=clockTime-(i==0?17.551:18.914);
                vec2 point=hit.xz-(i==0?impactOne.xz:impactTwo.xz);
                float r=length(point);
                if(dt>0.){
                    float front=r-dt*.074;
                    n+=point/(r+.00013)*.299*exp(-dt*.84-front*front/(.00024+.000066*dt))*sin(front*304.+1.9);
                }
            }
        }
        // WAKE
        vec3 normal=normalize(vec3(n.x,1.,n.y));
        vec3 bounce=reflect(ray,normal);
        col=env(bounce);
        float spec=length(bounce-normalize(vec3(-.30,.157,-.94)));
        col*=vec3(.66,.74,.82)*(1.-.5*abs(ray.y));
        col+=vec3(.79,.81,.80)*exp(-spec*spec*900.);
        vec2 change=vec2(n.x*.65,n.y*1.25)*clamp((t-1.)/7.,.26,1.);
        vec4 ref=texture(reflection,clamp(uv+change,vec2(.001),vec2(.999)));
        if(near<.001){
            vec2 st=uv+n*vec2(.64,2.7);
            ref=textureLod(reflection,clamp(st,vec2(.01),vec2(.99)),4.3);
            ref.a*=.60;
        }
        col+=vec3(.87,.82,.71)*wakeFoam;
        col=mix(col,ref.rgb*vec3(.80,.69,.62),min(ref.a,1.)*.91);
        vec3 lamp=normalize(lamplight-hit);
        float lobe=max(0.,dot(bounce,lamp));
        col+=vec3(1.2,.51,.108)*(pow(lobe,460.)+.13*pow(lobe,36.))*exp(-.076*length(hit));
        if(stage<.5){
            vec3 secondary=normalize(vec3(2.16,1.32,-.67)-hit);
            float b=max(0.,dot(bounce,secondary));
            col+=vec3(.95,.43,.08)*(pow(b,442.)+.10*pow(b,46.))*exp(-length(hit)*.096);
        }
        col=mix(col,vec3(.43,.53,.63),.38*(1.-exp(-t*.018)));
    }
    if(stage==25. || stage==27.){
        col*=vec3(.81,.82,.93);
        vec3 dir=normalize(torchAt-eye);
        if(stage==25.)col+=vec3(.851,.39,.109)*exp(-length(dir-ray)*39.);
    }
    if(warmth>.0){
        float sky=dot(col,vec3(.22,.55,.23));
        float horizon=exp(-abs(ray.y-.12)*3.);
        vec3 sunset=mix(vec3(.39,.39,.55),vec3(.96,.62,.345),horizon)+sky*vec3(.34,.28,.17);
        col=mix(col,sunset,warmth*.88);
    }
    if(stage==5. && ray.y<-.001){
        vec3 h=eye-eye.y*ray/ray.y;
        vec2 st=h.xz*vec2(.81,1.48);
        st.x+=.5*mod(floor(st.y),2.);
        vec2 q=abs(fract(st)-.5);
        float joint=smoothstep(.48,.496,max(q.x,q.y));
        float wear=noise(h.xz*41.);
        vec3 stone=vec3(.229,.19,.185)*(.89+.30*noise(floor(st))+.25*wear);
        col=mix(col,stone*(1.-.68*joint),.69);
    }
    if(stage==3.||stage==4.||stage==10.){
        col*=.40;
        col+=vec3(.04,.072,.112)*exp(-length(uv-vec2(.67,.7))*3.);
    }
    if(tm>=40.62&&tm<133. && stage<.5 && near>.001){
        float lum=dot(col,vec3(.21,.64,.15));
        col*=mix(vec3(.34,.39,.55),vec3(.79,.81,.93),smoothstep(.51,1.12,lum));
    }
    if(stage==0. && ((tm>=40.62 && tm<134.67)||(tm>=98.3 && tm<110.7)||(tm>=122.68 && tm<128.84)||(tm>=144.62 && tm<152.)||(tm>=193. && tm<199.)||(tm>218.26 && tm<231.7)||(tm>=235.6 && tm<=243.6)||(tm>=281.6 && tm<=318.46))){
        // A few anchored boats, visible across the water as distant pinpricks of fire.
        float az=atan(ray.x,-ray.z);
        float sector=floor(az*7.);
        float rnd=fract(sin(sector*184.2)*1723.39);
        float sx=(sector+.30+.41*rnd)/7.;
        float y=-.032-.102*rnd*rnd;
        for(int n=0;n<2;n++){
            vec2 d=vec2(az-sx-.021*float(n),ray.y-y);
            float lamp=(.032+.72*rnd*rnd)*(n==0?1.:.29);
            float rr=dot(d,d);
            float fire=exp(-rr/.000027)*4.3+.28*exp(-rr/.00035);
            vec2 drop=vec2(d.x+.0025*sin(d.y*472.+tm),d.y+.040);
            fire+=exp(-drop.x*drop.x/.000083-abs(drop.y)*25.)*.42*(.4+.6*sin(d.y*1073.-tm*2.));
            col+=vec3(1.,.57,.197)*fire*lamp;
        }
    }
    if(any(isnan(col))||any(isinf(col)))col=vec3(.166,.182,.239);
    result=vec4(clamp(col,vec3(.0),vec3(8.)),d);
    gl_FragDepth=min(1.,1.000003-near/d);
}

