in vec2 uv;
out vec4 result;
void main(){
    vec2 q=(uv-.5)*vec2(2.*PI,PI);
    vec2 moon=vec2(-.305,.157);
    float dist=length(q-moon);
    vec2 b=q*vec2(3.2,12.4);
    float warp=fb(b*.64+18.);
    float cloud=fb(b+vec2(1.8,1.35)*warp+13.);
    float folds=fb(b*2.4+warp);
    float opening=exp(-dist*dist*6.);
    float gap=smoothstep(.27,.64,cloud);
    vec3 sky=mix(vec3(.061,.095,.174),vec3(.31,.46,.64),gap);
    sky+=opening*mix(vec3(.115,.15,.19),vec3(.31,.35,.38),gap);
    sky+=vec3(.16,.16,.145)*exp(-abs(cloud-.46)*52.)*opening*folds;
    sky+=vec3(.28,.28,.25)*exp(-dist*10.);
    float disk=1.-smoothstep(.036,.0373,dist);
    sky=mix(sky,vec3(1.01,1.02,1.01)*(.82+.25*fb(q*107.)),disk);
    sky=mix(sky,vec3(.66,.72,.78),.48*exp(-abs(q.y)*9.));
    // Successively nearer ridges have finer alpine teeth and deeper shadows.
    for(int j=0;j<7;j++){
        float k=float(j);
        float x=q.x*(5.9-k*.38)+k*21.928+3.17;
        float valley=(1.-exp(-pow((q.x+.165)*2.8,2.)));
        float rough=fb(vec2(x*2.,k*27.));
        float headland=pow(.5+.5*sin(q.x*7.5+k*1.7),2.);
        float h=(.024+valley*.125+rough*rough*.116+.042*headland)*(1.-k*.077)-k*.0068;
        h+=.0023*noise(vec2(q.x*1350.,k));
        float v=fb(vec2((q.x-q.y*.4)*56.+k*21.,q.y*13.));
        vec3 rock=mix(vec3(.44,.55,.67),vec3(.048,.086,.146),k/6.);
        rock+=(v-.55)*.131+vec3(.15,.14,.12)*opening*(1.-k*.105);
        float fog=exp(-max(0.,q.y+.002)*20.)*(.52+.62*fb(vec2(q.x*6.,q.y*103.)+k))*(1.-k*.087);
        rock+=.045*fb(vec2(q.x*300.,q.y*140.));
        rock=mix(rock,vec3(.69,.76,.84),fog);
        sky=mix(sky,rock,1.-smoothstep(h-.0005,h+.0007,q.y));
    }
    sky*=mix(vec3(.49,.61,.78),vec3(.91,.96,1.),exp(-dist*dist*26.));
    result=vec4(sky,1.);
}
