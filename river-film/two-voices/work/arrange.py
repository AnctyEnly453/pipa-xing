from pathlib import Path
def edit(file,a,b):
    f=Path(file)
    text=f.read_text('utf8')
    assert a in text,a
    f.write_text(text.replace(a,b),'utf8')
def cut(file,start,stop,new):
    text=Path(file).read_text('utf8')
    k=text.index(start)
    edit(file,text[k:text.index(stop,k+len(start))],new)
edit('embrace.py','from accents import HITS','import voices')
cut('embrace.py','def shape(s):','            matrices,tip=', '''@lru_cache(maxsize=8)
def frame(n):
    s=n/60.-BASE
    sweep,weight,flex,tap,pressure=voices.motion(s)
    vibration=voices.activation(s)[0]
    quiet=voices.focus(s)
    mixed=step(10.73,11.48,s)*(1.-step(15.61,16.12,s))
    digits=[]
    for hand in (0,1):
        digits.append(np.eye(4))
        for k in range(5):
            curl=angles[hand][k]
            if not hand:
                curl+=flex[k]
                if k>1:curl+=.17*quiet
            else:
                curl+=.10*sin(6.*s+1.52*k)+.172*weight*(k==1)+.17*tap*(k==2)
''')
cut('embrace.py','    rot=tilt(.43','    rig=build', '''    # The thumb hovers over the first course, the index over the last.
    # Broad rakes originate at the wrist; fine pairs originate at the last joint.
    roll=.52+.165*sweep+.047*tap-.32*mixed-.18*quiet
    rot=tilt(roll)@turn(.156*mixed+.055*quiet-.033)
    x=(-.003+.069*sweep)*(1.-mixed)+(.019+.026*sweep)*mixed+.026*quiet
    tip=A([x+.005*tap,-.102-.031*sweep-.041*quiet,.024+.012*abs(sweep)+.003*tap])
    right=(tip-rot@indexTip,rot)
    lr=tilt(-2.77+.032*tap)@turn(.08)
    vibrato=quiet*.0027*sin(s*24.)
    location=A([.004+vibrato+.002*tap,neck(s)[0],.023])
    left=(location-lr@leftTip,lr)
    pose=body(s)
    pose[2]+=.047*weight
    pose[3]+=.019*weight
    pose[1]+=.109*quiet
    pose[4]+=.023*quiet
''')
edit('take.py','opening flying touching turn portrait chase player bridge pearl final','opening flying touching turn portrait chase player bridge pearl final rainRail whisper weave')
cut('take.py',"shot(1.866","def macro", """shot(1.188,'flying',C(-.023,-.101,.63,31,7,11),C(.0,-.105,.43,40,18,26),C(-.007,-.105,.47,52,-2,34))
shot(3.230,'rainRail',C(-.52,.69,2.2,-8,-8,z=.21),C(.16,.89,2.,15,-13,z=.22))
shot(5.104,'whisper',C(.021,-.126,.44,59,13,1),C(.019,-.142,.251,72,4,-12),C(.019,-.14,.229,64,-7,-15))
shot(7.321,'turn',C(.171,1.227,1.06,-17,-2,z=.161),face(.84,-11,3,.136,1.345))
""")
edit('take.py',"shot(6.640,'dew'", "shot(8.486,'dew'")
cut('take.py',"shot(8.682","shot(15.503", """shot(10.729,'portrait',C(.13,1.125,1.97,-13,3,z=.122),C(.116,1.116,1.58,8,2,z=.122))
shot(11.413,'weave',C(.0,-.078,.47,27,21,8),C(.003,-.097,.39,41,39,22),
      C(.020,-.095,.34,55,18,8),C(.0,-.08,.375,63,3,-13),C(.001,-.066,.50,39,-12,-16))
""")
edit('take.py',"shot(15.503,'follow'","shot(15.74,'follow'")
edit('take.py','main=story.index(BASE+8.69)','main=story.index(BASE+10.73)')
edit('take.py','    return original(BASE+8.682,main)', '''    cam=original(BASE+10.729,main)
    s=t-BASE
    shift=(1.-step(9.53,10.729,s)) if s<12 else 1.
    cam['focus']+=7.77*shift
    cam['eye']-=cam['ahead']*7.77*shift
    cam['eye'][1]+=.20*shift
    return cam''')
