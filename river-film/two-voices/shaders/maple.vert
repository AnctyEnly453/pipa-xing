if(mat==380){
        float dt=clockTime-color.y;
        float x=color.x;
        float q=(x+.55)/5.9;
        vec3 peg=vec3(x,.454+.65*q*q*q*q+.084*q*q*q+.018*sin(tm*1.39),1.62*pow(1.-pow(abs(q),2.5),.59));
        float a=atan(p.z,p.x);
        float age=clamp(dt/.113,0.,1.);
        float crown=sin(age*3.14159)*(.0097+.011*pow(.5+.5*sin(a*7.+cos(a*3.)+color.y),2.));
        float r=(.0026+.011*age)*(.62+.61*p.y*p.y);
        p=peg+vec3(p.x*r,p.y*crown,p.z*r)*(.52+.48*color.z);
        if(dt<0.||dt>.113)p.y=-.12;
    }else if(mat==370 || mat==372||mat==375){
        p+=leafSway;
    }else if(mat==371){
        float attached=1.-smoothstep(16.012,16.16,clockTime);
        float taper=1.-attached*.44*smoothstep(.04,.97,p.y);
        float stretch=1.+attached*(.46+.56*smoothstep(15.25,16.01,clockTime))*smoothstep(-.12,1.,p.y);
        float ring=.074*(1.-attached)*exp(-3.*max(0.,clockTime-16.016))*sin(28.*clockTime);
        p=falling+p*.00465*vec3(taper+ring,stretch-ring,taper+ring);
        if(clockTime>=17.551)p.y=-1.;
    }else if(mat==373 || mat==374){
        float a=atan(p.z,p.x);
        float age=clockTime-(mat==373?17.551:18.914);
        float s=mat==373?1.:.68;
        float u=p.y;
        vec3 d=rimshape(a,u,age);
        surface=normalize(cross(rimshape(a+.001,u,age)-rimshape(a-.001,u,age),rimshape(a,u+.001,age)-rimshape(a,u-.001,age)));
        p=(mat==373?impactOne:impactTwo)+d*s;
        if(age<=0.||age>.59)p.y=-1.;
    }else
