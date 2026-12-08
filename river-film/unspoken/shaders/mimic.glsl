// Face-space motion in metres. The stored lid guides are measured along the
// eye opening, including its tilt towards the outer corner.
float mound(float x){return exp(-x*x);}
vec3 express(vec3 p,vec2 lids){
    float z=abs(p.z);
    float front=smoothstep(.023,.046,p.x);
    float sorrow=feeling.x,air=.52*feeling.y,press=feeling.z;
    float asym=1.+.156*sign(p.z);
    float y=p.y;
    float span=lids.x-lids.y;
    float close=eyes.z+(1.-eyes.z)*eyes.w;
    close=clamp(close*(1.+.042*sign(p.z)*(1.-eyes.w)),0.,1.);
    float seam=lids.y+span*.093*eyes.w;
    float around=smoothstep(.012,.019,z)*(1.-smoothstep(.041,.050,z))*front;
    float weight=mound(max(0.,y-lids.x)/.0082)*mound(max(0.,lids.y-y)/.006);
    float slide=clamp(y-seam,-span*.12,span);
    p.y-=slide*close*around*weight;
    // Upper lid travels forward over the cornea as it descends.
    p.x+=.00225*close*around*weight;
    float inner=mound((z-.017)/.017)*mound((y-.161)/.009)*front*sorrow*asym;
    p.y+=.00285*inner;
    p.z-=sign(p.z)*.0012*inner;
    // Cheek and nostril on the intake of breath.
    p.x+=.00062*feeling.w*mound((z-.013)/.006)*mound((y-.110)/.008)*front;
    float lips=mound((y-.089)/.009)*mound(z/.023)*front;
    float lower=1.-smoothstep(.086,.092,y);
    p.y+=lips*(air*(.0006-.0024*lower)-.42*press*(y-.088));
    p.x-=lips*.0016*press;
    p.y-=.0016*(sorrow*.62+press*.38)*mound((z-.017)/.008)*mound((y-.087)/.010)*front*asym;
    p.y-=.00145*air*front*mound((y-.066)/.018);
    float corners=(role==5||role==6?.16:1.)*mound((y-.089)/.016)*mound((z-.018)/.013)*front;
    p.y+=.0041*delight*corners;
    p.z+=sign(p.z)*.0036*delight*corners;
    p.y+=.0028*delight*mound((y-.123)/.013)*mound((z-.032)/.019)*front;
    p.y-=.0023*delight*mound((y-.079)/.009)*mound(z/.016)*front;
    return p;
}
