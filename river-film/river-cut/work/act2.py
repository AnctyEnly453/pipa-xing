exec(open('work/act1.py',encoding='utf8').read().split('edit("stage.py"')[0])
edit('stage.py','def shift(t,name):','''def wedding():
    m=Mesh()
    us=np.linspace(-1.,1.,73)
    for front in [-1,1]:
        rows=[]
        for v in np.linspace(.001,1.,43):
            radius=.180*np.sin(min(1.,v*2.3)*np.pi*.5)+.066*v*v
            line=[]
            for u in us:
                a=u*1.5708
                r=radius+v*.010*np.cos(a*24.)
                line.append([-.078+front*r*np.cos(a),.311-v*v*.546+.007*np.cos(u*14.)*v,v*.025+r*np.sin(a)])
            rows.append(line)
        m.grid(rows,(.78,.175,.096),316 if front>0 else 317)
    return m
registry['wedding']=wedding
remembered={'sheathe','smooth','speak','salon','theatre','danceCourt','bride','sail','waiting','winterBoat','awaken','weep',
            'attend','reply','encore','quick','lament','compassion','threshold'}
add('sheathe smooth speak',0,singer+' pick')
add('threshold',6,'salon gate woman')
add('bride',0,'skiff chair woman wedding')
add('sail',7,'skiff merchant chair woman')
add('waiting winterBoat awaken weep',0,'skiff chair woman')
add('attend reply encore quick lament compassion',0,singer)
def shift(t,name):''')
edit('stage.py','    if name==\'leftBehind\':','''    if name=='threshold':
        gate=.72*(1-step(188.58,191.51,t))
        warm=1.-.90*step(188.21,191.51,t)
    if name=='leftBehind':''')
edit('stage.py','if name in phrased or','if name in remembered or name in recited or name in phrased or')
edit('film.py',',pendants,recital',',pendants,recital,remember')
edit('film.py',"or name in stage.recited else","or name in stage.recited or name in stage.remembered else")
edit('film.py','    if scene in stage.recited:', '''    if scene=='threshold':
        return phrasing.pose(54.11+(t/60.-188.46)*.8,'shutOut',0.).transpose(0,2,1).tobytes()
    if scene in stage.remembered:
        return remember.pose(t/60.,scene,anatomy.shape(t/60.)[1]).transpose(0,2,1).tobytes()
    if scene in stage.recited:''')
edit('film.py',"if reflection:name='salon' if name!='oldGlass' else 'tears'","if reflection:name='salon' if name!='oldGlass' else 'waiting'")
edit('film.py',"else recital.eyes(t,name)","else (recital.eyes(t,name) if t<144.62 else remember.eyes(t,name))")
edit('film.py',"'bowHead','silence'","'bowHead','silence','speak','bride','awaken','weep','compassion','reply'")
edit('film.py',"elif name=='veil':","elif name in ('veil','wedding'):")
edit('film.py',"if new in ('stream'", "if new in ('bride','threshold','winterBoat','waiting','awaken'):duration=.34\n        if new in ('stream'")
edit('anatomy.py',"'leftBehind','silkDance'","'leftBehind','silkDance','bride','sail','waiting','winterBoat','awaken','weep','threshold'")
edit('anatomy.py','            if scene in (\'release\'', '''            if scene in ('smooth','speak','attend','reply') and j==0:
                total=np.radians([18,24,29,30,32][i])
            if scene in ('release\''''.replace("'release''","'release'"))
edit('shaders/world.glsl','(tm>=122.68 && tm<128.84)','(tm>=122.68 && tm<128.84)||(tm>=144.62 && tm<152.)||(tm>=193. && tm<199.)||(tm>218.26 && tm<231.7)||(tm>=281.6 && tm<=304.66)')
edit('shaders/motion.glsl','if(tm<58.)','if(tm<58. || (tm>=188.45 && tm<=193.64))')
edit('shaders/motion.glsl','    }else if(tag==315){','''    }else if(tag==316 || tag==317){
        if(tag==316){
            float reveal=1.-smoothstep(194.13,197.57,tm);
            float edge=1.-smoothstep(.03,.239,abs(p.z));
            p.y+=reveal*.85*(.313-p.y)*edge;
        }
        p.z+=.017*sin(tm*3.+p.y*19.)*(.316-p.y);
        p=(playerBones[1]*vec4(p,1.)).xyz;n=mat3(playerBones[1])*n;
    }else if(tag==315){
        if(tm>146.72){
            vec3 attach=vec3(-.141,-.066,.080)+vec3(rot(-.43)*p.xy,p.z);
            p=(playerBones[2]*vec4(attach/.248,1.)).xyz;
            n=mat3(playerBones[2])*n;
            return;
        }''')
