if(mat>=421 && mat<=428){
    p=pos;
    surface=norm;
    if(mat==424){
        float gust=.54*sin(1.92*tm+pos.x*.55)+.39*sin(tm*3.28-pos.z*.76);
        p.z+=gust*.046*pos.y;
        p.x+=.023*gust*pos.y;
    }
    if(mat==428){
        float fly=smoothstep(256.982,257.41,tm);
        float beat=.95*cos((tm-257.14)*22.);
        float reach=max(0.,abs(pos.x)-.021);
        p.z-=.412*reach*(1.-fly);
        p.x=sign(pos.x)*(.021+reach*mix(.066,cos(beat),fly));
        p.y+=reach*mix(-.16,sin(beat),fly);
    }
}
