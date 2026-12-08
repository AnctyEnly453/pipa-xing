in vec3 world, local, surface,dye;
flat in int mat;
out vec4 result;
void main(){
    if(flipY<0.&&world.y<0.)discard;
    vec3 V=normalize(eye*vec3(1.,flipY,1.)-world);
    vec3 N=normalize(surface);
    if(dot(N,V)<0.)N=-N;
    vec3 col=dye;
    if(mat<20){
        float x=local.x,y=local.y;
        vec3 L=normalize(vec3(.77,.48,.51));
        float light=max(0.,dot(N,L));
        float glint=pow(max(0.,dot(N,normalize(V+L))),36.);
        vec3 bc=vec3(.42,.64,.94);
        float rim=pow(max(0.,dot(N,normalize(V+vec3(-1.,.1,.05)))),14.);
        float strip=.27+.91*exp(-pow((x+.245*y+.14+.075*sin(tm*.9))/.28,2.));
        float grain=noise(vec2((x+.0012*sin(11.*y)+.0019*noise(local.xy*8.))*490.,y*7.));
        if(mat==1){
            col=mix(vec3(.54,.248,.102),vec3(.95,.67,.35),.47+.20*grain+.14*noise(vec2(x*90.,y*1.9)));
            float annual=x+.012*noise(vec2(x*11.,y*1.5))+.0005*sin(y*29.);
            float fibers=pow(.5+.5*sin(annual*2100.+noise(vec2(x*118.,y*2.1))*8.),6.);
            col*=1.-.19*fibers/(1.+fwidth(x)*660.);
            col*=.92+.11*noise(vec2(annual*920.,y*13.));
            vec4 ins=texture(ornament,(local.xy-vec2(0.,-.30))/.75+.5);
            float nacre=dot(ins.rgb,vec3(.2,.42,.38));
            vec3 shell=ins.rgb*(.88+.29*sin(x*51.+y*22.+V.x*6.))+.10*nacre*vec3(.3,.69,1.);
            col=mix(col,shell,ins.a);
            col*=strip;
            float yc=tm<10.?-.55:-.42;
            float r=length((local.xy-vec2(0.,yc))*vec2(1.,.84));
            float age=hitAge;
            float front=r-.78*age;
            float wet=(.12+rainWood*.68)*exp(-front*front/.00077-age*4.);
            col+=vec3(.62,.62,.49)*wet*(.5+.5*cos(348.*front));
            if(rainWood>.02){
                vec2 cells=local.xy*15.7;
                vec3 rnd=textureLod(grit,(floor(cells)+.5)/256.,0.).rgb;
                float cycle=fract(rnd.b+tm*1.72);
                float w=length(fract(cells)-(.33+.34*rnd.xy))-.41*cycle;
                float damp=rainWood*exp(-w*w*450.)*pow(1.-cycle,.75);
                col+=vec3(.33,.39,.43)*damp*sin(w*76.);
            }
            col+=glint*vec3(.14,.093,.057)+rim*bc*.13;
            // Cast soft shadows from the four strings onto the soundboard.
            for(int i=0;i<4;i++){
                float dx=x-((float(i)-1.5)*.066*(1.-.61*(y+.90)/3.29)-.064+shakes[i]*.5);
                col*=1.-.26*exp(-dx*dx/.000032)*smoothstep(-1.,-.86,y);
            }
        }else if(mat==6){
            float grain=fb(vec2(local.x*95.,local.y*57.));
            col=mix(vec3(.65,.32,.12),vec3(1.,.88,.63),grain+.24);
            if(local.y>.069)col=mix(vec3(.22,.024,.014),vec3(.79,.091,.035),grain);
            if(abs(local.y-.069)<.002 || abs(local.y-.078)<.001)col=vec3(1.,.71,.25);
            col+=glint*.58+rim*.34*bc;
        }else if(mat>=10){
            float winding=sin(y*3400.+N.x*2.6)/(1.+fwidth(y)*2200.);
            col=vec3(.25,.155,.067)+vec3(.72,.54,.30)*light+rim*bc*.96+glint*.89;
            col*=1.+.16*winding;
            col+=vec3(1.52,1.14,.58)*excite[mat-10]*(.64+.40*light);
        }else{
            col*=.38+.92*light;
            col+=glint*vec3(.74,.55,.38)+rim*bc*.78;
            if(mat==3)col*=.88+grain*.17; if(mat==4)col=dye*(.44+.70*light)+rim*bc*.18;
        }
    }else{
        vec3 ml=normalize(vec3(-.55,.49,-.42));
        float light=max(0.,dot(N,ml));
        float rim=pow(1.-max(0.,dot(V,N)),3.)*.35;
        vec3 dv=vec3(.26,1.32,.38)-world;
        float fire=(.43+max(0.,dot(N,normalize(dv))))/(.34+dot(dv,dv));
        vec3 cool=vec3(.46,.65,.90);
        if(mat==21)col*=.80+.36*noise(vec2(local.x*4.,local.y*150.+local.z*60.));
        if(mat==22){
            float woven=sin(local.x*254.)*sin((local.z+local.y)*140.)/(1.+length(fwidth(local))*90.);
            col*=.86+.14*woven+.12*noise(local.xy*52.);
        }
        col=col*(vec3(.23,.29,.39)+light*cool*.91+vec3(1.32,.81,.38)*fire)+cool*(rim*.63+light*.15);
        if(mat==24||mat==25||mat==26){
            float edging=max(0.,dot(N,normalize(vec3(-.92,.27,-.44))));
            col=dye*(vec3(.22,.19,.24)+.98*edging*vec3(1.4,.94,.62));
            col+=vec3(.84,.46,.18)*pow(edging,3.)*.64+rim*cool*.48;
            if(dye.g<.12&&dye.r>.4){
                vec2 stitch=vec2(local.x+local.z*.92,local.y)*23.;
                stitch.x+=mod(floor(stitch.y),2.)*.5;
                vec2 f=fract(stitch)-.5;
                float flower=.19+.068*cos(5.*atan(f.y,f.x));
                col+=vec3(.43,.25,.097)*(1.-smoothstep(.02,.085,abs(length(f)-flower)))*(.16+edging*.45);
            }
        }
        if(mat==23)col=vec3(2.85,1.49,.46)*(.52+.52*pow(max(0.,dot(N,V)),.6))*(.95+.05*cos(local.y*214.));
        if(mat==32)col=dye*(.60+.41*abs(dot(ml,N)))+cool*rim*.23;
        if(mat==34)col+=cool*.57;
        if(mat>=31 && mat!=32)col*=.78;
    }
    result=vec4(col,flipY<0.?1.:dot(world-eye,ahead));
}
