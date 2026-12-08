uniform mat4 joints[30];
uniform vec3 mountAt, mountLoad;
uniform vec2 footOffset[4];

void dress(int mat,inout vec3 p,inout vec3 n){
    bool visitor=mat>=140;
    int start=visitor?15:0;
    int part=(mat-120)%20;
    mat4 skin=joints[start];
    float wind=sin(tm*3.1+p.y*7.6+p.z*3.7)+.26*sin(tm*7.71-p.y*12.);
    float hem=0.;
    if(part==1){
        float w=smoothstep(-.038,.117,-p.y);
        skin=(1.-w)*joints[start+1]+w*joints[start];
    }else if(part==2||part==13){
        skin=joints[start+2];
        if(part==13)p.y+=wind*.035*smoothstep(.105,.30,-p.x);
    }else if(part==3||part==4||part==11||part==12){
        int leg=(part==3||part==11)?3:6;
        float b=smoothstep(.32,.53,-p.y);
        skin=(1.-b)*joints[start+leg]+b*joints[start+leg+1];
        if((part==11||part==12)){
            float u=smoothstep(.015,.67,-p.y);
            float moving=visitor?.08:.28*exp(-pow((tm-9.83)/.30,2.))+.12*exp(-pow((tm-10.85)/.71,2.));
            p.x-=(.016+.036*wind+moving*.33)*u*u;
            p.y+=u*u*(.039*wind+moving*.5);
            hem=u*u;
        }else if(length(p.xz)>.084){
            hem=smoothstep(.11,.51,-p.y);
        }
    }else if(part==5 ||part==6){
        skin=joints[start+(part==5?5:8)];
    }else if(part==7||part==8){
        int arm=part==7?9:12;
        float b=smoothstep(.175,.352,-p.y);
        skin=(1.-b)*joints[start+arm]+b*joints[start+arm+1];
    }else if(part==9||part==10)skin=joints[start+(part==9?11:14)];
    p=(skin*vec4(p,1.)).xyz;
    p.x+=.017*hem*wind;
    n=mat3(skin)*n;
}
void mount(int mat,inout vec3 p,inout vec3 n){
    float weight=smoothstep(.46,1.17,p.y);
    float neck=smoothstep(.22,.95,p.x)*smoothstep(.98,1.32,p.y);
    float angle=-mountLoad.z*neck;
    mat2 rot=mat2(cos(angle),sin(angle),-sin(angle),cos(angle));
    vec2 anchor=vec2(.4,1.22);
    if(mat==63){
        float sweep=pow(1.-smoothstep(.29,1.28,p.y),1.8);
        p.x-=sweep*(.04+.14*exp(-pow((tm-9.18)/.45,2.))+.08*sin(tm*2.74+p.y*3.2));
        p.z+=sweep*.15*sin(tm*3.1+p.y*5.);
    }else if(mat==60&&p.y<1.13){
        int leg=(p.x>.021?0:2)+(p.z>0.?0:1);
        vec2 stepAt=footOffset[leg];
        float w=1.-smoothstep(.04,1.10,p.y);
        float bend=sin(clamp(p.y/.95,0.,1.)*3.14159);
        p.xy+=stepAt*w;
        p.x+=stepAt.y*bend*(leg<2?.84:-.59);
    }else if(mat==64){
        float d=tm-9.33;
        if(d>0.)p.x+=sin(d*15.)*exp(-2.75*d)*.119*(1.-smoothstep(.8,1.44,p.y));
    }
    // Ear flick and a weighted poll response, separate from the torso.
    float flick=exp(-pow((tm-8.14-pos.z)/.19,2.))+exp(-pow((tm-9.94+pos.z)/.19,2.));
    p.x-=smoothstep(1.85,2.03,p.y)*flick*.123;
    p.xy=anchor+rot*(p.xy-anchor);
    n.xy=rot*n.xy;
    p.y+=mountLoad.x*weight;
    p.z+=mountLoad.y*weight;
    p.z+=.008*sin(tm*2.43)*sign(pos.z)*exp(-p.x*p.x*9.)*weight;
    p.x=-p.x;
    n.x=-n.x;
    p+=mountAt;
}
