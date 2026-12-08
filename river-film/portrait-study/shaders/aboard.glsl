if(mat>=700){
        mat4 b;
        if(mat==705||mat==706){
            
            int side=mat==705?0:1;
            int offset=side*16;
            mat4 flex=(1.-articulation.z)*digits[offset+int(articulation.x)]+articulation.z*digits[offset+int(articulation.y)];
            b=playerBones[side==0?5:8]*flex;
            // Blend the wrist into the forearm running inside the cuff.
            if (p.x<.021) {
                float a=1.-smoothstep(-.038,.020,p.x);
                vec3 proximal=-normalize(playerBones[side==0?4:7][1].xyz);
                vec3 axis=normalize(mix(b[0].xyz,proximal,a));
                vec3 width=normalize(b[1].xyz-dot(b[1].xyz,axis)*axis);
                b[2].xyz=cross(axis,width);
                b[1].xyz=width;
                b[0].xyz=axis;
                p.yz*=1.-.25*a;
            }
        }else{
            b=playerBones[1];
            if(mat==700){
                // Relax the corners of the mouth on the held breath.
                float exhale=exp(-pow(abs(tm-50.38)/.70,2.));
                p.y+=.0014*exhale*smoothstep(.007,.019,abs(p.z))*exp(-pow(abs(p.y-.089)/.011,2.));
            }
            if(mat==700){
                float r=length(p.xz);
                float width=.039+.049*smoothstep(.027,.062,p.y);
                if(p.y<.062&&r>width)p.xz*=width/r;
                p.y-=.029*(1.-smoothstep(.003,.036,p.y));
                p.x-=.0037*exp(-pow(abs(p.y-.087)/.012,2.))*smoothstep(.045,.067,p.x);
            } if(mat==702)p.y+=.0025*cos((abs(p.z)-.029)*120.)+.002;
            if(mat==700||mat==703){
                float area=exp(-pow(abs(abs(p.z)-.030)/.017,4.))*smoothstep(.035,.055,p.x);
                float blink=pow(max(0.,cos(tm*1.91+.75*sin(.63*tm))),192.);
                if(tm>40.62&&tm<65.18){
                    blink=max(blink,.77*exp(-pow(abs(tm-44.23)/.33,2.)));
                    blink=max(blink,.88*exp(-pow(abs(tm-49.56)/.51,2.)));
                    blink=max(blink,.66*exp(-pow(abs(tm-58.28)/.52,2.)));
                }
                float dy=p.y-.143-.16*(abs(p.z)-.030);
                p.y-=dy*(.02+.96*blink)*area*exp(-pow(abs(dy)/.010,2.));
            }
        }
        p=(b*vec4(p,1.)).xyz;
        surface=mat3(b)*surface;
    }else if(mat>=250&&mat<270){
        // The vessel, upright timbers, rail and every hanging ring share one transform.
        if(mat>=255&&mat<=258){
            bool left=mat==255||mat==257;
            float fixedEdge=left?-1.16:1.30;
            float t=clamp((2.156-p.y)/1.63,0.,1.);
            float width=1.-.81*openDrape;
            p.x=fixedEdge+(p.x-fixedEdge)*(width-.093*openDrape*sin(t*3.14159));
            p.z+=t*t*(.06*sin(tm*2.15+pos.x*5.+t*2.)+.018*sin(tm*4.3+t*6.));
            p.x+=.022*t*t*sin(tm*2.1+pos.x*1.6);
        }
        p.y+=.018*sin(tm*1.39);
    }else

