in vec3 world,tangentNormal;
out vec4 result;
void main(){
    vec3 n=normalize(tangentNormal);
    vec3 ray=normalize(world-eye);
    vec3 bounce=reflect(ray,n);
    vec3 col=env(bounce)*.73+env(normalize(vec3(-n.x,.16+n.y*.3,-1.)))*.39;
    col+=vec3(.75,.85,.95)*pow(1.-abs(dot(ray,n)),4.);
    result=vec4(col,dot(world-eye,ahead));
}
