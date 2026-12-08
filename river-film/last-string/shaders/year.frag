// Foreground faces take a warm side light. The gallery falls off with depth.
if(stage>=18.){
    bool spring=stage>18.5;
    vec3 key=normalize(vec3(.84,.51,-.29));
    float lit=clamp(dot(N,key),0.,1.);
    vec3 edgeDir=normalize(vec3(-.38,.38,-.79));
    float edge=pow(max(0.,dot(N,edgeDir)),2.4);
    float lightDistance=distance(eye,world);
    if(mat==384){
        vec2 f=vec2(world.x*1.79,world.z*2.0);
        vec2 uv=fract(f)-.5;
        float d=length(uv)-.221-.061*cos(6.*atan(uv.y,uv.x));
        col=vec3(.377,.062,.121)+.29*vec3(.971,.48,.18)*exp(-abs(d)*68.);
        col+=vec3(.36,.235,.1)*exp(-abs(abs(world.z)-.61)*110.);
    }
    if(mat==385){
        float grid=.84+.16*pow(abs(sin(world.y*123.)),.44);
        col=vec3(1.52,.916,.451)*grid;
    }
    if(mat==386)col=vec3(2.37,1.24,.49);
    if(mat==387)col=dye*(.43+.52*lit)+vec3(.37,.132,.078)*edge;
    if(mat==388){
        vec2 uv=world.zy*vec2(6.,3.73);
        vec2 f=fract(uv)-.5;
        float trim=step(.46,max(abs(f.x),abs(f.y)));
        col=mix(vec3(.281,.188,.16),vec3(.072,.051,.049),trim);
        float border=abs(mod(world.z+.414,.83)-.414);
        float lamp=exp(-pow((world.y-1.30)/.81,2.))*exp(-pow((border-.14)/.29,2.));
        col+=vec3(.396,.187,.066)*lamp;
    }
    if(mat==390){
        vec3 c=spring?vec3(.919,.83,.654):vec3(.967,.554,.348);
        float shine=(.58+.31*abs(dot(N,key))+.092*cos(local.x*69.+local.y*238.));
        col=c*shine+vec3(.261,.21,.129)*spec;
        col*=.961+.052*noise(local.xy*731.);
    }
    if(mat==700 && role>=4&&role<=7){
        // A fitted hairline under the cap, short over the temples and low at the nape.
        float x=local.x;
        float line=.066+.119*smoothstep(-.09,.027,x);
        line-=.03*exp(-pow((x-.015)/.012,2.));
        float hair=smoothstep(line-.0015,line+.0014,local.y);
        col=mix(col,vec3(.09,.063,.052)+.033*lit+.024*pow(edge,2.),hair);
        col*=vec3(.995,.92,.846);
    }
    if(mat==389){
        vec3 refl=reflect(-V,N);
        float satin=smoothstep(-.21,.86,dot(refl,key));
        col=vec3(.817,.095,.167)*(.57+.46*lit)+vec3(.389,.227,.136)*pow(satin,5.);
        vec2 f=fract(local.xy*22.)-.5;
        float weave=exp(-abs(length(f)-.26-.047*cos(6.*atan(f.y,f.x)))*49.);
        col+=vec3(.14,.08,.041)*weave;
    }
    if(role==2 && mat==340 && !spring){
        // Wine has already marked a pleat. Its sheen only shows as she passes a lamp.
        vec2 p=vec2(local.x,local.y)-vec2(-.058,-.161);
        float wet=1.-smoothstep(.69,1.16,length(p/vec2(.066,.105))+.29*fb(p*68.));
        wet+=.65*(1.-smoothstep(.49,1.,length((p+vec2(-.016,.09))/vec2(.024,.078))));
        wet*=smoothstep(.063,.13,local.z);
        col*=1.-.48*min(1.,wet);
        col+=wet*spec*.087;
    }
    if(mat==700&&role==2){
        float l=.5+.5*dot(N,key);
        col*=.87+.17*l;
        col+=vec3(.070,.035,.017)*edge;
    }
    if(!spring){
        if(role!=2 && role!=0){
            float dark=mix(.91,.47,smoothstep(.58,2.14,abs(world.z)));
            col*=dark*.93;
            col+=vec3(.16,.079,.040)*edge;
        }
        if(role==2)col+=vec3(.19,.118,.056)*edge*(.44+.56*rim);
        if(mat==233)col*=.55;
        if(mat==350||mat==358||mat==384)col*=.78;
        col=mix(col,vec3(.472,.226,.149),min(.36,(1.-exp(-.021*lightDistance))));
    }else{
        if(mat==385)col=vec3(.96,.61,.287);
        float roomDepth=(stage==27.)?min(3.5,lightDistance):lightDistance;col=mix(col,vec3(.976,.837,.739),1.-exp(-.061*max(0.,roomDepth-1.32)));
        if(mat==353)col*=1.19;
        if(mat==233)col*=.77;
        if(role!=2 && role!=0)col*=.82;
    }
}

