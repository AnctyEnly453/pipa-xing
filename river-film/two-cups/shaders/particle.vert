in vec3 pos;
in float radius,kind,spin;
out vec2 offset;
flat out float type,phase,depth,rad;
void main(){
    offset=vec2(float(gl_VertexID&1),float(gl_VertexID>>1))*2.-1.;
    type=kind;phase=spin;rad=radius;
    vec2 q=offset;
    if(kind==3.)q=vec2(q.x*.054+q.y*.216,q.y);
    if(kind==4.)q=vec2(q.x*cos(spin),q.y);
    if(kind==6.)q=vec2(q.y,q.x*.17);
    if(kind==8.)q.x*=.74*cos(spin);
    if(kind==4.||kind==8.)q=mat2(cos(spin*.72),sin(spin*.72),-sin(spin*.72),cos(spin*.72))*q;
    depth=dot(pos-eye,ahead);
    gl_Position=project(pos+radius*(q.x*rightward+q.y*upward));
}
