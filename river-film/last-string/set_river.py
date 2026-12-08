from pathlib import Path
exec(Path('configure.py').read_text().split("patch('film.py'")[0])
patch('film.py',[
("'+read('guests.glsl')","'+read('guests.glsl')+'\\n'+read('tide.frag')"),
("read('year.vert')+'\\np=","read('year.vert')+'\\n'+read('tide.vert')+'\\np="),
("read('world.glsl')","read('world.glsl').replace('// WAKE',read('freight_wake.glsl'))"),
("['scholar','guest','traveller','elder','visitor']","['scholar','guest','traveller','elder','visitor','merchant','poet']"),
("shader['feeling']=(.06,.065,.10,.1)","shader['feeling']=getattr(p,'feel',(.13,.085,.10,.12))"),
("settings.update(axisX=float(year.place(t)),capitalLight=float(bool(environment)),clockTime=t,near=.0075,warmth=.65 if environment else 0.)","settings.update(year.settings(t,name))"),
("if look in (0,5,7,9)","if look in (0,5,7,9,23,24,25,27)"),
("            self.model['flipY']=1.","            if environment:self.ensemble(cast,props)\n            self.model['flipY']=1."),
('textures.append((14,mask()))','''atlas=Image.new('RGB',(768,256))
        draw=ImageDraw.Draw(atlas)
        large=ImageFont.truetype('C:/Windows/Fonts/simkai.ttf',175)
        draw.text((128,122),'茶',fill='white',font=large,anchor='mm')
        small=ImageFont.truetype('C:/Windows/Fonts/simkai.ttf',37)
        for j,s in enumerate(['浮梁茶引','春茶陸箱','細茶貳籠','茶價已付','水路起運','收訖']):
            for i,ch in enumerate(s):draw.text((693-67*j,47+46*i),ch,fill='white',font=small,anchor='mm')
        textures.append((14,atlas.convert('RGBA')))'''),
("duration={'blossom':.21,'bare':.13,'doorway':.11}","duration={'knot':.21,'pair':.12,'setCup':.30,'flower':.34,'palm':.12,'talk':.37,'held':.12,'dozing':.27,'watch':.15,'alike':.18}"),
('(2048,768)','(4096,1536)'),
('max(t,166.655)','max(t,193.28)')])
patch('shaders/base.glsl',[('uniform vec2 expressionCue;', 'uniform float veilUp;uniform vec3 shipAt,torchAt;\nuniform vec2 expressionCue;')])
patch('shaders/world.glsl',[
('if(stage>=12.)','if((stage>=12.&&stage<23.)||stage==26.)'),
('if(stage==19.)','if(stage==19.||stage==26.)'),
('        vec3 normal=normalize(vec3(n.x,1.,n.y));','        // WAKE\n        vec3 normal=normalize(vec3(n.x,1.,n.y));'),
('col=mix(col,ref.rgb','col+=vec3(.87,.82,.71)*wakeFoam;\n        col=mix(col,ref.rgb'),
("    if(warmth>.0){","""    if(stage==25. || stage==27.){
        col*=vec3(.81,.82,.93);
        vec3 dir=normalize(torchAt-eye);
        if(stage==25.)col+=vec3(.851,.39,.109)*exp(-length(dir-ray)*39.);
    }
    if(warmth>.0){""")])
patch('river_people.py',[
("def dress():","""def dress():
    base=np.load('work/person_player.npy')
    main=base[~np.isin(base[:,9],[169,167,342])]
    hair=np.load('work/styled.npy')
    hair=hair[np.isin(hair[:,9],[169,167])]
    np.save('work/person_singer.npy',np.concatenate((main,np.pad(hair,((0,0),(0,3))))))
""")])
