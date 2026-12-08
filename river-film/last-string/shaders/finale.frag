if(stage==27.&&role==5){
    if(mat==700){
        float z=-local.z;
        float age=smoothstep(307.86,312.15,tm);
        float yy=.139-.078*age;
        float w=.037+.0031*sin((.139-local.y)*76.);
        float visible=smoothstep(305.99,308.64,tm)*(1.-smoothstep(320.45,321.57,tm))*smoothstep(.007,.039,local.x);
        float line=smoothstep(yy-.001,yy+.003,local.y)*(1.-smoothstep(.137,.142,local.y))*visible;
        col*=1.-.18*line*bell2((z-w)/.002);
        col+=vec3(.136,.165,.202)*line*bell2((z-w+.0008)/.00083)*(.38+.36*pow(cos(local.y*291.),2.));
        float tip=visible*(1.-smoothstep(312.05,312.39,tm));
        col+=vec3(.38,.41,.46)*tip*bell2((z-w)/.0016)*bell2((local.y-yy)/.0022);
    }
    if(mat==160||mat==340||mat==341){
        float stain=0.;
        for(int i=0;i<3;i++){
            float at=i==0?312.32:(i==1?313.19:314.23);
            float a=1.-exp(-max(0.,tm-at)*1.63);
            vec2 loc=vec2(-.035-.004*float(i),.324-.021*float(i));
            vec2 diff=local.zy-loc;
            diff.y=diff.y*.8+.011*a;
            float r=.015*sqrt(a)+.004*(noise(local.zy*310.)-.50);
            stain=max(stain,(1.-smoothstep(r-.002,r+.001,length(diff)))*smoothstep(at,at+.095,tm));
        }
        col*=1.-.295*stain;
    }
}