edit('take.py',"if name in ('flying','chase','touching'):", """if name=='rainRail':
        u=step(3.17,5.118,elapsed)
        origin=np.array([-1.19+1.89*u,.393+.018*sin(1.39*t)+.10*u,2.207-.108*u])
        target=np.array([.08,.93+.21*u,.004])
        forward=unit(target-origin)
        right=unit(np.cross(forward,[0.,1.,0.]))
        a.update(eye=origin,ahead=forward,rightward=right,upward=np.cross(right,forward),focal=.275,focus=.73+1.33*u,aperture=.006)
    elif name in ('flying','chase','touching','whisper','weave'):""")
edit('take.py','        a[\'aperture\']=.013',"        a['aperture']=.017 if name in ('weave','whisper') else .013")
edit('take.py','step(8.39,8.68,elapsed)','step(10.45,10.73,elapsed)')
edit('shaders/maple.frag','smoothstep(8.35,8.682,clockTime)*(1.-step(10.,clockTime))','smoothstep(10.41,10.729,clockTime)*(1.-step(12.,clockTime))')
edit('shaders/post.glsl','smoothstep(8.49,8.68,clockTime)*(1.-step(9.,clockTime))','smoothstep(10.53,10.73,clockTime)*(1.-step(12.,clockTime))')
edit('film.py','import take,embrace,maple','import take,embrace,maple,drumming,voices')
edit('film.py','        settings.update(shakes=osc','        osc,light,age=voices.activation(s)\n        settings.update(excite=light,noteAge=age,pressure=voices.storm(s),shakes=osc')
edit('film.py','        if dust is not None:self.drops(dust)','        if name==\'rainRail\':dust=drumming.drops(s,t)\n        if dust is not None:self.drops(dust)')
edit('film.py','self.drops(maple.rain(s))','self.drops(drumming.rain(s))')
edit('shaders/base.glsl','uniform float near,','uniform vec4 noteAge;uniform float pressure;\nuniform float near,')
edit('shaders/particle.frag','vec3(.62,.73,.89),(.052+.13*phase)','mix(vec3(.66,.81,1.),vec3(1.,.85,.59),pow(phase,4.)),(.074+.13*phase+.335*pressure)')
edit('shaders/particle.vert','q.x*.046+q.y*.24','q.x*.054+q.y*.216')
edit('shaders/motion.glsl','p.x+=shakes[tag-180]*sin(clamp((p.y+.92)/3.32,0.,1.)*3.14159);','p.x+=shakes[tag-180]*min(1.,max(0.,(p.y+.92)*2.7))*max(.0,1.-smoothstep(-.4,1.4,p.y));')
cut('shaders/open_model.frag','        col+=vec3(.99,.84,.50)','    }\n    // TIMBER','''        int k=mat-180;
        float turned=excite[k];
        vec3 side=k<2?vec3(.98,.702,.381):vec3(.822,.916,1.);
        float wave=exp(-pow((abs(local.y+.49)-noteAge[k]*4.6)/.17,2.));
        float dotLight=.61+.39*pow(max(0.,dot(N,groove)),4.);
        float winding=.82+.18*cos(local.y*3200.+atan(N.x,N.z)*2.1);
        col=(vec3(.31,.225,.147)*.52+side*(.23+.49*dotLight)*winding);
        col+=side*(.39+.64*wave)*turned;
''')
edit('models.py','.0038-j*.00048,ivory,10+j','.0041-j*.00065,ivory,10+j')
edit('peek.py','ts=[.12,1.41,1.99,2.68,3.89,4.79,5.83,6.65,6.93,7.52,8.12,8.57,8.67,8.73,9.57,10.74,11.64,12.66,13.15,13.56,14.91,15.63,16.01,16.17,16.81,17.45,17.56,17.73,17.88,18.54,18.96,19.16,19.57,19.76,20.44,21.76]','ts=[.34,1.41,1.91,2.61,3.29,3.61,3.99,4.34,4.63,4.9,5.16,5.73,5.88,5.94,6.42,6.51,7.16,7.93,8.96,10.21,10.69,10.83,11.41,11.46,12.09,12.79,13.49,14.15,14.24,14.34,14.92,15.57,16.34,17.74,19.14,21.66]')
