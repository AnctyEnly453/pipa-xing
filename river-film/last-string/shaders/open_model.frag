uniform sampler2D lettering;
uniform mat4 joints[30];
uniform vec3 mountAt;
in vec3 world,local,surface,dye;
flat in int mat;
out vec4 result;
in vec2 rimGuide;
// PORTRAIT
void main(){
    if(shadowPass==1){result=vec4(1.);return;}
    if(flipY<0.&&world.y<0.)discard;
    vec3 V=normalize(eye*vec3(1.,flipY,1.)-world);
    vec3 N=normalize(surface);
    if(dot(N,V)<0.)N=-N;
    vec3 moon=normalize(vec3(-.58,.47,-.63));
    vec3 cool=vec3(.51,.74,1.);
    vec3 warm=vec3(1.,.57,.23);
    float rim=pow(1.-max(0.,dot(N,V)),4.);
    float silver=max(0.,dot(N,moon));
    float spec=pow(max(0.,dot(normalize(moon+V),N)),34.);
    vec3 fire=lamplight-world;
    vec3 light=normalize(fire);
    float lamp=(.24+.94*max(0.,dot(N,light)))/( .44+dot(fire,fire)*.59);
    vec3 fire2=vec3(2.16,1.32,-.67)-world;
    if(stage<.5)lamp+=(.21+max(0.,dot(N,normalize(fire2))))/(.44+dot(fire2,fire2)*.49);
    float visibility=1.;
    if(false){
        vec3 coords=lightFrame(world)*.5+.5;
        if(max(abs(coords.x-.5),abs(coords.y-.5))<.495){
            float total=0.;
            float offset=.00075+.00054*(1.-abs(dot(N,moon)));
            for(int i=0;i<12;i++){
                float theta=float(i)*2.39996;
                vec2 d=vec2(cos(theta),sin(theta))*sqrt(float(i)+.125)*.00057;
                float occluder=texture(shadowMap,coords.xy+d).r;
                total+=1.-smoothstep(offset,offset+.0013,coords.z-occluder);
            }
            visibility=.18+.82*total/12.;
        }
    }
    vec3 pigment=dye;
    vec3 col;
    if(mat==50)pigment*=.74+.38*noise(vec2(local.x*420.+sin(local.z*13.),local.z*11.));
    if(mat==21||mat==51)pigment*=.70+.45*noise(vec2(local.x*4.,local.y*216.+local.z*62.));
    if(mat==22)pigment*=.90+.15*sin(local.x*218.)*sin((local.z+local.y)*194.)/(1.+length(fwidth(local))*73.);
    col=pigment*(vec3(.28,.32,.40)+cool*silver*.93+warm*lamp*1.56)+cool*(.12*silver+.18*rim+.12*spec);
    if(mat==23||mat==53)col=vec3(1.84,.91,.31)*(.46+.67*max(0.,dot(N,V)))*(.95+.055*cos(local.y*181.));
    if(mat>=24&&mat<=26){
        float edge=max(0.,dot(N,normalize(vec3(-.89,.24,-.41))));
        col=pigment*(.23+edge*vec3(1.4,.94,.57))+warm*pow(edge,3.)*.49+cool*rim*.14;
    }
    if(mat==32)col=pigment*(.60+.44*abs(dot(moon,N)))+cool*rim*.09;
    if(mat==34)col=col*.77+cool*.29+warm*.136;
    if(mat==40||mat==43){
        vec2 leaf=local.xy;
        float mottled=fb(leaf*44.+13.)+.21*noise(leaf*210.);
        float hue=.35+.40*smoothstep(.27,.86,mottled)+.16*sin(leaf.x*31.+leaf.y*26.);
        vec3 tissue=mix(vec3(.37,.018,.037),vec3(.98,.209,.031),hue);
        float light=.64+.40*abs(dot(N,moon))+.06*noise(leaf*1700.);
        col=tissue*light+.11*rim*warm+spec*cool*.49;
    }
    if(mat==41)col=dye*(.68+.45*silver);
    if(mat==22)col*=.78;
    // COAT
    if(mat>=80 && mat<120){
        vec3 specDir=reflect(-V,N);
        vec3 whiteBox=normalize(vec3(-.67,.61,.13));
        float stripe=pow(max(0.,dot(specDir,whiteBox)),21.);
        float golden=pow(max(0.,dot(specDir,normalize(vec3(.77,.41,.21)))),29.);
        float soft=max(0.,dot(N,normalize(vec3(.86,.52,.44))));
        if(mat==80||mat==90||mat==100){
            vec2 uv=vec2(local.x+local.z*.71,local.y);
            float glaze=fb(uv*95.);
            col=dye*(.42+silver*.60+soft*.42)*(.93+.23*glaze);
            col+=rim*env(specDir)*.74+cool*stripe*.71+warm*golden*.81+cool*spec*.42;
            // Hairline crazing under translucent celadon glaze.
            vec2 p=uv*189.+noise(uv*260.)*.23;
            float a=9.,b=9.;
            for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){
                vec2 cell=floor(p)+vec2(i,j);
                vec2 dv=cell+textureLod(grit,(cell+.5)/256.,0.).rg-p;
                float r=dot(dv,dv);
                b=min(b,max(a,r));a=min(a,r);
            }
            col*=.91+.09*smoothstep(0.,.068,b-a);
        }else if(mat==81||mat==91){
            col=dye*.85+vec3(1.,.79,.42)*(spec+stripe+golden)*.86;
        }else if(mat==82||mat==92){
            vec2 p=(local.xz-vec2(.100,.027))/.071;
            float r=length(p);
            float wobble=.019*sin(32.*r-tm*6.)+.006*noise(p*9.+tm*.23);
            float edge=pow(r,5.);
            float crescent=exp(-pow((r-.88-wobble*.3)/.063,2.))*smoothstep(.0,.8,p.y-p.x*.7);
            vec3 reflected=env(normalize(vec3(-.65+p.x*.22,.22+.11*p.y+wobble,-1.)));
            col=vec3(.112,.069,.038)+reflected*.37+vec3(.48,.227,.031)*(edge+.91*crescent);
            vec2 center=vec2(-.15,-.09)+vec2(wobble*.21)+vec2((V.x+.13)*.08,.049*V.z);
            float dist=length(p-center);
            col+=vec3(.80,.85,.88)*(1.-smoothstep(.136,.144,dist))+vec3(.14,.15,.17)*exp(-dist*dist*16.);
            col+=vec3(.12,.06,.01)*pow(max(0.,sin(r*37.+tm*4.)),12.)*smoothstep(.64,.97,r);
            // As the lens clears the lip of the cup, the wine reflects the river.
            float thru=0.;
            vec2 uv=gl_FragCoord.xy/size+vec2(wobble)*(1.-thru);
            col=mix(col,texture(windowTex,uv).rgb,thru);
        }else if(mat==83||mat==93){
            float edge=max(0.,dot(N,normalize(vec3(.18,.67,-.67))));
            col=dye*(.18+.24*soft+.72*edge)+warm*pow(edge,4.)*.39+cool*rim*.25;
        }else if(mat==84||mat==94){
            vec2 g=vec2(local.x,local.y+local.z*.72)*72.;
            g.y+=.22*sin(local.x*37.);
            float pattern=abs(sin(g.x*2.4)+cos(g.y*3.)+.35*cos((g.x+g.y)*2.9));
            col+=vec3(.18,.13,.056)*exp(-pattern*12.)*(.20+soft);
        }else if(mat==101){
            float grain=noise(vec2(local.x*22.,local.z*1150.+2.*sin(local.x*20.)));
            col=dye*(.39+grain*.47)+env(specDir)*.092+warm*golden*.32;
            vec2 first=local.xz-vec2(.183,.027)-cupR.xz;
            vec2 other=local.xz+vec2(.183,.027)-cupL.xz;
            float shadow=exp(-min(dot(first,first),dot(other,other))*116.);
            col*=1.-shadow*.49;
            if(mod(abs(local.z-.02),.335)>.331)col+=vec3(.27,.17,.072);
        }
    }
    // FABRICS
    if(mat==169)col=braids(N,V,dye);
    if(mat==167||(mat>=310&&mat<=314))col=dye*(.46+.68*max(0.,dot(N,keyLight)))+.86*moonlight*pow(max(0.,dot(N,normalize(V+backLight))),13.)+.75*lampcolor*pow(max(0.,dot(N,normalize(V+keyLight))),18.);
    if(mat==160||mat==163||mat==164){
        float textile=.25+.59*max(0.,dot(N,keyLight))+.14*rim;
        vec3 silk=(mat==160?vec3(.48,.051,.106):vec3(.56,.113,.148));
        if(stage==6.)silk=vec3(.15,.46,.43);
        vec2 tex=vec2(local.z+local.x*.41,local.y)*15.;
        tex.x+=.5*mod(floor(tex.y),2.);
        vec2 petal=fract(tex)-.5;
        float r=length(petal),a=atan(petal.x,petal.y);
        float line=abs(r-.196-.044*sin(5.*a));
        float pet=exp(-line*77.)+.53*exp(-abs(r-.108-.039*sin(5.*a+1.3))*68.);
        silk+=vec3(.46,.27,.12)*pet;
        if(mat==160){
            float cut=local.y-.325-abs(local.z+.010)*1.83;
            if(cut>.041){silk=vec3(.915,.756,.627);textile=.58+.20*max(0.,dot(N,keyLight));}
            else if(cut>.008)silk=vec3(.905,.754,.651);
            else if(cut>-.003)silk=vec3(.907,.55,.234);
        }
        if(mat!=160 && local.y<-.439)silk=vec3(.661,.379,.337);
        if(mat==160&&local.y-.325-abs(local.z+.01)*1.83>.041){
            float oblique=local.y+.79*local.z-.468;
            float collar=smoothstep(.012,.009,abs(oblique));
            silk=mix(vec3(.919,.690,.564)+pet*vec3(.18,.167,.106),vec3(.801,.452,.32),.58*collar);
            silk+=.146*exp(-pow((abs(oblique)-.008)*780.,2.));
        }
        col=silk*textile+.13*moonlight*rim+.10*lampcolor*spec;
    }
    if(mat>=170&&mat<180)col*=.73;
    if(mat==316||mat==317){
        float edge=exp(-pow((local.y+.219)*168.,2.));
        float phase=atan(local.z,local.x+.078);
        float pleat=.5+.5*cos(phase*24.);
        vec2 weave=fract(vec2(phase*3.6,local.y*15.))-vec2(.5);
        float line=abs(length(weave)-.18-.053*cos(5.*atan(weave.x,weave.y)));
        float thread=.185*exp(-line*72.)+edge;
        col=vec3(.671,.033,.074)*(.60+.43*pleat)+vec3(.83,.524,.163)*thread;
        result=vec4(col,.43+pleat*.19+thread*.28);return;
    }
    if(mat==315)col=vec3(.88,.617,.279)*(.65+.36*abs(N.y))+vec3(.34)*spec;
    if((mat==121 || mat==127 || mat==128 || mat==131 || mat==132) && tm>=235.616){
        vec2 pos=local.zy;
        float cloth=fb(pos*167.);
        vec3 dye=vec3(.114,.273,.365)+vec3(.081)*cloth;
        float fiber=.017*cos((pos.y+pos.x)*3941.)*.019;
        float wet=0.;
        for(int i=0;i<3;i++){
            float start=i==0?310.38:(i==1?312.03:312.92);
            float spread=.020*sqrt(clamp((tm-start)/2.,0.,1.));
            vec2 q=pos-vec2(-.029-.009*float(i),.365-.009*float(i));
            q.y+=spread*.59;
            float d=length(q*vec2(1.03,.66))+.008*(cloth-.23);
            wet=max(wet,smoothstep(start,start+.078,tm)*(1.-smoothstep(spread-.003,spread+.005,d)));
        }
        col=(col*vec3(.44,.62,.76)+(dye+fiber)*(.23+.39*max(0.,dot(N,normalize(vec3(-.66,.54,.41))))))*(1.-.46*wet)+rim*moonlight*.10;
    }
    if(mat>=180&&mat<184){
        vec3 groove=normalize(normalize(vec3(.73,.23,.18))+V);
        int k=mat-180;
        float turned=excite[k];
        vec3 side=k<2?vec3(.98,.702,.381):vec3(.822,.916,1.);
        float wave=exp(-pow((abs(local.y+.49)-noteAge[k]*4.6)/.17,2.));
        float dotLight=.61+.39*pow(max(0.,dot(N,groove)),4.);
        float winding=.82+.18*cos(local.y*3200.+atan(N.x,N.z)*2.1);
        col=(vec3(.31,.225,.147)*.52+side*(.23+.49*dotLight)*winding);
        col+=side*(.39+.64*wave)*turned;
    }
    // TIMBER
    if(mat==194||mat==195){result=vec4(col,.55+.19*cos(local.x*48.));return;}
    if(any(isnan(col))||any(isinf(col)))col=clamp(dye,vec3(.01),vec3(.85))*.77;
    result=vec4(clamp(col,vec3(0.),vec3(8.)),flipY<0.?1.:dot(world-eye,ahead));
}
