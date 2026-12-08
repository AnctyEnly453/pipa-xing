from pathlib import Path
def edit(file,a,b):
    p=Path(file)
    s=p.read_text('utf8')
    assert a in s,a
    p.write_text(s.replace(a,b),'utf8')
def cut(file,start,stop,new):
    text=Path(file).read_text('utf8')
    at=text.index(start)
    edit(file,text[at:text.index(stop,at+len(start))],new)
edit("stage.py","def shift(t,name):", """def pick():
    m=Mesh()
    for s in (-1,1):
        coords=[(0,.003),(.09,.010),(.53,.012),(.78,.008),(1.,.0006)]
        m.grid([[(.091+.076*t,.039+.015*t+u*w,-.037-.031*t+s*.0013) for u in [-1.,-.84,.84,1.]] for t,w in coords],(.91,.64,.32),315)
    return m
registry['pick']=pick
recited={'flourish','release','silence','hover','gather','stroke'}
add('stream',11,'')
add('silence hover release',0,singer)
add('gather stroke',0,singer+' pick')
def shift(t,name):""")
edit('film.py','import phrasing,glance,pendants','import phrasing,glance,pendants,recital')
edit('film.py',"read('world.glsl')","read('stream.glsl')+read('world.glsl')")
edit('shaders/world.glsl','    vec3 ray=beam(uv);','''    vec3 ray=beam(uv);
    if(stage==11.){
        float reach=-eye.y/min(-.005,ray.y);
        vec3 pt=eye+ray*reach;
        result=vec4(winter(ray,pt),reach*dot(ahead,ray));
        gl_FragDepth=.999;
        return;
    }''')
edit('film.py',"scene=name if name in stage.phrased else ''","scene=name if name in stage.phrased or name in stage.recited else ''")
edit('film.py','    if scene:\n        return phrasing','    if scene in stage.recited:\n        return recital.performance(t/60.,scene).transpose(0,2,1).tobytes()\n    if scene:\n        return phrasing')
edit('film.py','eyeControl,emotion=glance.controls(t,bone[:3,:3])','eyeControl,emotion=glance.controls(t,bone[:3,:3]) if t<59.68 else recital.eyes(t,name)')
edit('film.py',"'arrival','heldBreath','bowHead'","'arrival','heldBreath','bowHead','silence'")
edit('film.py',"if new=='silver'", "if new in ('stream','frost','release'):duration=.29\n        if new=='silver'")
edit('shaders/motion.glsl','    }else if(tag>=310','    }else if(tag==315){\n        p=(playerBones[5]*vec4(p,1.)).xyz;n=mat3(playerBones[5])*n;\n    }else if(tag>=310')
edit('shaders/motion.glsl','*beat*(tm>=40.62','*beat*(1.-smoothstep(96.8,100.3,tm)*(1.-smoothstep(110.55,111.85,tm)))*(tm>=40.62')
edit('shaders/world.glsl','tm>=40.62 && tm<67.87','((tm>=40.62 && tm<67.87)||(tm>=98.3 && tm<110.7)||(tm>=122.68 && tm<128.84))')
edit('shaders/world.glsl','tm>=40.62 && tm<67.87','tm>=40.62 && tm<67.87')
edit('anatomy.py','            r=np.eye(4)','''            if scene in ('release','silence','hover'):
                off=step(100.06,101.31,t)*(1.-step(109.20,111.56,t))
                if j==0:total=np.radians([17,39,48,52,57][i])-.39*off
                else:total=np.radians([26,41,51,56,55][i])
                drift=0.
            elif scene in ('gather','stroke','sheathe') and j==0:
                total=np.radians([12,74,81,66,71][i])
            elif scene=='flourish':
                if j==1:
                    flex=step(63.04,63.32,t)*(1-step(63.73,64.14,t))
                    total=np.radians([17,39,47,52,55][i]) +.37*flex*(i==1)
                else:
                    total=np.radians([16,50,59,68,70][i])-.83*(release(t-64.29)*(i==1)+release(t-64.65)*(i==0))
            r=np.eye(4)''')
edit('story.py',"S(62.83,'flourish',C(.129,1.088,.78,37,12,15,.235,.02),fingers(.62,14,13,.975),fingers(.52,-11,16,.905))","S(62.83,'flourish',C(.214,1.249,.62,29,11,24,.237,.017),C(.217,1.187,.42,5,7,5,.23,.014))\nS(64.14,'flourish',fingers(.57,-16,10,.937),fingers(.52,14,4,.936))")
cut('story.py','S(93.68','S(113.18',"""S(92.49,'stream',C(-1.61,0,2.67,23,34,-12),C(-.72,0,1.79,3,52,-17),C(.12,0,.87,-27,66,-31))
S(95.60,'frost',C(.084,1.036,.43,-24,25,51,.235,.018),C(.050,.969,.26,22,9,27,.233,.012))
S(98.38,'release',fingers(.63,-4,10,.968),C(.047,1.019,.53,44,17,6,.277,.014))
S(101.34,'silence',face(1.18,-11,5,.103,1.33),face(.68,-4,1,.076,1.351),face(.72,9,1,.082,1.35))
S(105.69,'hover',C(.031,1.028,.42,61,5,-6,.260,.015),C(.075,1.011,.64,39,7,9,.253,.017),C(.148,.997,.78,-4,10,9,.241,.016))
S(110.48,'silver',C(.0,.74,3.07,-24,10),C(.04,.66,1.20,28,8))
""")
cut('story.py','S(122.69','S(128.82',"""S(122.69,'gather',allbody(2.09,26),C(.12,1.251,1.43,6,4,z=.11),fingers(.77,-13,17,1.03))
S(125.72,'stroke',C(.089,1.036,.58,-21,8,31,.235,.022),fingers(.56,17,6,.952))
S(127.548,'pluck',C(.035,.94,.37,-11,33,51,.245,.021),C(.02,.87,.28,29,21,75,.24,.027))
""")
edit('recital.py','step(126.84,127.08,t)','step(126.69,126.94,t)')
