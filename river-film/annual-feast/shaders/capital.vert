if(mat==340){
    mat4 bone=playerBones[0];
    // Gravity holds the hem down as the wearer leans.
    vec3 base=bone[3].xyz;
    vec3 f=bone[0].xyz; f.y=0.; f=normalize(f);
    float h=length(bone[2].xyz);
    float w=1.-smoothstep(-.86,.205,pos.y);
    float seat=seating;
    vec3 hem=vec3(pos.x+.251*seat*w+stride*w*sign(pos.z),pos.y*(1.-seat*.492),pos.z);
    vec3 loose=base+hem.x*f*h+bone[2].xyz*hem.z+vec3(0,hem.y*h,0);
    p=mix((bone*vec4(pos,1.)).xyz,loose,1.-smoothstep(-.035,.23,pos.y));
    surface=mat3(bone)*surface;
}
if(mat==341){
    p=(playerBones[0]*vec4(pos,1.)).xyz;
    surface=mat3(playerBones[0])*surface;
}
if(mat==342){
    p=(playerBones[1]*vec4(pos,1.)).xyz;
    surface=mat3(playerBones[1])*surface;
}
if(mat==354){p.xy=vec2(0,.34)+rot(tm*4.8)*(p.xy-vec2(0,.34));}
if(mat==363||mat==364){
    float open=smoothstep(158.31,159.84,tm);
    float s=mat==363?-1.:1.;
    float w=1.-abs(p.x)/3.82;
    p.x+=s*w*open*(2.03+.52*sin(p.y*.98));
    p.y+=.33*open*w;
    p.z+=.085*w*sin(p.y*2.+tm*4.)*open;
}
if(mat>=366&&mat<=368){
    float hang=abs(p.y);
    p.x+=hang*.19*sin(tm*3.74+5.*hang+float(mat));
    p.z+=hang*(.062+.08*cos(4.2*tm+3.*hang));
    p.z+=.015*sin(pos.x*57.+pos.y*8.);
}
if(mat==373||mat==374){
    float u=mat==373?pos.x:color.x*.19;
    float j=mat==373?pos.z:color.y*3.;
    float age=tm-175.517-u;
    float q=.5+.5*sin(83.*u+.74*j);
    float x=.279-u*.43;
    vec3 vel=vec3(-.85+.12*j,.22+.12*j,-.64+.062*j);
    if(mat==374)vel+=vec3(color.y-.5,color.z*1.09,color.x*.71-.13);
    p=vec3(x,1.112-.32*u,.342)+age*vel;
    p.y-=2.89*age*age;
    if(mat==373)p.xz+=pos.y*vec2(.71,-.66)*(.01+.013*q)*(1.-.196*j);
    else p+=pos;
    if(age<0.)p=vec3(x,1.112-.32*u,.342);
}
p=(propPlacement*vec4(p,1.)).xyz;
surface=mat3(propPlacement)*surface;
