uniform float stringPush, stopAt;
uniform vec3 gravity[5];
uniform vec3 train[76];
void acting(int tag,inout vec3 p,inout vec3 n){
    if(tag<190||tag==221){
        mat4 b=playerBones[0];
        if(tag>=170){
            if(tm>46.45 && tm<47.4 && p.x>.082 && p.y>=2.349 && p.y<2.451){
                float a=-.81+.84*smoothstep(46.55,46.85,tm)+.23*smoothstep(46.93,47.07,tm);
                vec2 origin=vec2(2.4,-.03);
                p.yz=origin+rot(a)*((p.yz-origin)*vec2(1.12,.70));
                n.yz=rot(a)*n.yz;
            }
            if(tag>=180&&tag<184)p.x+=shakes[tag-180]*min(1.,max(0.,(p.y+.92)*2.7))*max(.0,1.-smoothstep(-.4,1.4,p.y));
            if(tag==182)p.x+=stringPush*clamp(min((p.y+.9)/(stopAt+.9),(2.4-p.y)/(2.4-stopAt)),0.,1.);
            if(tag==221){
                float frost=smoothstep(-.21,.23,progressFrost*1.6-.1-(p.y+.8));
                p.z=.082+(p.z-.082)*frost;
                if(frost<.04)p.z-=.14;
            }
            b=playerBones[2];
        }else if(tag==161||tag==167||tag==168||tag==169){
            b=playerBones[1];
            if(tag==169){
                float u=1.-smoothstep(-.11,.157,p.y);
                p.z+=u*(.043*sin(tm*2.35+p.y*11.)+.033);
                p.x-=u*(.026+.017*sin(tm*2.72+p.y*14.));
            }
            if(tag==168){
                p.y-=.079*cheek;
                p.z*=1.-cheek*.47;
                p.x+=.009;
            }
        }else if(tag==162){
            float u=clamp(-p.x*1.63,0.,1.);
            p.y+=u*(.09*sin(tm*2.8+p.x*8.)+.074);
            p.z+=u*.076*sin(tm*1.3+p.x*8.);
        }else if(tag==163||tag==164){
            int i=tag==163?3:6;
            float w=smoothstep(.176,.31,-p.y);
            b=playerBones[i]*(1.-w)+playerBones[i+1]*w;
        }else if(tag==165||tag==166){
            if(tag==165)p.z+=.014*sin(tm*22.+p.x*165.)*smoothstep(.04,.113,-p.y)*(.22+.64*beat);
            b=playerBones[tag==165?5:8];
        }
        vec3 old=p;
        p=(b*vec4(p,1.)).xyz;
        n=mat3(b)*n;
        if(tag==160&&old.y<.0){
            p.y-=smoothstep(.0,.30,-old.y)*max(0.,playerBones[0][3].y-.73);
        }
    }else if(tag==194||tag==195){
        float loose=clamp(1.79-p.y,0.,1.2);
        p.x+=(tag==194?-1.:1.)*(curtainGap-.31)*(.68+.39*loose);
        p.z+=.058*loose*sin(tm*2.+p.x*5.+p.y*3.);
    }else if(tag>=196&&tag<=198){
        p+=visitorShift;p.y+=.012*sin(tm*1.39);
    }else if(tag==270||tag==271){
        int k=int(p.x+.5);
        float u=float(k)/37.;
        float a=tm*3.45-u*6.4+float(tag);
        p=train[(tag-270)*38+k]+vec3(.025*sin(a),.063*cos(a),.061*sin(a))*p.y;
    }else if(tag==316 || tag==317){
        if(tag==316){
            float reveal=1.-smoothstep(194.13,197.57,tm);
            float edge=1.-smoothstep(.03,.239,abs(p.z));
            p.y+=reveal*.85*(.313-p.y)*edge;
        }
        p.z+=.017*sin(tm*3.+p.y*19.)*(.316-p.y);
        p=(playerBones[1]*vec4(p,1.)).xyz;n=mat3(playerBones[1])*n;
    }else if(tag==315){
        if(tm>146.72){
            vec3 attach=vec3(-.141,-.066,.080)+vec3(rot(-.43)*p.xy,p.z);
            p=(playerBones[2]*vec4(attach/.248,1.)).xyz;
            n=mat3(playerBones[2])*n;
            return;
        }
        p=(playerBones[5]*vec4(p,1.)).xyz;n=mat3(playerBones[5])*n;
    }else if(tag>=310&&tag<=314){
        int index=tag-310;
        float y=index<3?.239+.003*float(index):.102;
        float drop=max(0.,y-p.y);
        mat4 head=playerBones[1];
        p=(head*vec4(p,1.)).xyz+drop*(gravity[index]+head[1].xyz);
        n=mat3(head)*n;
    }else if(tag>=400){
        float index=float(tag-400);
        float angle=6.283185*(mod(index,17.)+.5)/17.;
        float h=(floor(index/17.)+.5)*.12;
        vec3 dir=vec3(cos(angle),0.,sin(angle));
        vec3 pivot=dir*.154+vec3(0.,h+.32,0.);
        float variation=fract(sin(index*19.613)*164.12);
        float age=max(0.,burstTime-abs(h-.44)*.124);
        p-=pivot;
        mat2 r=rot(age*(variation-.45)*12.);
        n.xy=r*n.xy;p.xy=r*p.xy;
        p+=pivot+dir*age*(.57+variation*2.28);
        p.y+=age*(.19+variation*1.48+h*.65)-age*age*2.36;
    }else if(tag>=210&&tag<=213){
        float layer=float(tag-210);
        float a=atan(p.x,p.z);
        float b=burstTime;
        float h=p.y;
        float speed=.661+.302*layer+.293*sin(3.*a+layer)+.142*sin(11.*a);
        float r=.016+b*speed*(.091+h);
        p.xz*=r;
        float spikes=pow(.5+.5*cos(9.*a+layer+sin(a*4.)),3.);
        p.y=.58+h*b*(.65+1.82*spikes+layer*.19)-b*b*2.151;
        if(b<.012)p.y=-1.;
    }else if(tag==214||tag==215||tag==322||tag==323){
        float s=(tag==214||tag==322)?-1.:1.;
        float freeEnd=exp(-abs(p.x)*.61);
        float u=max(0.,tm-129.407-.106*(1.26-p.y));
        float tear=1.-exp(-u*3.6);
        if(tag>=322 && u<=0.)p.z-=.18;
        p.z+=2.65+.055*sin(tm*2.8+p.x*6.4+p.y*2.)+.013*sin(p.x*14.+tm*4.);
        p.x+=s*tear*(1.58+.19*p.y);
        p.y+=s*tear*.29*freeEnd;
        p.z+=tear*freeEnd*.30*cos(p.y*7.+tm*5.);
    }else if(tag==216){
        float u=p.x*1.23+tm*3.21+p.z*1.89;
        p.y+=.40*sin(u)+.11*sin(u*1.8);
        p.z+=.23*cos(u);
        p.y+=.74;
    }else if(tag==219||tag==220){
        if(tag==220){
            float s=sign(p.z);
            float span=max(0.,abs(p.z)-.027);
            float a=1.27*sin(tm*14.1-span*4.);
            p.y+=span*sin(a);p.z=s*(.027+span*cos(a));
        }
        p.xy=rot(.174*cos(tm*3.17))*p.xy;
        p+=birdAt;
    }else if(tag==225){
        p.xy-=vec2(0,1.);
        p.yz=rot(-.16+.43*sin(tm)) *p.yz;
        p.xz=rot(.51*sin(tm*.95))*p.xz;
        if(pos.x<-.12&&pos.y<1.){
            p.xy=rot(tornPin*.9)*p.xy;
            p.x-=.098*tornPin;
            p.y-=.31*tornPin;
        }
        p.y+=1.;
    }else if(tag==228)p+=penAt;
    else if(tag==229)p.z+=.011*sin(p.x*12.-tm*1.91);
    else if(tag==236)p.x+=.071*sin(tm*1.82+p.y*1.1);
    else if(tag==237||tag==238){
        if(tm<58. || (tm>=188.45 && tm<=193.64)){
            p.z-=.46;
            p.x+=(tag==237?-1.:1.)*gateOpen;
            return;
        }
        float s=tag==237?-1.:1.;
        p.x-=s*1.816;p.xz=rot(gateOpen*s*1.21)*p.xz;p.x+=s*1.816;
        n.xz=rot(gateOpen*s*1.21)*n.xz;
    }else if(tag==239)p.x+=p.y*p.y*.016*sin(tm*1.64+pos.x*2.1);
    else if((tag>=240&&tag<=243)||tag==246){
        if(tag==241)p.z+=.072*sin(p.x*1.12+tm+p.y);
        p+=merchantShift;
        p.y+=.014*sin(tm*1.12+p.x);
    }else if(tag==244){
        p.xy=rot(-.84*liquid)*p.xy;
        n.xy=rot(-.84*liquid)*n.xy;
        p+=vec3(-.14+liquid*.179,1.202-.096*liquid,-.065+.079*liquid);
    }else if(tag==245&&liquid<.91)p.y-=3.;
}
void gallop(inout vec3 p,inout vec3 n){
    float i=horseIndex;
    float t=tm-116.814;
    float phase=t/.682-i*.23;
    float g=phase*6.283185;
    float bob=.058+.070*cos(g-4.);
    if(p.y<1.06 && mat==60){
        bool front=p.x>.012;
        float cycle=fract(phase-(front?0.:.44)-(p.z<0.?.12:0.));
        float lower=1.-smoothstep(.04,1.10,p.y);
        float swing=clamp((cycle-.265)/.735,0.,1.);
        float lift=pow(max(0.,sin(PI*swing)),1.12);
        float x=.47-3.41*cycle+3.41*swing*swing*(3.-2.*swing);
        float knee=exp(-pow((p.y-.53)/.24,2.));
        p.x+=x*lower+(front?.21:-.14)*knee*lift;
        p.y+=lower*((front?.49:.37)*lift-bob-.008);
    }
    float a=-.36+.123*sin(g);
    float m=smoothstep(.37,.85,p.x)*smoothstep(1.,1.43,p.y);
    p.xy=rot(a*m)*(p.xy-vec2(.47,1.22))+vec2(.47,1.22);
    if(mat==63){float w=max(0.,1.21-p.y);p.x-=.69*w;p.y+=w*(.39+.089*sin(g+4.*w));}
    p.y+=bob;
    if(mat==66){p.x+=.37*max(0.,p.y-1.52);p.y-=.04+.028*cos(g);}
    if(mat==67)p.y+=.145*sin(g+p.x*6.)*clamp(-p.x,0.,1.);
    p.x+=t*5.-i*2.53;
    p.z-=mod(i*1.56,3.97);
}
