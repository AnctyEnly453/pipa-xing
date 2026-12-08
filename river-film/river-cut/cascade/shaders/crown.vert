out vec3 world;
out vec3 tangentNormal;
vec3 shape(float angle, float h){
    bool second=tm>18.85;
    float age=second?(tm-18.912)*1.32:tm-17.555;
    float size0=1.-exp(-age*9.);
    float spike=pow(.5+.5*cos(angle*13.+1.75*sin(angle*4.)),3.);
    float height=(.17+.16*spike+.045*sin(3.*angle+.63))*sin(clamp(age/.84,0.,1.)*PI);
    float r=(.195+.108*h*h+.035*spike*h)*size0+.27*age;
    vec2 basePoint=second?vec2(-2.47,5.69):impactPos();
    vec2 p=basePoint+r*vec2(cos(angle),sin(angle))*(second?.89:1.);
    return vec3(p.x,height*h*(second?.68:1.)-.008,p.y);
}
void main(){
    float angle=6.283185*float(gl_VertexID/2)/360.;
    float h=(float(gl_InstanceID)+float(gl_VertexID%2))/15.;
    world=shape(angle,h);
    tangentNormal=normalize(cross(shape(angle+.002,h)-shape(angle-.002,h),shape(angle,h+.005)-shape(angle,h-.005)));
    gl_Position=project(world);
}
