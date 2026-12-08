uniform float lineIndex,lineAlpha,titleAlpha,wordAges[7];
vec3 verse(vec3 col,vec2 uv){
    if(showLyrics<.5)return col;
    if(titleAlpha>.01){
        col*=1.-.53*titleAlpha*smoothstep(.42,.72,uv.x);
        vec2 box=(uv-vec2(.745,.56))/vec2(.40,.466)+.5;
        if(min(box.x,box.y)>0.&&max(box.x,box.y)<1.){
            vec4 mark=texture(ornament,box);mark.rgb=vec3(.99,.95,.85);
            col*=1.-titleAlpha*.45*textureLod(ornament,box+vec2(.004,.004),3.).a;
            col=mix(col,mark.rgb,mark.a*titleAlpha);
        }
    }
    if(lineAlpha>.0 && uv.y<.27){
        col*=1.-.33*exp(-pow((uv.y-.11)/.093,2.)-pow((uv.x-.50)/.24,2.));
        vec2 point=vec2((uv.x-.5)*size.x/size.y,uv.y-.112);
        for(int i=0;i<7;i++){
            vec2 charUV=(point-vec2((float(i)-3.)*.092,0.))/.103+.5;
            if(min(charUV.x,charUV.y)<.01||max(charUV.x,charUV.y)>.99)continue;
            vec2 tx=vec2((float(i)+charUV.x)/7.,1.-(lineIndex+1.-charUV.y)/104.);
            float age=wordAges[i];
            float ink=textureLod(lettering,tx,1.0).a;
            float dark=textureLod(lettering,tx-vec2(.002,-.00019),2.3).a;
            float on=smoothstep(-.049,.024,age);
            float stroke=exp(-abs(age-.041)*7.4)*on;
            vec3 tone=mix(vec3(.996,.969,.895),vec3(1.,.769,.422),stroke*.92);
            col*=1.-dark*.71*lineAlpha;
            col=mix(col,tone,lineAlpha*ink*(.72+.28*on));
        }
    }
    return col;
}
