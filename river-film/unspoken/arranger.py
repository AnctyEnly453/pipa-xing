from pathlib import Path
exec(Path('configure.py').read_text().split("patch('film.py'")[0])
patch('salon_set.py',[('from properties import goblet','from stole import drape\nfrom properties import goblet'),
('registry=dict(gallery','registry=dict(drape=drape,finial=lambda:combPart(False),gallery'),
('x,0,-8.,5.43','x,0,-11.,5.43'),
('twigtree(m,x+.8,.0,-3.35)','twigtree(m,x+.8,-.46,-2.68)\n        twigtree(m,x+1.6,-.16,-4.34)')])
patch('film.py',[("self.model_for(p.mesh).render()","self.model_for(p.mesh).render()\n            if p.name=='player':self.model_for('drape').render()")])
patch('year.py',[
("S(171.721,'smile',C(.48,1.32,2.35,64,1,z=.02,f=.034),\n  C(.198,1.378,1.75,51,3,z=.0,f=.04),C(.037,1.444,1.36,30,1,z=0,f=.035))",
 "S(172.021,'smile',C(.362,1.306,1.86,53,3,z=-.118,f=.021),\n  C(.212,1.355,1.51,33,3,z=-.074,f=.027),C(.077,1.39,1.76,19,1,z=0,f=.027))"),
("S(174.42,'passing',C(.06,1.111,1.73,24,6,-4,z=.13,f=.02),C(-.06,.783,1.344,0,4,3,z=.15,f=.02),C(-.125,.768,1.53,-23,1,2,z=.137,f=.023))",
 "S(174.42,'passing',C(.077,1.39,1.76,19,1,z=0,f=.027),C(.0,1.104,2.26,11,2,z=.11,f=.027),C(-.186,.842,1.97,-7,2,z=.099,f=.037),C(-.196,.672,2.13,-23,1,z=.085,f=.032))"),
("cam=direction.original(t,index)","cam=direction.original(t,index+1 if shots[index][1]=='friends' and t>=CUT else index)"),
("stage.seeds[:157]","stage.seeds[:267]"),
(".009+.013*seeds",".014+.016*seeds"),
('1.06,73,1','1.16,73,1'),
('C(.49,1.334,1.79,-70','C(.56,1.334,2.41,-73'),
("C(1.02,1.127,3.55,-85,12","C(.83,1.194,3.90,-86,11")])
patch('annual_actors.py',[
("    p.bl=blink(t,[176.35,178.22])","""    whisper=interval(t,176.48,177.27,177.46,178.14)
    p.angle[2]+=.166*whisper
    p.angle[0]+=.228*whisper
    p.hands[1]=p.p+mix([.014,.019,-.138],[-.077,.533,.132],whisper),[-.137,.928,.357]
    p.bl=blink(t,[176.35,178.22])"""),
("        u=step(stand,","""        if j==4 and not day:
            continue
        u=step(stand,"""),
("        p.seated=1.-u","""        p.seated=1.-u
        p.angle[2]+=.077*push
        p.lookY=-.001
        # Each man follows her departure for a moment, still holding his gift.
        if j==2:p.angle[0]+=.27*bell(168.45,.33,t)"""),
("    if not day:actors.append(friend(t))","""    if not day:
        actors.append(friend(t))
        player,things=keeping_time(t)
        actors.append(player)
        props.extend(things)""")])
with open('annual_actors.py','a') as f:f.write("""
metal=[172.021,172.712,173.397,173.759]
def keeping_time(t):
    x=3.498
    angle=atan2(.834,place(t)-x)
    ready=step(170.44,171.56,t)
    end=step(173.759,174.04,t)
    pat=sum(bell(v,.084,t) for v in metal)
    girl=Person('aunt',x,.592+.219*ready,-.781,1.83,angle,.086+.11*pat,.097,joy=.39,mode='grip',tint=(.607,.31,.214))
    cup=girl.p+[-.092,.377,.269]
    pos=cup+[.122,.154-.068*pat+.037*end,.004]
    girl.hands[0]=cup+[0,.024,0],[.14,.65,.42]
    girl.hands[1]=pos,[-.41,.43,.74]
    return girl,[prop('finial',pos,tilt(.39-.40*pat)),prop('cup',cup,np.eye(3)*.72)]
""")
patch('shaders/year.vert',[('if(mat==387)', '''if(mat==390){
    float loose=clamp(-pos.x/.7,0.,1.);
    vec3 q=pos;
    q.y+=loose*.067*sin(tm*3.5-loose*6.37);
    q.z+=loose*.045*sin(tm*2.81-loose*5.);
    p=(playerBones[0]*vec4(q,1.)).xyz;
    surface=mat3(playerBones[0])*surface;
}
if(mat==387)''')])
patch('shaders/year.frag',[
('if(mat==389){','''if(mat==390){
        vec3 c=spring?vec3(.919,.83,.654):vec3(.967,.554,.348);
        float shine=(.52+.47*abs(dot(N,key)));
        col=c*shine+vec3(.261,.21,.129)*spec;
        col*=.961+.052*noise(local.xy*731.);
    }
    if(mat==700 && role>=4&&role<=7){
        // A fitted hairline under the cap, short over the temples and low at the nape.
        float x=local.x;
        float line=.066+.119*smoothstep(-.09,.027,x);
        line-=.03*exp(-pow((x-.015)/.012,2.));
        float hair=smoothstep(line-.0015,line+.0014,local.y);
        col=mix(col,vec3(.09,.063,.052)+.033*lit+.024*pow(edge,2.),hair);
        col*=vec3(.995,.92,.846);
    }
    if(mat==389){'''),
('vec2(-.076,-.19)','vec2(-.058,-.161)'),
("col*=1.-.36*min","col*=1.-.48*min"),
("vec3(.856,.096,.185)*(.66+.42*lit)","vec3(.817,.095,.167)*(.57+.46*lit)"),
('col*=dark;', 'col*=dark*.93;'),
('if(mat==353)col*=1.07;', 'if(mat==353)col*=1.19;\n        if(mat==233)col*=.77;\n        if(role!=2 && role!=0)col*=.82;')])
