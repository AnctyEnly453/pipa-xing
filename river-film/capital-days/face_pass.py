from pathlib import Path
exec(Path('studio_setup.py').read_text(encoding='utf8').split("edit('film.py'")[0])
edit('company.py',[
("    mask=face[:,9]<705","""    if male:
        head=np.load('assets/anatomy/poet.npz')['mesh'].copy()
        face=np.concatenate((head,face[face[:,9]>=705]))
    # Preserve the eye spacing while varying jaw breadth between actors.
    mask=face[:,9]<705"""),
("        face[mask,0]+=.008*np.exp", "        face[mask,0]+=.0015*np.exp"),
(("            profile(m,[(-.034,.058", "    else:\n        # Existing"),'''            # Beard grows out of a shaded area of the jaw, with tapered ends.
            for k in range(254):
                z=rng.uniform(-.025,.025)
                length=.046+rng.random()*.035-abs(z)*1.48
                x=.065-.28*abs(z)+rng.uniform(-.004,.003)
                y=.061+rng.random()*.014
                c=rng.choice([(.32,.269,.223),(.43,.397,.341),(.62,.59,.532)])
                m.tube([(x-.003,y,z),(x+.008,y-.017,z*.92),(x+.005,y-length*.68,z*.70),(x-.005,y-length,z*.44)], [.0015,.0018,.0013,.00028],c,342,4)
'''),
("if kind=='companion':\n        face", "if kind=='companion':\n        face")])
edit('shaders/skin.glsl',[
('float occ=occlusion(world);','float occ=mix(.90,occlusion(world),capitalLight>.5?.21:.78);'),
('vec3 tint=vec3(.366,.338,.359)+vec3(.681,.649,.569)*light;', '''vec3 tint=vec3(.366,.338,.359)+vec3(.681,.649,.569)*light;
        if(capitalLight>.5) {
            vec3 keyDir=normalize(vec3(.68,.48,.55));
            float lit=smoothstep(-.61,.94,dot(N,keyDir));
            tint=vec3(.488,.448,.442)+vec3(.481,.484,.457)*lit;
            bloom*=.58;
        }''')])
edit('shaders/capital.frag',[
('vec3(.844,.652,.527)*(.53+.51*key)','vec3(.845,.692,.583)*(.48+.47*key)'),
('skin=mix(skin,vec3(.135,.079,.058),front*(brow*.89+mustache*(role==5?.21:.78)));', '''float beard=(1.-smoothstep(.057,.077,y))*(1.-smoothstep(.017,.032,z));
            float lip=bell2((y-.087)/.0048)*(1.-smoothstep(.012,.024,z));
            skin=mix(skin,vec3(.43,.218,.182),lip*.61);
            skin=mix(skin,vec3(.146,.104,.074),front*(brow*.93+mustache*(role==5?.233:.68)+.39*beard));
            skin+=vec3(.041,.019,.012)*bell2((y-.127)/.018);
'''),
('col=mix(col,skin,.87);','col=mix(col,skin,.82);'),
('col+=vec3(.052,.039,.035);','col+=vec3(.015,.011,.009);'),
('if(mat==700||mat==705||mat==706)col+=vec3(.062,.049,.031)*day;', '''if(mat==700||mat==705||mat==706)col+=vec3(.019,.013,.008)*day;
    if(mat==700){
        float jaw=(1.-smoothstep(.026,.052,local.y))*smoothstep(-.037,.018,local.x);
        col*=1.-.14*jaw;
    }'''),
('col*=1.-.66*shape','col*=1.-.49*shape')])
edit('coiffure.py',[(("        for i in range(4):\n            u=i/3","        # Two soft side"),'''        lock(m,[(.031,.190,.060*s),(.033,.154,.067*s),(.026,.123,.069*s),(.028,.092,.065*s),(.011,.068,.061*s)],
             .0033,.0016,[0,0,1],.1)
''')])
edit('blocking_days.py',[
("-.40*step(161.37,162.26,t)", "-.37*step(161.37,162.26,t)"),
("teacher.hands[0]=pos","teacher.lookY=.0006\n    teacher.hands[0]=pos"),
("p.lookY=-.0035+.003*end","p.lookY=-.0035+.0043*end"),
("p.close=.11*proud","p.close=.106*proud\n    p.angle[1]-=.106*proud"),
("140,","140,") ] if False else [
("teacher.hands[0]=pos","teacher.lookY=.0006\n    teacher.hands[0]=pos"),
("p.lookY=-.0035+.003*end","p.lookY=-.0035+.0043*end"),
("p.close=.11*proud","p.close=.106*proud\n    p.angle[1]-=.106*proud")])
