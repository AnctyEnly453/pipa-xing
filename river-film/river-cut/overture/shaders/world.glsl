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
        vec3 normal=normalize(vec3(n.x,1.,n.y));
        vec3 bounce=reflect(ray,normal);
        col=env(bounce);
        float spec=length(bounce-normalize(vec3(-.30,.157,-.94)));
        col*=vec3(.66,.74,.82)*(1.-.5*abs(ray.y));
        col+=vec3(.79,.81,.80)*exp(-spec*spec*900.);
        vec2 change=vec2(n.x*.65,n.y*1.25)*clamp((t-1.)/7.,.26,1.);
        vec4 ref=texture(reflection,clamp(uv+change,vec2(.001),vec2(.999)));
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
    result=vec4(col,d);
    gl_FragDepth=min(1.,1.000003-(stage==1.?.006:stage==2.?.0075:.048)/d);
}

