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
    if(stage>0.5){
        // A pool of blue reflected light falls across the lacquer studio.
        vec2 st=(uv-.5)*vec2(2.,1.);
        vec3 col=mix(vec3(.016,.021,.034),vec3(.14,.23,.36),exp(-dot(st-vec2(-.48,.28),st-vec2(-.48,.28))*2.4));
        col+=vec3(.14,.056,.022)*exp(-length(st-vec2(.85,-.02))*3.);
        if(ray.z<-.03){
            float dist=(-.365-eye.z)/ray.z;
            vec2 p=(eye+dist*ray).xy;
            float n=noise(p*vec2(14.,3.6)+vec2(tm*.45,0.));
            float ripple=ripples(p*2.4,tm,.47).x;
            float wave=.14*sin(p.x*37.+p.y*4.2+6.*n+tm*.9)+.55*(n-.5)+.73*ripple+.43*(noise(p*vec2(37.,4.7)-tm*.72)-.5);
            float light=exp(-pow((p.y+1.27+p.x*.63)/1.21,2.));
            vec3 pond=vec3(.035,.066,.11)+vec3(.09,.14,.185)*(.52+.74*wave)+light*(.11+.25*wave);
            pond+=vec3(.45,.57,.67)*smoothstep(.28,.81,wave)*(.22+.78*light);
            float shadow=exp(-pow((p.x+.11)/.55,2.)-pow((p.y+.44)/.85,2.));
            pond*=1.-.64*shadow;
            for(int i=0;i<2;i++){
                float ts=i==0?.162:.500;
                float d=tm-ts;
                if(d>0.&&d<.96){
                    float r=length((p-vec2(.0,-.55))*vec2(1.,.88))-(.55+4.23*d);
                    pond+=vec3(.58,.72,.82)*exp(-r*r/.018-d*2.36)*(.65+.24*sin(57.*r+2.*n));
                }
            }
            col=mix(col,pond,smoothstep(.02,.35,-ray.z));
        }
        result=vec4(col,50.);
        gl_FragDepth=1.;
        return;
    }
    vec3 col=env(ray);
    vec2 q=vec2(atan(ray.x,-ray.z),ray.y);
    float mist=fb(vec2(q.x*11.-tm*.058,q.y*125.));
    col=mix(col,vec3(.68,.765,.84),.38*smoothstep(.33,.73,mist)*exp(-pow((q.y-.025)/.032,2.)));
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
        vec2 dp=p-impactPos();
        if(tm>17.555)n+=dp/(length(dp)+.001)*ring(dp,tm-17.555);
        for(int j=0;j<5;j++){
            float k=float(j);
            dp=p-impactPos()-vec2(cos(k*8.32)*(.25+k*.109),sin(k*8.32)*.51);
            n+=dp/(length(dp)+.001)*ring(dp,tm-17.69-k*.114)*.55;
        }
        dp=p-vec2(-2.47,5.69); n+=dp/(length(dp)+.001)*ring(dp,tm-18.912)*1.55; dp=p-vec2(-.40,8.33); n+=dp/(length(dp)+.001)*ring(dp,tm-20.957)*1.92; vec3 normal=normalize(vec3(n.x,1.,n.y));
        vec3 bounce=reflect(ray,normal);
        col=env(bounce);
        float spec=length(bounce-normalize(vec3(-.30,.157,-.94)));
        col*=vec3(.66,.74,.82)*(1.-.5*abs(ray.y));
        col+=vec3(.79,.81,.80)*exp(-spec*spec*900.);
        vec2 change=vec2(n.x*.65,n.y*1.25)*clamp((t-1.)/7.,.26,1.);
        vec4 ref=texture(reflection,clamp(uv+change,vec2(.001),vec2(.999)));
        col=mix(col,ref.rgb*vec3(.80,.69,.62),min(ref.a,1.)*.91);
        vec3 lamp=normalize(vec3(-1.277,1.86,.768)-hit);
        float lobe=max(0.,dot(bounce,lamp));
        col+=vec3(1.2,.51,.108)*(pow(lobe,460.)+.13*pow(lobe,36.))*exp(-.076*length(hit));
        if(tm>20.957){
            float dt=tm-20.957;
            float r=length(p-vec2(-.4,8.33))-dt*1.72;
            col+=vec3(.28,.34,.38)*exp(-r*r/.012-dt)*(.34+.55*wave);
        }
        float elapsed=max(0.,tm-18.912);
        float arc=length(p-vec2(-2.47,5.69))-1.72*elapsed;
        if(tm>18.912)col+=vec3(.27,.31,.33)*exp(-arc*arc/.006-elapsed*.94)*(.28+.72*wave);
        col=mix(col,vec3(.43,.53,.63),.38*(1.-exp(-t*.018)));
    }
    result=vec4(col,d);
    gl_FragDepth=min(1.,1.000003-.0075/d);
}

