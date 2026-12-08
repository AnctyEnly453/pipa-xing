if(stage>=23.){
    float amber=stage==24.?1.:stage==26.?.69:stage==23.?.61:0.;
    vec3 key=normalize(vec3(.79,.49,.46));
    vec3 edge=normalize(vec3(-.56,.31,-.79));
    float lit=smoothstep(-.27,.98,dot(N,key));
    float back=pow(max(dot(N,edge),0.),2.1);
    vec3 specDir=reflect(-V,N);
    float gold=pow(max(dot(specDir,normalize(vec3(.61,.12,.77))),0.),6.);
    if(mat==411){
        vec2 q=vec2(local.z+.33*local.x,local.y)*27.;
        q.x+=.5*floor(q.y);
        vec2 tile=fract(q)-.5;
        float bloom=exp(-abs(length(tile)-.217-.053*cos(5.*atan(tile.y,tile.x)))*47.);
        col=dye*(.50+.48*lit)+vec3(.527,.292,.175)*.32*bloom+vec3(.28,.31,.52)*back;
        col*=.93+.08*noise(local.zy*1034.);
    }
    if(mat==400){
        vec3 nor=normalize(cross(dFdx(world),dFdy(world)));
        vec2 uv=vec2(local.x*2.944,local.y*8.);
        uv.x+=floor(uv.y)*.5;
        vec2 q=fract(uv)-.5;
        float rr=atan(q.y,q.x);
        float blossom=exp(-abs(length(q)-.203-.061*cos(5.*rr))*57.);
        float bright=.45+.43*abs(dot(nor,edge))+.13*cos(local.x*21.+local.y*7.);
        col=vec3(.795,.077,.121)*bright;
        float w=exp(-abs(local.y-.989)*331.)+.36*exp(-abs(local.y-.97)*319.);
        col+=vec3(.769,.468,.162)*(w+.38*blossom);
        col+=vec3(.283,.118,.065)*pow(abs(dot(nor,key)),7.);
        col*=.94+.068*noise(local.xy*605.);
    }
    if(mat==401||mat==403){
        vec2 p=vec2(local.x*7.,local.y*169.)+local.z*3.;
        col=dye*(.59+.40*lit+.40*back)*(.84+.21*noise(p+fb(p*.3)*1.53));
        col+=vec3(.291,.147,.063)*gold*.47;
        if(stage==25.)col*=.47;
    }
    if(mat==402){
        float u=local.x+local.y*.126;
        float fibers=noise(local.xy*257.);
        col=dye*(.88+.34*sin(u*1.81))*(.91+.064*fibers+.091*cos(local.y*6.1));
        col+=.083*vec3(1.,.54,.227)*back;
    }
    if(mat==404){
        float ink=texture(shopSigns,vec2(dye.x*.333,dye.y)).r;
        col=mix(vec3(.85,.464,.236),vec3(.183,.075,.055),ink);
    }
    if(mat==405){
        float ink=texture(shopSigns,vec2(.34+.65*dye.x,dye.y)).r;
        float crease=.76+.16*cos(dye.x*24.8);
        col=mix(vec3(.971,.837,.608),vec3(.284,.186,.121),ink)*crease;
        if(dye.x>.75&&dye.x<.86&&dye.y<.31&&dye.y>.16)col=mix(col,vec3(.67,.185,.09),.58);
    }
    if(mat==406)col=dye*(.71+.29*lit)+.153*gold;
    if(mat==407){
        vec3 sky=env(specDir)*.32;
        float light=pow(max(0.,dot(N,normalize(V+key))),72.);
        float petals=pow(.5+.5*cos(12.*atan(local.x,local.z)),13.);
        col=dye*(.281+.48*lit+.24*back)+sky*(.19+rim)+.12*petals*lit;
        col+=.37*gold*vec3(1.,.677,.31)+vec3(.54,.67,.73)*light;
        col+=.042*noise(local.xz*1778.);
    }
    if(mat==408)col=dye*(.44+.72*lit)+vec3(.79,.847,.93)*pow(dot(specDir,key)*.5+.5,17.);
    if(mat==409){
        vec2 pt=local.xz;
        float r=length(pt);
        float wave=.00052*sin(pt.y*438.+tm*1.86)+.00072*sin(pt.y*894.-tm*2.11);
        float moving=sin(477.*pt.y+tm*3.4);
        col=mix(vec3(.108,.073,.052),vec3(.237,.321,.447),smoothstep(214.54,218.91,tm));
        col+=env(specDir)*.191;
        vec2 moon=pt+vec2(.012-(tm-217.7)*.0064+wave,.009);
        float dist=length(moon);
        col+=vec3(.682,.880,1.)*(.42*exp(-dist*53.)+.87*(1.-smoothstep(.0072,.0079,dist)))*smoothstep(217.55,218.74,tm);
        float torch=pt.x+.024-.035*(tm-217.33)+wave;
        col+=vec3(1.,.614,.247)*(.57+.375*moving)*exp(-abs(torch)*331.);
        col*=.91+.09*(1.-smoothstep(.039,.043,r));
    }
    if(mat==410)col=vec3(2.4,1.39,.523);
    if(role==2 && (stage==24.||stage==25.) && mat==167)discard;
    if((role==5||role==6)&&mat==700){
        float hair=bell2((local.y-.101+.32*abs(local.z))/.0032)*(1.-smoothstep(.014,.029,abs(local.z)));
        col=mix(col,vec3(.178,.131,.099),hair*.76*smoothstep(.043,.059,local.x));
    }
    if(mat==700&&(role==5||role==6)){
        float beard=(1.-smoothstep(.057,.074,local.y))*(1.-smoothstep(.016,.027,abs(local.z)));
        col=mix(col,vec3(.18,.134,.107),beard*smoothstep(.036,.062,local.x)*.73);
    }
    if(role>0){
        vec3 cool=vec3(.421,.659,.943);
        vec3 sun=vec3(1.,.687,.361);
        col+=mix(cool,sun,amber)*back*.207;
        if(stage==24.)col+=sun*lit*.046;
        if(stage==26.)col+=sun*.049;
        if(stage==23.)col*=vec3(1.,.941,.86);
        if(stage==25.){
            float warm=exp(-pow((tm-215.77)/1.43,2.));
            col*=mix(vec3(.706,.717,.807),vec3(.981,.899,.81),warm);
            col+=back*cool*.224;
        }
        if(stage==27.)col*=.93;
    }
    if(stage==25. && (mat==259||mat==253||mat==254))col*=.69;
    if(stage==26.)col=mix(col,vec3(.971,.81,.612),1.-exp(-.033*max(0.,distance(eye,world)-1.1)));
}
