in vec3 pos, norm, color;
in float tag;
out vec3 world, local, surface, dye;
flat out int mat;
void main(){
    mat=int(tag+.01);
    vec3 p=pos;
    if(mat==6)p+=pickAt;
    if(mat>=10 && mat<=13){
        float u=clamp((p.y+.90)/3.29,0.,1.);
        p.x+=shakes[mat-10]*sin(3.14159*pow(u,.57))*(.89+.16*cos(u*23.+tm*36.));
    }
    if(mat==4){float w=clamp(-p.x*1.5,0.,1.);p.y+=w*.07*sin(tm*3.8+p.x*5.);p.z+=w*.07*sin(tm*2.1+p.x*7.);}
    if(mat>=21 && mat<=26){
        if(mat>=24){
            if(mat==26){float a=clamp((.94-p.x)*1.2,0.,1.);p.y+=.042*a*beat+.063*a*sin(tm*3.1+p.x*8.);p.z+=.047*a*cos(tm*4.2+p.x*6.);}
            if(p.y>1.31 && p.x<1.2){vec2 d=p.xy-vec2(.95,1.315);float a=.31+.08*sin(tm*2.38);p.xy=vec2(.95,1.315)+mat2(cos(a),-sin(a),sin(a),cos(a))*d;}
            float bend=smoothstep(.72,1.5,p.y);
            p.x+=bend*(.049*sin(tm*3.3)+.033*sin(tm*1.8)+.028);
            p.y-=bend*.014*sin(tm*3.3);
            if(mat==25)p.y+=smoothstep(.93,1.21,p.x)*(.023-.067*beat+.017*sin(tm*12.));
        }
        p.y+=.026*sin(tm*1.6)+.012*p.x*cos(tm*1.17)+.014*p.z*sin(tm*1.4);
    }
    if(mat>=31 && mat<=32){
        p.y=p.y*.62+1.54;
        p.x+=.07*sin(tm*1.5+p.x*1.7);
        p.y+=.05*sin(tm*1.7+p.z+p.x);
    }
    if(mat>=33){
        p.x+=p.y*p.y*(.051*sin(tm*1.8+p.x+p.z*.8)-.07);
    }
    local=pos;
    world=p;
    surface=norm;
    dye=color;
    p.y*=flipY;
    gl_Position=project(p);
}
