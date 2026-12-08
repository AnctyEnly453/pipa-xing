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
    float occ=occlusion(world);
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
            float browY=.159+.0013*(1.-smoothstep(0.,.73,u))*bell2((tm-50.35)/.64)+.0028*sin(clamp(u,0.,1.)*3.11)-.0009*u;
            float thick=.00225*(1.-.76*smoothstep(.33,1.1,u));
            float brow=smoothstep(-.06,.20,u)*(1.-smoothstep(.80,1.075,u))*bell2((y-browY)/thick);
            skin=mix(skin,vec3(.146,.055,.048),.91*brow*front);
            float linerY=.1455+.0042*max(0.,1.-pow((z-.031)/.015,2.))+.13*(z-.029);
            float liner=bell2((y-linerY)/.00145)*bell2((z-.038)/.011);
            skin=mix(skin,vec3(.163,.056,.043),.78*liner*front);
            float wing=smoothstep(.038,.044,z)*(1.-smoothstep(.044,.054,z))*bell2((y-.1475-(z-.043)*.48)/.00091)*front;
            skin=mix(skin,vec3(.127,.028,.031),.83*wing);
            float top=.0947+.0014*bell2((z-.005)/.0036)-.004*pow(z/.019,1.6);
            float low=.080+.005*pow(z/.019,1.65);
            lip=smoothstep(low-.002,low+.002,y)*(1.-smoothstep(top-.001,top+.002,y))*(1.-smoothstep(.014,.021,z))*front;
            skin=mix(skin,vec3(.73,.182,.238),lip*.71);
            // Three small petals in cinnabar between the brows.
            float h=y-.173;
            float petal=bell2(z/.0014)*bell2((h-.002)/.0034)+bell2((z-.0026-.44*h)/.0013)*bell2(h/.0025)+bell2(z/.0009)*bell2((h+.0043)/.0009);
            skin=mix(skin,vec3(.684,.087,.113),front*.78*smoothstep(.32,.59,petal));
        }
        vec3 tint=vec3(.366,.338,.359)+vec3(.681,.649,.569)*light;
        vec3 col=tint*skin+vec3(.108,.043,.029)*bell2((key-.01)*3.);
        col+=bloom;
        col+=vec3(1.,.842,.78)*(.075+.146*lip)*pow(max(dot(N,normalize(keyLight+V)),0.),32.)*occ;
        return col;
    }
    if(kind==701){
        float glance=smoothstep(44.72,45.28,tm)*(1.-smoothstep(46.10,46.4,tm))
                   +smoothstep(49.77,50.16,tm)*(1.-smoothstep(51.22,51.82,tm));
        vec2 p=vec2(local.z-.02935*sign(local.z)+.0014*glance,y-.1435-.0026*glance);
        float r=length(p);
        float ray=sin(atan(p.y,p.x)*41.)*.5+.5;
        vec3 iris=vec3(.085,.036,.022)+vec3(.305,.156,.072)*bell2((r-.0047)/.0019)*(.57+.43*ray);
        vec3 color=mix(iris,vec3(.911,.769,.719),smoothstep(.007,.0074,r));
        color*=.69-.30*smoothstep(.143,.152,y)+.17*light;
        vec2 high=vec2(-.0017,.0013);
        color+=vec3(1.,.94,.78)*bell2(length((p-high)/vec2(.00103,.00137)));
        color+=moonlight*.56*bell2(length(p-vec2(.0021,-.0028))/.00056);
        return color;
    }
    discard;
    return vec3(.064,.019,.030);
}
