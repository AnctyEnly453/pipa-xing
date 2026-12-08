if(mat>=720){
        mat4 b=joints[2];
        if(mat==720){
            float span=articulation.x-articulation.y;
            float amount=mix(witnessEyes.z,1.,witnessEyes.w);
            float mask=exp(-pow(abs(p.y-.145)/.011,2.))*exp(-pow(abs(abs(p.z)-.030)/.015,4.))*smoothstep(.04,.053,p.x);
            p.y-=clamp(p.y-articulation.y,0.,span)*amount*mask;
            p.x+=.002*amount*mask;
            if(p.y<.032){float r=length(p.xz);p.xz*=min(1.,.046/max(.00001,r));}
        }
        p.y+=.014;
        p=(b*vec4(p,1.)).xyz;
        surface=mat3(b)*surface;
    }else if(mat>=700){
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
            if(mat==700||mat==703){
                vec3 base=express(p,articulation.xy);
                if(mat==700 && p.x>.018 && p.y<.115){
                    vec3 ex=vec3(1.,0.,0.);
                    vec3 dy=(express(p+vec3(0,.0002,0),articulation.xy)-base)/.0002;
                    vec3 dz=(express(p+vec3(0,0,.0002),articulation.xy)-base)/.0002;
                    surface=normalize(mat3(cross(dy,dz),cross(dz,ex),cross(ex,dy))*surface);
                }
                p=base;
                if(role==5 || role==6){
                    p+=mouthKey*expressionCue.x+cheekKey*delight*.47;
                    p.y+=.0042*expressionCue.y*exp(-pow((p.y-.16)/.012,2.))*smoothstep(.024,.043,p.x);
                }
            }
            if(mat==700||mat==701||mat==703){
                float soften=.0022*tanh((abs(p.z)-.030)*122.);
                p.y-=soften*exp(-pow(abs(p.y-.145)/.016,2.))*smoothstep(.021,.047,p.x);
            }
            if(mat==700){
                // At the base of the throat the rotation comes from the chest.
                // Retain the actual anatomical jaw and upper neck as one mesh.
                float neck=1.-smoothstep(.002,.065,p.y);
                neck*=1.-smoothstep(.014,.036,p.x)*smoothstep(.039,.050,p.y);
                mat4 lower=playerBones[0];
                lower[3]=playerBones[0]*vec4(-.021,.481,0.,1.);
                b=b*(1.-neck)+lower*neck;
                float widen=1.-smoothstep(-.005,.044,p.y);
                p.x+=.026*neck;
                vec2 radial=p.xz-vec2(-.018,0.);
                float original=length(radial);
                float bound=.044+.020*widen;
                float keep=mix(original,min(original,bound),neck);
                p.xz=vec2(-.018,0.)+radial*(keep/max(original,.0001));
                p.y-=.022*widen;
                p.x-=.0037*exp(-pow(abs(p.y-.087)/.012,2.))*smoothstep(.045,.067,p.x);
            } if(mat==702)p.y+=.0025*cos((abs(p.z)-.029)*120.)+.002;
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

