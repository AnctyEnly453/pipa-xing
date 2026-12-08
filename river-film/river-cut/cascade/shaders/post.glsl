uniform sampler2D picture,lettering;
uniform float focus, aperture, title, lampOn;
uniform vec2 lamp;
in vec2 uv;
out vec4 result;
float coc(float z){return min(.032,aperture*abs(1.-focus/max(z,.001)));}
// VERSE
void main(){
    vec2 asp=vec2(size.y/size.x,1.);
    vec4 base=textureLod(picture,uv,0.);
    float radius=coc(base.a);
    vec3 col=base.rgb;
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
    if(rainWood>.02){
        // Slanting rain arrives with the sung image of the sudden shower.
        for(int j=0;j<3;j++){
            float layer=float(j);
            vec2 g=vec2(uv.x*size.x/size.y-.43*uv.y,uv.y+tm*(2.59+.58*layer));
            vec2 tile=g*vec2(39.+layer*23.,4.1+2.0*layer)+layer*164.;
            vec3 rnd=textureLod(grit,(floor(tile)+.5)/256.,0.).rgb;
            vec2 p=fract(tile)-vec2(.11+.78*rnd.x,.30+.39*rnd.y);
            float streak=exp(-p.x*p.x*(450.+layer*125.)-p.y*p.y*43.);
            col+=vec3(.68,.77,.88)*streak*step(.65,rnd.z)*rainWood*(.53+beat*.4);
        }
    }
    col=verse(col,uv);
    float grain=textureLod(grit,(gl_FragCoord.xy+floor(tm*24.)*vec2(27.,59.))/256.,0.).r-.5;
    col+=grain*.025;
    col*=mix(1.,.80,smoothstep(21.53,21.9,tm));
    result=vec4(col,1.);
}
