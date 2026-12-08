uniform sampler2D picture,lettering;
uniform float focus, aperture, title, lampOn;
uniform vec2 lamp;
uniform vec3 vaporOrigin;
in vec2 uv;
out vec4 result;
float coc(float z){return min(.060,1.58*aperture*abs(1.-focus/max(z,.001)));}
// VERSE
void main(){
    vec2 asp=vec2(size.y/size.x,1.);
    vec4 base=textureLod(picture,uv,0.);
    float radius=coc(base.a);
    vec3 col=base.rgb;
    if(near<.001 && base.a>.9)radius=.060*(1.-smoothstep(10.53,10.73,clockTime)*(1.-step(12.,clockTime)));
    if(radius*size.y>.63){
        float lod=max(0.,log2(size.y*radius)-2.32);
        vec3 total=col;
        float wsum=1.;
        vec2 q=vec2(.7,.714);
        for(int i=0;i<20;i++){
            q=mat2(-.73737,.67549,-.67549,-.73737)*q;
            vec2 off=q*sqrt((float(i)+.5)/20.)*radius*asp;
            vec4 v=textureLod(picture,uv+off,lod);
            float w=.3+.7*smoothstep(.18,.9,v.a/max(base.a,.001));
            total+=v.rgb*w;
            wsum+=w;
        }
        col=total/wsum;
    }
    vec3 glow=max(textureLod(picture,uv,2.0).rgb-.74,0.)*.18+
              max(textureLod(picture,uv,4.2).rgb-.61,0.)*.19+
              max(textureLod(picture,uv,5.8).rgb-.45,0.)*.12;
    col+=glow;
    vec2 p=(uv-lamp)/asp;
    if(lampOn>0.){
        float r=length(p);
        col+=vec3(.54,.235,.055)*lampOn*(exp(-r*16.)*.62+exp(-r*44.)*.85);
    }
    col*=1.-.38*pow(length((uv-.5)*1.35),2.);
    if(stage<.5){
        vec3 ray=beam(uv);
        // Low moving mist caught in the pools of light by the far bank.
        float path=clamp((-1.75-eye.z)/min(-.07,ray.z),.5,40.);
        vec3 air=eye+path*ray;
        if(base.a>path*.88){
            float band=exp(-pow((air.y-.53)/.68,2.));
            float density=noise(vec2(air.x*.78+tm*.14,air.y*4.+.6*sin(air.x)));
            col=mix(col,vec3(.48,.57,.69),.28*band*density);
        }
        vec2 halo=(uv-lamp)/asp;
        col+=vec3(.115,.058,.018)*exp(-dot(halo,halo)*14.);
        float onset=tm<9.7?8.35:9.88;
        float age=tm-onset;
        if(age>.0&&age<1.13){
            vec3 center=vaporOrigin+vec3(-age*.42,-.065*age+.09*age*age,0.);
            vec4 screen=project(center);
            vec2 delta=(uv-(screen.xy/screen.w*.5+.5))/asp;
            vec2 warped=delta*vec2(.66,1.86)/(.012+.068*age);
            warped.y+=.37*sin(warped.x*2.9-age*3.);
            float fog=exp(-dot(warped,warped)*1.41)*sin(PI*age/1.13);
            float eddy=noise(uv*vec2(151.,91.)+vec2(5.,2.)*tm);
            if(base.a>screen.w-.11)col=mix(col,vec3(.79,.78,.73),.38*fog*(.48+eddy));
        }
    }
    col=verse(col,uv);
    float grain=textureLod(grit,(gl_FragCoord.xy+floor(tm*24.)*vec2(27.,59.))/256.,0.).r-.5;
    col+=grain*.013;
    col*=(1.-smoothstep(333.65,335.18,tm));
    result=vec4(col,1.);
}
