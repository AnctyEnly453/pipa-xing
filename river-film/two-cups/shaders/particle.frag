in vec2 offset;
flat in float type,phase,depth,rad;
out vec4 result;
void main(){
    vec2 p=offset;
    float d=dot(p,p);
    if(d>1.)discard;
    if(type==3.){
        result=vec4(mix(vec3(.66,.81,1.),vec3(1.,.85,.59),pow(phase,4.)),(.074+.13*phase+.335*pressure)*(1.-d));
        return;
    }
    if(type==4.||type==6.){
        vec2 v=p-vec2(0.,-.38);
        float a=abs(atan(v.x,v.y));
        float limit=.34;
        for(int i=0;i<=3;i++){
            float k=float(i);
            limit=max(limit, (1.3-k*.21)*(1.-min(1.,abs(a-k*.65)*2.24)));
        }
        if(length(v)>limit&&!(p.y<-.36&&abs(p.x)<.017))discard;
        float vein=exp(-abs(sin(a*4.83))*37.);
        vec3 col=vec3(.75,.092,.027)*(.69+.43*p.y+.19*noise(p*21.)+.25*cos(phase))+vec3(.30,.128,.026)*vein;
        if(rad>.27)col+=vec3(.29,.094,.015)*(1.-.55*p.y);
        result=vec4(col,depth);
        return;
    }
    if(type==8.){
        if(p.y>.76+.32*abs(p.x))discard;
        result=vec4(mix(vec3(.85,.24,.247),vec3(1.,.84,.69),.55+.40*p.y),depth);
        return;
    }
    if(type==9.){result=vec4(vec3(1.64,.91,.32)*(.68+.35*p.y),depth);return;}
    if(type==5.){
        result=vec4(mix(vec3(.40,.55,.83),vec3(1.22,.82,.36),phase),depth);
        return;
    }
    float z=sqrt(1.-d);
    vec3 n=vec3(p,z);
    vec3 col=env(normalize(vec3(-p.x*.91-.14,-p.y*.46+.10,-1.)))*.88;
    col+=vec3(.28,.17,.04)*smoothstep(.15,-.73,p.y);
    float thru=0.;
    if(type==1.){
        thru=smoothstep(8.45,8.684,tm);
        vec2 lens=p*(.47+.29*d);
        vec2 here=vec2(.52,.49)+lens*vec2(.72,1.02);
        vec2 landed=gl_FragCoord.xy/size;
        here=mix(here,landed,thru);
        col=texture(windowTex,clamp(here,.002,.998)).rgb;
    }
    vec3 refl=env(normalize(vec3(p.x*1.9,p.y*.62,-.62)));
    float fres=pow(1.-z,2.3);
    float a=pow(max(0.,dot(n,normalize(vec3(-.48,.65,.59)))),97.);
    float b=pow(max(0.,dot(n,normalize(vec3(.47,-.78,.42)))),38.);
    // A dark meniscus, narrow silver outer rim and two caustic highlights.
    col=mix(col,refl,fres*.71*(1.-thru));
    col*=1.-.53*exp(-pow((d-.82)/.12,2.))*(1.-thru);
    col+=(vec3(1.6,1.76,1.83)*a+vec3(1.11,.70,.26)*b+vec3(.69,.87,1.)*pow(d,21.)*(.7+.3*p.y))*(1.-thru);
    if(type==13.)col+=vec3(.72,.51,.32);
    result=vec4(col,depth-rad*z*.12);
}
