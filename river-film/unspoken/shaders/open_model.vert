in vec3 mouthKey,cheekKey;
in vec3 pos, norm, color;
in float tag;
in vec3 articulation;uniform mat4 digits[32];
out vec3 local,surface,world,dye;
flat out int mat;
out vec2 rimGuide;
vec3 rimshape(float a,float up,float age){
        float peak=pow(.5+.5*cos(a*10.+1.31*sin(4.*a)+.83*cos(a)),2.6);
        float h=(.0065+.0082*peak+.00196*cos(3.*a))*sin(clamp(age/.596,0.,1.)*PI);
        float rad=.0027+.019*age+.009*(1.-exp(-max(age,0.)*6.))*(1.+.48*up*up);
return vec3(cos(a)*rad+.0029*up*up,h*up-.00021,sin(a)*rad);
}
// MIMIC
uniform vec4 witnessEyes;
// ACTING
// PLAYER
void main(){
    mat=int(tag+.01);
    vec3 p=pos;
    surface=norm;
    // ABOARD
    if(mat>=21&&mat<=26){
        if(mat>=24){
            float breath=.035*sin(tm*2.09)+.021*sin(tm*3.79);
            p.x+=smoothstep(.7,1.55,p.y)*(.036+breath);
            if(p.y>1.31&&p.x<1.2){vec2 d=p.xy-vec2(.95,1.31); p.xy=vec2(.95,1.31)+mat2(.96,-.29,.29,.96)*d;}
            if(mat==25)p.y+=smoothstep(.92,1.2,p.x)*(.029-beat*.080);
            if(mat==26)p.y+=clamp(.95-p.x,0.,1.)*.06*sin(tm*3.42+p.x*8.41);
        }
        p.y+=.016*sin(tm*1.57)+.006*p.x*cos(tm*1.127);
    }else if(mat==31||mat==32){
        p.y=p.y*.62+1.58;
        p.x+=.074*sin(tm*1.22+p.z+p.x);
    }else if(mat==33||mat==34){
        p.x+=p.y*p.y*(.06*sin(tm*1.7+p.x+p.z*.73)-.09);
    }else if(mat==40||mat==41){
        p=leafMat*p+leafAt;
        surface=leafMat*norm;
    }else if(mat==43){
        p.z+=.011*sin(tm*2.86+p.x*7.+p.y*8.);
    }else if(mat>=60&&mat<70){
        gallop(p,surface);
    }else if(mat>=160){acting(mat,p,surface);
    }else if(mat>=120){
        dress(mat,p,surface);
    }else if(mat>=80&&mat<100){
        p+=mat<90?cupR:cupL;
    }
    rimGuide=articulation.xy;
    local=pos;
    world=p;
    dye=color;
    p.y*=flipY;
    gl_Position=shadowPass==1?vec4(lightFrame(p),1.):project(p);
}
