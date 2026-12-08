uniform sampler2D skinMap,hairMap,browMap,lashMap;
float bell2(float v){return exp(-v*v);}
float occlusion(vec3 wc){
    vec3 q=lightFrame(wc)*.5+.5;
    if(any(greaterThan(abs(q.xy-.5),vec2(.495))))return 1.;
    float sum=0.;
    for(int i=0;i<16;i++){
        vec2 offset=vec2(cos(float(i)*2.4),sin(float(i)*2.4))*sqrt(float(i)/16.)*.0027;
        float lightZ=texture(shadowMap,q.xy+offset).r;
        sum+=smoothstep(-.0015,.0016,lightZ-q.z+.00145);
    }
    return .49+.51*sum/16.;
}
vec3 keyLight=normalize(vec3(1.,.36,.38));
vec3 backLight=normalize(vec3(-.81,.43,-.72));
vec3 moonlight=vec3(.44,.69,1.);
vec3 lampcolor=vec3(1.,.74,.48);
vec3 braids(vec3 N,vec3 V,vec3 strand){
    float angle=strand.x*3600.+strand.z*3.+strand.y*4.;
    float thread=.56+.27*sin(angle)+.17*sin(angle*.314);
    float side=pow(max(0.,dot(backLight,N)),2.);
    float spec=pow(max(dot(normalize(keyLight+V),N),0.),19.);
    float fres=pow(1.-max(0.,dot(N,V)),3.);
    vec3 color=vec3(.030,.019,.032)+spec*vec3(.12,.078,.051)*thread;
    color+=moonlight*(.055+.31*side+.60*side*fres)*(.50+.73*thread);
    color+=vec3(.68,.72,.94)*side*pow(fres,.62)*(.4+.60*thread);
    return color;
}
vec3 portrait(int kind,vec3 N,vec3 V){
    vec3 L=keyLight;
    float key=dot(N,L);
    float occ=mix(.90,occlusion(world),capitalLight>.5?.21:.78);
    float light=pow(smoothstep(-.52,.89,key),.86)*occ;
    float edge=max(dot(N,backLight),0.);
    float fres=pow(1.-max(0.,dot(N,V)),2.);
    vec3 bloom=moonlight*edge*edge*(.35+.80*fres);
    vec3 skin=texture(skinMap,dye.xy).rgb;
    float z=abs(local.z),y=local.y;
    float front=smoothstep(.012,.05,local.x);
    if(kind==700||kind==705||kind==706){
        skin=mix(skin,vec3(.962,.789,.710),.57);
        float lip=0.;
        if(kind==700){
            // Sheer rouge at the upper cheek and over the outside of the lid.
            float blush=bell2((z-.048)/.022)*bell2((y-.122)/.014)*smoothstep(-.01,.029,local.x);
            float rouge=bell2((y-.147-.16*(z-.037))/.0088)*bell2((z-.039)/.018)*front;
            float hollow=bell2((y-.137)/.003)*bell2((z-.034)/.014)*front;
            skin=mix(skin,vec3(.942,.374,.389),.24*blush+.39*rouge+.09*hollow);
            float u=(z-.011)/.046;
            float browY=.159+.0028*sin(clamp(u,0.,1.)*3.11)-.0009*u;
            float thick=.00195*(1.-.76*smoothstep(.33,1.1,u));
            float brow=smoothstep(-.06,.20,u)*(1.-smoothstep(.80,1.075,u))*bell2((y-browY)/thick);
            skin=mix(skin,vec3(.146,.055,.048),.91*brow*front);
            float linerY=rimGuide.x+.00015;
            float line=max(y-linerY,0.);
            float thicker=mix(.00055,.0010,smoothstep(.021,.039,z));
            float lineMask=bell2((y-linerY)/thicker)*smoothstep(.017,.022,z)*(1.-smoothstep(.0385,.043,z));
            skin=mix(skin,vec3(.127,.034,.041),.90*lineMask*front);
            float wing=smoothstep(.0365,.040,z)*(1.-smoothstep(.041,.047,z))*bell2((y-.1488-(z-.040)*.30)/.00061)*front;
            skin=mix(skin,vec3(.127,.047,.041),.56*wing);
            float top=.0947+.0014*bell2((z-.005)/.0036)-.004*pow(z/.019,1.6);
            float low=.080+.005*pow(z/.019,1.65);
            lip=smoothstep(low-.002,low+.002,y)*(1.-smoothstep(top-.001,top+.002,y))*(1.-smoothstep(.014,.021,z))*front;
            skin=mix(skin,vec3(.77,.263,.302),lip*(role==1?.36:.51));
            // Three small petals in cinnabar between the brows.
            float h=y-.173;
            float petal=bell2(z/.0014)*bell2((h-.002)/.0034)+bell2((z-.0026-.44*h)/.0013)*bell2(h/.0025)+bell2(z/.0009)*bell2((h+.0043)/.0009);
            skin=mix(skin,vec3(.684,.087,.113),front*.78*smoothstep(.32,.59,petal));
        }
        vec3 tint=vec3(.366,.338,.359)+vec3(.681,.649,.569)*light;
        if(capitalLight>.5) {
            vec3 keyDir=normalize(vec3(.68,.48,.55));
            float lit=smoothstep(-.61,.94,dot(N,keyDir));
            tint=vec3(.488,.448,.442)+vec3(.481,.484,.457)*lit;
            bloom*=.58;
        }
        vec3 col=tint*skin+vec3(.108,.043,.029)*bell2((key-.01)*3.);
        if(kind==705||kind==706){
            float polish=smoothstep(.107,.139,local.x);
            col*=.77;
            col+=.04*polish*pow(max(0.,dot(N,normalize(V+keyLight))),11.);
        }
        col+=bloom;
        col+=vec3(1.,.842,.78)*(.075+.146*lip)*pow(max(dot(N,normalize(keyLight+V)),0.),32.)*occ;
        if(kind==700){
            float second=tm>=299.?1.:0.;
            float start=second>.5?301.46:226.76;
            float age=tm-start;
            if(age>0.&&age<5.65){
                float progress=smoothstep(.33,3.23,age);
                float end=.139-.063*progress;
                float line=.040+.002*sin((.139-y)*112.)-.059*(.139-y);
                float distance=(local.z-line);
                float stain=smoothstep(end-.002,end+.003,y)*(1.-smoothstep(.138,.141,y))*front;
                float wipe=second>.5?1.:1.-.70*smoothstep(230.28,230.74,tm);
                col=mix(col,vec3(.622,.242,.234),stain*bell2(distance/.003)*wipe*.47);
                col+=moonlight*stain*bell2((distance-.001)/.00047)*(.19+.09*cos(y*362.))*wipe;
                float drop=bell2(distance/.0023)*bell2((y-end)/.0034)*front*wipe;
                col=mix(col,col*vec3(.72,.78,.83),drop);
                col+=vec3(.89,.90,1.)*bell2((distance+.00078)/.00085)*bell2((y-end+.00066)/.00126)*front*wipe;
            }
        }
        return col;
    }
    if(kind==701){
        vec2 globe=vec2(local.z-.02935*sign(local.z),y-.14509);
        vec2 p=globe-eyes.xy;
        float r=length(p);
        float ray=sin(atan(p.y,p.x)*41.)*.5+.5;
        vec3 iris=vec3(.085,.036,.022)+vec3(.305,.156,.072)*bell2((r-.0047)/.0019)*(.57+.43*ray);
        vec3 color=mix(iris,vec3(.911,.769,.719),smoothstep(.00685,.00732,r));
        color*=.69-.30*smoothstep(.143,.152,y)+.17*light;
        // Reflection stays on the cornea while the iris turns underneath.
        vec2 high=vec2(-.0023,.00071);
        color+=vec3(.99,.91,.72)*bell2(length((globe-high)/vec2(.00088,.00112)));
        color+=moonlight*.37*bell2(length(globe-vec2(.0014,-.0030))/.00047);
        return color;
    }
    return vec3(.115,.038,.024);
}
