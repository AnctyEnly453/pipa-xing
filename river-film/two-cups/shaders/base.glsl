uniform float veilUp;uniform vec3 shipAt,torchAt;
uniform vec2 expressionCue;uniform sampler2D guestSkin;
uniform float axisX,capitalLight;uniform mat4 propPlacement;uniform float stride,seating,delight;uniform vec3 costume;uniform int role;uniform sampler2D shopSigns;
uniform vec4 noteAge;uniform float pressure;
uniform float near,clockTime;uniform vec3 leafSway,falling,impactOne,impactTwo;
uniform int shadowPass;
uniform vec4 eyes,feeling;
uniform sampler2D shadowMap;
vec3 lightFrame(vec3 world){
    vec3 p=world-vec3(axisX,1.5,.02);
    vec3 L=normalize(vec3(1.,.36,.38));
    vec3 r=normalize(vec3(-L.z,0,L.x));
    vec3 u=cross(L,r);
    if(capitalLight>.5)return vec3(dot(p,r)/3.85,dot(p,u)/2.92,-dot(p,L)/5.1);
    return vec3(dot(p,r)/1.08,dot(p,u)/1.08,-dot(p,L)/1.6);
}
uniform vec3 lamplight,leafAt,cupL,cupR;uniform vec4 hostAt;uniform mat3 leafMat;
uniform sampler2D grit, panorama, ornament, reflection, windowTex;
uniform vec3 eye, ahead, rightward, upward;
uniform vec2 size, jitter;
uniform float tm, focal, flipY, rain, stage;
uniform vec4 shakes,excite;uniform float rainWood,hitAge;
uniform float bias,beat,showLyrics;uniform vec3 pickAt;
const float PI=3.14159265;
float noise(vec2 x){
    vec2 p=floor(x),u=fract(x);
    u=u*u*(3.-2.*u);
    return textureLod(grit,(p+u+.5)/256.,0.).x;
}
float fb(vec2 x){
    float v=0.,a=.51;
    for(int i=0;i<6;i++){
        v+=a*noise(x);
        x=x*2.07+vec2(17.4,37.6);
        a*=.49;
    }
    return v;
}
vec3 env(vec3 d){
    d=normalize(d);
    return texture(panorama,vec2(atan(d.x,-d.z)/(2.*PI)+.5,asin(d.y)/PI+.5)).rgb;
}
vec3 beam(vec2 uv){
    uv-=jitter/size+vec2(bias,0.);
    return normalize(ahead+focal*(rightward*(2.*uv.x-1.)*size.x/size.y+upward*(uv.y*2.-1.)));
}
vec4 project(vec3 p){
    vec3 dif=p-eye;
    float z=dot(dif,ahead);
    return vec4(2.*(jitter/size+vec2(bias,0.))*z,0.,0.)+vec4(dot(dif,rightward)*size.y/(focal*size.x),dot(dif,upward)/focal,z*1.000006-2.*near,z);
}
float ring(vec2 p,float age){
    float d=length(p);
    float h=d-1.72*age;
    return step(0.,age)*.16*exp(-age*.85)*cos(h*31.)*exp(-h*h/(.024+.13*max(age,0.)));
}
vec2 impactPos(){return vec2(-3.50,6.);}

