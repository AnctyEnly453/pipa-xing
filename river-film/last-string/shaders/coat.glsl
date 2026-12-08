if((mat>=60&&mat<70)||(mat>=120&&mat<160)){
        vec3 reflected=normalize(vec3(.67,.25,-.46));
        vec3 street=normalize(vec3(-.72,.45,.43));
        float warmKey=max(0.,dot(N,street));
        float contour=pow(1.-max(0.,dot(V,N)),2.6);
        float amber=max(0.,dot(N,normalize(fire)));
        float fill=max(0.,dot(N,reflected));
        float lightFall=.39+.68*exp(-length(fire)*.41);
        vec3 body=dye;
        if(mat<70){
            if(mat==60){
                float sock=1.-smoothstep(.21,.67,local.y);
                float nose=smoothstep(1.16,1.31,local.x);
                body=mix(body,vec3(.105,.079,.071),max(sock,nose));
                float stripe=exp(-pow((local.z-.012*sin(local.x*22.))/.03,2.));
                stripe*=smoothstep(1.,1.04,local.x)*(1.-smoothstep(1.24,1.30,local.x))*smoothstep(.06,.11,local.x+local.y-2.60);
                body=mix(body,vec3(.72,.63,.47),stripe*.89);
                body*=.92+.12*noise(vec2(local.x+local.z,local.y)*vec2(170.,349.));
                if(local.y<.085)body=vec3(.102,.079,.062);
            }
            if(mat==65){
                vec2 stitch=vec2(local.x,local.y)*25.;
                float bud=length(fract(stitch)-.5);
                body+=vec3(.23,.11,.049)*(1.-smoothstep(.055,.19,abs(bud-.244)));
            }
        }
        col=body*(vec3(.22,.25,.32)+vec3(.96,.76,.51)*warmKey*lightFall+vec3(.93,.47,.18)*amber*.87+cool*fill*.79);
        vec3 mid=normalize(street+V);
        float polish=pow(max(0.,dot(N,mid)),15.);
        col+=warm*(.24*polish*lightFall+.36*pow(amber,3.)*lightFall)+cool*(.17*fill*fill+.075*contour);
        col*=.43+.17*visibility;
        vec3 edgeDir=normalize(vec3(-.64,.61,-.80));
        float sheen=max(0.,dot(N,normalize(edgeDir+V)));
        float edgeLight=max(0.,dot(N,edgeDir));
        float coolSide=pow(max(0.,dot(N,normalize(vec3(.75,.31,-.66)+V*.18))),2.1);
        col+=vec3(.78,.432,.173)*(pow(edgeLight,1.29)*.93+.32*pow(sheen,23.))*visibility;
        col+=vec3(.34,.48,.67)*coolSide*.71;
        if(mat==60){
            float dapple=noise((local.xy+local.z*.58)*25.)+.28*noise(local.xy*136.);
            col*=.80+.32*dapple;
            col+=vec3(.36,.182,.093)*pow(max(0.,dot(N,normalize(vec3(-.36,.83,.32)))),11.)*visibility;
        }
        if(mat<70&&stage>3.5){
            float mist=exp(-max(0.,world.y)*1.24)*.29+.14*clamp(-world.z/8.,0.,1.);
            col=mix(col,vec3(.362,.45,.561),mist);
        }
        if(mat==121&&tm>=312.99){
            float wet=length((world.xy-vec2(-.067,1.53))*vec2(1.56,1.))+.037*fb(local.xy*42.);
            col*=1.-.57*(1.-smoothstep(.076,.116,wet));
        }
        if(mat>=120){
            int part=(mat-120)%20;
            if(part==2||part==9||part==10){
                col-=warm*.025*polish*lightFall;
                col+=vec3(.080,.056,.044)*warmKey;
                if(dye.r>.43&&part==2){
                    col*=.91;
                    col+=vec3(.22,.105,.043)*pow(max(0.,dot(N,normalize(vec3(.976,.06,-.31)))),4.);
                }
            }else if(part==1||part==3||part==4||part==7||part==8||part>=11){
                col-=warm*.016*polish*lightFall;
                vec2 fabric=vec2(local.x+.87*local.z,local.y);
                vec2 v=fabric*17.;
                v.x+=.5*mod(floor(v.y),2.);
                v=fract(v)-.5;
                float rosette=.20+.049*cos(atan(v.x,v.y)*6.);
                float ink=1.-smoothstep(.012,.077,abs(length(v)-rosette));
                col+=vec3(.109,.080,.052)*ink*(.24+.65*warmKey)*smoothstep(.15,.29,dye.b);
                col*=.95+.08*noise(fabric*320.);
            }
            
        }
    }
    if(mat==50||mat==51){
        // Soft contact where the hooves and boots meet the damp boards.
        vec2 a=world.xz-joints[5][3].xz;
        vec2 b=world.xz-joints[8][3].xz;
        float ao=exp(-dot(a,a)*22.)*exp(-3.*abs(world.y-joints[5][3].y));
        ao+=exp(-dot(b,b)*22.)*exp(-3.*abs(world.y-joints[8][3].y));
        vec2 h=(world.xz-mountAt.xz)/vec2(1.03,.48);
        col*=.311+.689*visibility;
        col*=1.-clamp(.58*ao+.52*exp(-dot(h,h)),0.,.72);
        col+=warm*pow(max(0.,dot(reflect(-V,N),light)),15.)*.13;
    }
