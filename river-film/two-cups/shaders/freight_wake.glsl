float wakeFoam=0.;
if(stage==24.){
    vec2 rel=hit.xz-shipAt.xz;
    float u=smoothstep(205.95,207.82,tm);
    for(int j=0;j<2;j++){
        float side=j==0?1.:-1.;
        float d=4.49-rel.x;
        float edge=min(1.68,.40*d)+(.1+.09*side)*max(0.,d-6.);
        float front=side*rel.y-edge;
        float wav=sin(17.*front+.7*noise(hit.xz*7.));
        float height=smoothstep(.0,1.1,d)*exp(-.12*d)*exp(-front*front*10.)*u;
        n.y+=height*wav*.16;
        wakeFoam+=height*(.17+.8*pow(.5+.5*wav,3.))*smoothstep(.37,.76,noise(hit.xz*14.));
    }
    vec2 trail=rel+vec2(4.91,0.);
    float water=exp(-trail.y*trail.y*3.7-min(50.,trail.x*trail.x)*.203)*u;
    wakeFoam+=water*smoothstep(.354,.71,fb(hit.xz*21.))*.43;
}
