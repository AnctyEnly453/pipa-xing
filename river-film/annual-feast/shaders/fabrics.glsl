if(mat>=160 && mat<700){
        vec3 L=normalize(vec3(-.69,.49,.44));
        vec3 fill=normalize(vec3(.77,.38,-.58));
        float faceLight=max(0.,dot(N,L));
        float backFill=max(0.,dot(N,fill));
        float sheen=pow(max(0.,dot(N,normalize(L+V))),23.);
        float stripe=pow(max(0.,dot(N,normalize(fill+V))),19.);
        vec3 silver=mix(vec3(.52,.76,1.),vec3(1.,.69,.38),warmth);
        vec3 bright=vec3(1.,.65,.357);
        vec3 pigment=dye;
        if((stage==6.||stage==8.)&&tm<166.4 && (mat==160||mat==163||mat==164)&&dye.g<.12)
            pigment=vec3(.118,.41,.39);
        vec2 cloth=vec2(local.x+local.z*.75,local.y);
        vec3 shade=vec3(.246,.232,.269)+vec3(1.,.78,.56)*faceLight*.86+silver*backFill*.81;
        col=pigment*shade+silver*(.08*backFill+.12*stripe)+bright*.11*sheen;
        if(mat==160||mat==162||mat==163||mat==164||mat==194||mat==195||mat==214||mat==215||mat==216||mat==229||mat==236){
            float freq=(mat<190?27.:9.);
            vec2 p=cloth*freq;
            p.x+=.5*mod(floor(p.y),2.);
            vec2 f=fract(p)-.5;
            float flower=cos(6.*atan(f.y,f.x));
            float d=length(f);
            float ring=abs(.195+.057*flower-d);
            float floss=(1.-smoothstep(.013,.061,ring))+.50*exp(-d*d*319.);
            if(mat==214||mat==215||mat==229){
                vec3 q=normalize(cross(dFdx(world),dFdy(world)));
                float light=pow(abs(dot(q,normalize(vec3(-.85,.33,.17)))),.75);
                col=dye*(.39+light*.93)+(.48*bright)*pow(light,4.);
            }
            if(mat==214||mat==215){
                float twill=.49+.24*cos(local.y*1810.)+.21*cos(local.x*1510.+local.y*230.);
                float ridge=.5+.48*cos(local.x*9.3+local.y*4.1+tm*2.8);
                col=(dye*(.36+.83*ridge)+vec3(.65,.27,.19)*pow(ridge,11.))*(.81+.24*twill+.06*noise(local.xy*780.));
                floss*=.19;
            }
            col+=vec3(.28,.17,.073)*floss*(.14+.49*faceLight+.60*stripe);
            col*=.96+.082*noise(cloth*858.);
            if(mat==194||mat==195){
                col*=.58+.37*cos(local.x*44.);
                col+=vec3(.14,.064,.031)*pow(sin(local.x*44.)*.5+.5,4.);
            }
            if((mat==214||mat==215)&&wineStain>0.){
                float dist=length((local.xy-vec2(.03,1.02))*vec2(.91,1.55))+.102*fb(local.xy*15.);
                col*=1.-.74*smoothstep(dist,dist+.10,wineStain*.86);
            }
            if(mat==229){
                vec2 q=(local.xy-vec2(.012,1.04))*vec2(1.23,1.);
                float r=length(q)+.075*fb(q*36.)+.022*noise(q*145.);
                col*=1.-.64*smoothstep(r,r+.085,pow(blueWet,.42)*.58);
            }
        }else if(mat==161||mat==165||mat==166){
            col=pigment*(vec3(.20,.18,.205)+vec3(.86,.70,.52)*faceLight+silver*backFill*.77);
            col+=bright*.057*sheen+silver*.18*stripe;
            if(mat==165||mat==166)col+=pigment*vec3(.47,.37,.29)+vec3(.12,.081,.041)*pow(max(0.,dot(N,normalize(vec3(-.51,.51,.76)))),3.);
            if(mat==161 && dye.r<.24){
                float wave=sin((local.x-.82*local.y+.23*local.z)*2410.);
                col+=silver*(.07+.041*wave)*pow(backFill,2.)+bright*.05*wave*sheen;
            }
            if(mat==161 && dye.r>.65){
                float rouge=exp(-pow((local.y-.128)/.018,2.)-pow((local.x-.042)/.029,2.));
                col+=vec3(.082,-.02,-.014)*rouge;
                col+=vec3(.27,.158,.093)*max(0.,dot(N,normalize(vec3(.77,.29,.311))));
            }
        }else if(mat==171){
            float strand=noise(vec2(local.x*382.+1.4*sin(local.y*3.),local.y*3.));
            vec4 design=texture(nacre,(local.xy-vec2(0.,-.30))/.75+.5);
            vec3 timber=vec3(.83,.486,.226)*(.83+.25*strand);
            col=mix(timber,design.rgb,design.a)*(.48+.86*faceLight)+bright*.094*sheen;
            if(stage==4.){
                float wet=smoothstep(-.25,.18,progressFrost*1.73-.46-local.y-.68*fb(local.xy*26.));
                col=mix(col,silver*(.48+.56*fb(local.xy*34.)),wet*.85);
            }
        }else if(mat>=180&&mat<=183)col=vec3(.71,.47,.20)*shade+bright*(.67*sheen+.24*beat)+silver*stripe;
        else if(mat==221||mat==168 || (mat>=210&&mat<=213)){
            vec3 n=mat>=210&&mat<=213?normalize(cross(dFdx(world),dFdy(world))):N;
            col=env(reflect(-V,n))*.68+vec3(.255,.354,.479)+.58*stripe+.37*rim;
        }else if(mat>=400||mat==167||mat==223||mat==225){
            vec3 ref=reflect(-V,N);
            float band=exp(-pow((ref.x+.53)/.33,2.));
            float strip=exp(-pow((ref.x-.78)/.084,2.));
            col=dye*(.25+band*.84+strip*1.01)+env(ref)*.36+bright*.46*sheen;
            if(mat>=400){
                vec2 t=vec2(atan(local.z,local.x)*2.86,local.y*9.);
                vec2 f=fract(t)-.5;
                float scroll=abs(length(f)-.27-.067*cos(5.*atan(f.y,f.x)));
                col+=vec3(.47,.299,.092)*(1.-smoothstep(.02,.061,scroll));
                col+=vec3(.717,.48,.155)*exp(-pow(sin(local.y*28.)/.071,2.));
                float crack=abs(sin(atan(local.z,local.x)*3.+local.y*16.+fb(local.xy*58.)*2.));
                col+=vec3(1.,.81,.53)*exp(-crack*59.)*crackLine;
            }
        }else if(mat==222){
            vec2 p=(local.xy-vec2(0,1.05))/.365;
            vec2 st=vec2(.505,.5)+vec2(-.23,.49)*p;
            col=texture(windowTex,st).rgb*(.75+.135*fb(p*25.))+vec3(.13,.066,.015)*(.29+.39*sheen);
        }else if(mat==226){
            vec2 p=vec2((local.x+1.2)/2.4,.5-local.z/1.12);
            vec4 ink=texture(manuscript,p);
            float done=smoothstep(-.025,.019,p.x-1.+penProgress*1.06);
            col=dye*(.89+.09*noise(local.xz*314.)+.13*fb(local.xz*14.))*(.73+.33*exp(-pow(local.x-.39,2.)));
            col=mix(col,ink.rgb,ink.a*done);
        }else if(mat==233){
            vec2 p=local.xy*vec2(9.,4.);
            vec2 f=fract(p);
            float cell=step(.084,f.x)*step(.041,f.y)*step(.046,abs(f.y-.51));
            float slat=stage==6.||stage==8.?(.12+.48*exp(-pow((world.x+.54)/1.29,2.))):1.;
            col=mix(vec3(.281,.194,.151),vec3(1.13,.615,.259),.31+warmth*.69)*(.12+.88*cell)*slat;
        }else if(mat==234||mat==198)col=vec3(2.13,1.03,.338)*(.66+.34*dot(N,V));
        else if(mat==235)col=dye*(.51+.19*noise(local.xz*vec2(55.,7.)))+bright*(exp(-local.x*local.x*1.5)*.092+.09*sheen);
        else if(mat==231)col*=.72+.19*sin(local.x*62.)+.14*cos(local.z*91.);
        else if(mat==218)col=dye*(.72+.53*abs(dot(N,L)))+bright*.18*sheen;
        else if(mat==244)col=dye*shade+silver*.43*stripe+bright*.47*sheen;
        else if(mat==245)col=vec3(.84,.599,.226)+silver*.41*sheen;
        else if(mat==241)col=dye*(.66+.38*faceLight)*(.87+.23*noise(local.xy*73.));
        if(mat==243){
            vec2 label=vec2(mod(local.x-.34+.235,.47)-.235,mod(local.y-.66+.188,.376)-.188);
            label=label/vec2(.10,.115)+.5;
            vec2 uv=vec2(label.x/7.,label.y/104.);
            float ink=texture(lettering,uv).a;
            col=mix(vec3(.83,.563,.255),vec3(.136,.049,.021),ink);
        }
        if(mat==249)col*=.38;
        if((stage==6.||stage==8.) && mat>=230){
            float pool=exp(-pow((world.x+.06)/1.83,2.));
            col*=.38+.69*pool;
        }
        if(mat==237||mat==238){
            float weather=noise(vec2(local.x*150.+sin(local.y*8.),local.y*4.));
            float seam=abs(fract(local.x*5.1)-.5);
            col*=.78+.40*weather;
            col*=1.-.53*smoothstep(.48,.494,seam);
            if(dye.g>.27)col+=bright*sheen*.67+silver*stripe*.51;
        }
        if(mat>=230&&mat<=243){
            float fog=1.-exp(-.041*max(0.,-world.z-3.));
            col=mix(col,mix(vec3(.438,.526,.678),vec3(.827,.474,.272),warmth),fog);
        }
    }
