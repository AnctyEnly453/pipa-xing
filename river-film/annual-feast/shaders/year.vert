if(mat==340 && role==2){
    // A few folds gather at her fingertips, while the hem trails her step.
    float grab=smoothstep(174.41,175.43,tm)*(1.-smoothstep(176.48,177.26,tm));
    float nearHand=exp(-pow((pos.z-.129)/.082,2.));
    float length=1.-smoothstep(-.36,.031,pos.y);
    p.y+=grab*nearHand*.082*length;
    p.z+=grab*nearHand*.033*length;
    float loose=1.-smoothstep(-.86,.15,pos.y);
    p.x-=loose*loose*(.188+.052*sin(8.*tm+pos.z*43.));
    p.z+=loose*.027*sin(pos.x*56.+tm*7.91);
}
if(mat==390){
    float loose=clamp(-pos.x/.7,0.,1.);
    vec3 q=pos;
    q.y+=loose*.116*sin(tm*3.5-loose*6.37);
    q.z+=loose*.067*sin(tm*2.81-loose*5.);
    p=(playerBones[0]*vec4(q,1.)).xyz;
    surface=mat3(playerBones[0])*surface;
}
if(mat==387){
    p.z+=.062*sin(tm*1.2+pos.x*8.)*(1.-smoothstep(0.,3.3,p.y));
}
if(mat==389){
    float v=max(0.,-p.y);
    float speed=sin(tm*2.57+4.*v);
    p.z+=v*(.068*speed+.17*exp(-pow((tm-169.30-v*.48)/.261,2.)));
    p.x+=v*(.17*speed+.073*sin(tm*4.2+v));
}
