if(stage>=12.){
    float day=step(stage,13.);
    vec3 sun=normalize(vec3(.61,.73,.33));
    float key=max(.0,dot(sun,N));
    float edge=max(.0,dot(normalize(vec3(-.71,.31,-.44)),N));
    float sha=occlusion(world);
    vec3 light=(vec3(.43,.39,.43)+vec3(.25,.25,.20)*day)+vec3(1.,.87,.63)*key*.53*sha+vec3(.50,.65,.86)*edge*.41;
    float fleck=noise((world.xy+world.z)*107.);
    if((mat==160||mat==163||mat==164||mat==340)&&role>0){
        vec2 coords=vec2(local.z+local.x*.44,local.y);
        vec2 t=coords*19.;t.x+=.5*floor(t.y);
        vec2 f=fract(t)-.5;
        float petal=cos(5.*atan(f.y,f.x));
        float brocade=exp(-abs(length(f)-.211-.051*petal)*51.);
        vec3 shade=dye;
        if(dye.g<.16)shade=costume*(.78+.38*dye.r);
        if(mat==160){
            float cut=local.y-.309-1.78*abs(local.z+.013);
            float fold=local.y-.438+.66*local.z;
            if(cut>0.)shade=mix(costume,vec3(.982,.837,.655),.8);
            if(cut>.026)shade=vec3(.897,.716,.539)+.063*costume;
            if(cut>.026 && abs(fold)<.009)shade=costume*.91;
            if(cut>-.012&&cut<0.)shade=vec3(.944,.553,.214);
            if(local.y>.475)shade=mix(costume,vec3(.982,.86,.708),.72);
        }
        col=shade*light+vec3(.58,.35,.162)*brocade*.36+vec3(.287,.19,.116)*spec;
        col*=.97+.056*fleck;
        if(role==2 && stage==16. && tm>175.68 && mat==340) {
            float time=tm-175.68;
            float down=smoothstep(0.,.58,time);
            vec2 dp=local.zy-vec2(-.081,.132-down*.115);
            float wet=length(dp/vec2(.062,.135))+fb(local.zy*132.)*.36;
            float drip=abs(dp.x+.017*sin(dp.y*31.));
            float width=.011*smoothstep(-.15*down-.04,-.02,dp.y);
            float shape=max(1.-smoothstep(down,down+.074,wet),exp(-pow(drip/(width+.00001),2.))*step(dp.y,0.)*step(-.227*down,dp.y));
            col*=1.-.49*shape;
        }
    }
    if(mat==700){
        if(role>=4 && role<=7){
            float z=abs(local.z), y=local.y;
            float front=smoothstep(.008,.044,local.x);
            float key=smoothstep(-.52,.83,dot(N,normalize(vec3(.88,.43,.19))));
            vec3 skin=vec3(.906,.728,.625)*(.43+.5*key);
            float mustache=bell2((y-.097+z*.35)/.0043)*(1.-smoothstep(.016,.03,z));
            float brow=bell2((y-.159-.003*sin(z*86.))/.0031)*bell2((z-.031)/.018);
            float beard=(1.-smoothstep(.057,.077,y))*(1.-smoothstep(.017,.032,z));
            float lip=bell2((y-.087)/.0048)*(1.-smoothstep(.012,.024,z));
            skin=mix(skin,vec3(.43,.218,.182),lip*.61);
            skin=mix(skin,vec3(.146,.104,.074),front*(brow*.93+mustache*(role==5?.233:.68)+.39*beard));
            skin+=vec3(.041,.019,.012)*bell2((y-.127)/.018);

            col=mix(col,skin,.94);

            col+=vec3(.015,.011,.009);
            if(role==4){
                float brow=bell2((local.y-.159)/.0039)*bell2((abs(local.z)-.029)/.019);
                col=mix(col,vec3(.33,.296,.24),brow*.38);
            }
        }
        if(role==3 || role==4){
            float z=abs(local.z);
            float age=bell2((local.y-.133+.08*z)/.0013)*bell2((z-.033)/.018);
            age+=bell2((z-(.016+(.11-local.y)*.33))/.0014)*bell2((local.y-.097)/.013);
            col*=1.-age*.11;
        }
        // Smile follows the raised corners; a glimpse of teeth for the shared laugh.
        float grin=smoothstep(.76,1.,delight)*.47;
        if(role==3||role==8){
            col=col*.84+.16*vec3(.873,.692,.591);
        }
        float width=abs(local.z)/.018;
        float mouth=bell2((local.y-.088)/(.0012+.0018*grin))*(1.-smoothstep(.54,1.,width))*step(.022,local.x);
        col=mix(col,vec3(.284,.09,.077),mouth*grin);
        col+=vec3(.65,.57,.49)*grin*mouth*bell2((local.y-.089)/.0011);
    }
    if(mat==700||mat==705||mat==706)col+=vec3(.019,.013,.008)*day;
    if(mat==700){
        float jaw=(1.-smoothstep(.026,.052,local.y))*smoothstep(-.037,.018,local.x);
        col*=1.-.14*jaw;
    }
    if(mat==341)col=dye*light;
    if(mat==342)col=dye*light+rim*vec3(.22,.15,.09);
    if(mat==169 && role==3)col+=.106*vec3(.88,.91,1.)*(.5+.5*sin(local.z*1943.));
    if(mat>=350&&mat<=376){
        col=dye*light;
        if(mat==350||mat==354)col*=.87+.148*noise(vec2(local.x*9.,(local.z+local.y)*181.))+.049*fleck;
        if(mat==352)col+=vec3(.44,.62,.65)*spec;
        if(mat==353)col+=vec3(.149,.11,.07)*key;
        if(mat==355)col*=.87+.12*cos(local.x*9.);
        if(mat==356||mat==358){
            vec2 t=world.xz*vec2(1.67,mat==358?5.6:3.4);
            t.x+=.5*floor(t.y);
            vec2 d=.5-abs(fract(t)-.5);
            float tile=smoothstep(.004,.018,min(d.x,d.y));
            col*=mix(.57,1.,tile)*(.86+.13*noise(floor(t))+.08*fleck)*(.67+.33*sha);
        }
        if(mat==357||stage==13.){
            float leaf=fb(vec2(world.x,world.y)*4.3+vec2(-tm*.067,world.z));
            col*=.67+.46*smoothstep(.33,.54,leaf);
        }
        if(mat==359||mat==376){
            vec2 p=mat==359?local.xy:vec2(local.x*7.,(local.y-.12)*8.);
            for(int i=0;i<4;i++){
                float h=float(i);
                float peak=.37+.17*h+.38*fb(vec2(p.x*4.5+h*3.,h))+.22*cos(p.x*3.6+h);
                col=mix(col,vec3(.106,.279,.244)+.039*h,.32*(1.-smoothstep(peak-.043,peak,p.y)));
            }
            col+=.033*fleck;
            if(mat==376)col=mix(col,vec3(.9,.32,.18),1.-smoothstep(.016,.018,length(local.xy-vec2(.032,.251))));
        }
        if(mat>=360&&mat<=362){
            float x=mat==360?(local.x<-12.?-15.93:local.x<-1.?-4.83:6.87):mat==361?(local.x<-8.?-11.93:-1.72):(local.x<-4.?-7.93:1.30);
            vec2 st=vec2((local.x-x)/.302+.5,(local.y-1.71)/.84+.5);
            float label=texture(shopSigns,vec2((clamp(st.x,0.,1.)+float(mat-360))/3.,st.y)).r;
            col=mix(col,vec3(.16,.09,.054),label*.93);
        }
        if(mat==363||mat==364){col=dye*(.6+.33*cos(local.x*11.))+.14*spec;}
        if(mat>=366&&mat<=369){
            float silk=.5+.5*cos(49.*local.x+local.y*7.);
            col=dye*(.46+.40*silk)+vec3(.69,.38,.19)*pow(silk,8.)*.25;
            vec2 q=fract(local.xy*22.+vec2(.5*floor(local.y*22.),0))-.5;
            col+=vec3(.23,.107,.047)*exp(-abs(length(q)-.19-.05*cos(5.*atan(q.y,q.x)))*52.);
            col+=vec3(.35,.227,.114)*smoothstep(.95,.99,cos((local.y+local.x*.21)*169.))*.14;
        }
        if(mat==370||mat==371){
            vec3 ref=reflect(-V,N);
            float l=.31+.78*bell2((ref.x+.46)/.37)+.8*bell2((ref.x-.71)/.149);
            col=dye*l+spec*.64;
            if(mat==371)col+=.13*pow(abs(cos(13.*atan(local.z,local.x)+local.y*36.)),7.);
        }
        if(mat==372||mat==373||mat==374){
            if(mat==373 && tm<175.517+local.x)discard;
            vec3 n=mat==373?normalize(cross(dFdx(world),dFdy(world))):N;
            vec3 R=reflect(-V,n);
            col=vec3(.663,.174,.086)*(.54+.57*abs(n.y))+.76*vec3(1.,.79,.59)*bell2((R.y-.27)/.109);
        }
        if(mat==375)col=dye*(.78+.16*sin(length(local.yz)*1634.));
    }
    float dist=length(eye-world);
    if(stage==14.&&role>0 && world.z>3.52)col*=.50;
    if(stage==14.&&mat==233)col*=.61;
    if(stage==16.&&world.z<-.87&&role>0)col*=.70;
    if(day>.5)col=mix(col,vec3(.977,.828,.625),1.-exp(-.039*max(.0,dist-2.1)));
}
