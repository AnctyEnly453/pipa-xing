if(mat==370 || mat==372||mat==375){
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
