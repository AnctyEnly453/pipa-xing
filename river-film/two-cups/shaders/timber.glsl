if(mat>=720)col=poetSkin(mat,N,V);else if(mat>=700)col=portrait(mat,N,V);
    if(mat>=250&&mat<=258){
        vec3 L=normalize(vec3(-.68,.54,-.26));
        vec3 f=vec3(-1.277,1.86,.768)-world;
        vec3 q=vec3(1.414,1.86,-.763)-world;
        float heat=(.26+.78*max(dot(N,normalize(f)),0.))/(.32+dot(f,f));
        heat+=(.22+.79*max(dot(N,normalize(q)),0.))/(.3+dot(q,q));
        float side=max(0.,dot(N,L));
        vec2 wood=vec2(local.x*4.,(local.y+local.z*.46)*185.);
        float grain= .84+.31*noise(wood+1.7*noise(wood*.17));
        col=dye*grain*(vec3(.42,.49,.57)+heat*vec3(1.81,1.08,.53));
        col+=cool*(.18*side+.057*rim);
        if(mat==250){
            col*=1.-.50*smoothstep(.465,.493,abs(fract(local.z*6.48)-.5));
            col*=1.-.46*exp(-length(local.xz)*1.8);
        }
        if(mat==252){
            float slat=sin(local.z*132.+.35*sin(local.x*3.));
            col*=.87+.18*slat;
        }
        if(mat==254)col=vec3(2.21,1.204,.457)*(.47+.56*max(0.,dot(V,N)));
        if(mat==255||mat==256){
            float fold=.5+.5*cos((local.x-(mat==255?-1.16:1.30))*52.79);
            col=vec3(.184,.067,.049)+fold*vec3(.39,.205,.113)+vec3(.204,.116,.043)*min(heat,1.);
            float stripe=exp(-pow((local.y-.58)/.009,2.))+exp(-pow((local.y-2.134)/.007,2.));
            col+=vec3(.42,.25,.07)*stripe;
            result=vec4(col,.327+.30*fold+.13*openDrape);
            return;
        }
    }