edit('shaders/open_model.frag','    if(mat==315)', '''    if(mat==316||mat==317){
        float edge=exp(-pow((local.y+.219)*168.,2.));
        float phase=atan(local.z,local.x+.078);
        float pleat=.5+.5*cos(phase*24.);
        vec2 weave=fract(vec2(phase*3.6,local.y*15.))-vec2(.5);
        float line=abs(length(weave)-.18-.053*cos(5.*atan(weave.x,weave.y)));
        float thread=.185*exp(-line*72.)+edge;
        col=vec3(.671,.033,.074)*(.60+.43*pleat)+vec3(.83,.524,.163)*thread;
        result=vec4(col,.43+pleat*.19+thread*.28);return;
    }
    if(mat==315)''')
edit('shaders/skin.glsl','        return col;\n    }\n    if(kind==701)', '''        if(kind==700){
            float second=tm>=299.?1.:0.;
            float start=second>.5?301.46:226.76;
            float age=tm-start;
            if(age>0.&&age<5.65){
                float progress=smoothstep(.33,3.23,age);
                float end=.139-.063*progress;
                float line=.040+.002*sin((.139-y)*112.)-.059*(.139-y);
                float distance=(local.z-line);
                float stain=smoothstep(end-.002,end+.003,y)*(1.-smoothstep(.138,.141,y))*front;
                float wipe=second>.5?1.:1.-.70*smoothstep(230.28,230.74,tm);
                col=mix(col,vec3(.622,.242,.234),stain*bell2(distance/.003)*wipe*.47);
                col+=moonlight*stain*bell2((distance-.001)/.00047)*(.19+.09*cos(y*362.))*wipe;
                float drop=bell2(distance/.0023)*bell2((y-end)/.0034)*front*wipe;
                col=mix(col,col*vec3(.72,.78,.83),drop);
                col+=vec3(.89,.90,1.)*bell2((distance+.00078)/.00085)*bell2((y-end+.00066)/.00126)*front*wipe;
            }
        }
        return col;
    }
    if(kind==701)''')
cut('story.py','S(144.62','S(155.54',"""S(144.62,'sheathe',C(.105,.978,.53,-24,13,28,.236,.017),C(.114,.937,.52,8,22,13,.245,.016),C(.167,1.03,.73,18,7,3,.222,.014))
S(147.44,'smooth',C(.055,1.19,1.32,-8,0),C(.05,1.37,1.93,-4,3),C(.087,1.59,2.02,14,1))
S(149.85,'speak',face(1.24,-15,1,.063,1.78),face(.81,10,2,.083,1.79))
S(151.76,'capital',river(-3,3.23,17.,-23,7,-9.),river(.08,4.83,13.1,11,1,-11.5))
""")
cut('story.py','S(186.52','S(198.92',"""S(185.09,'oldGlass',C(-.02,1.05,1.49,-15),C(.084,.99,1.94,17))
S(188.49,'threshold',C(.071,1.74,1.63,54,3),C(-.013,1.54,2.87,18,3),C(.01,1.53,4.96,4,1))
S(193.23,'bride',face(1.32,21),face(.92,-6,1,.056,1.356),allbody(2.65,-23))
""")
edit('story.py',"S(209.86,'alone'","S(209.86,'waiting'")
edit('story.py',"S(214.68,'cold'","S(214.68,'winterBoat'")
edit('story.py',"S(218.26,'alone',face(1.17,-20,1),face(.96,24,4))","S(218.26,'waiting',face(1.19,-14,1),face(.71,11,2,.091,1.348))")
edit('story.py',"S(226.64,'tears',face(.91,17,0),face(.69,-6,2),face(1.31,-29))","S(226.26,'awaken',face(.82,2,1,.074,1.37),face(.62,-9,2,.087,1.353),face(.78,-17,1,.089,1.346),face(1.08,3,2,.097,1.308))")
