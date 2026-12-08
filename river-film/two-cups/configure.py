from pathlib import Path
def patch(file,changes):
    p=Path(file)
    s=p.read_text(encoding='utf-8-sig')
    for a,b in changes:
        assert a in s,a
        s=s.replace(a,b)
    p.write_text(s,encoding='utf8')
patch('film.py',[
('import direction,blocking_days as movement','import direction,blocking_days as movement,year'),
('default=movement.START','default=year.START'),('default=movement.END','default=year.END'),
("read('capital.vert')+","read('capital.vert').replace('p=(propPlacement*',read('year.vert')+'\\np=(propPlacement*')+"),
("+read('capital.frag')","+read('capital.frag')+'\\n'+read('year.frag')"),
('(8192,3072)','(2048,768)'),
("duration={'smooth':.09,'street':.21,'lesson':.11,'curtain':.10,'powder':.09,'offer':.09}","duration={'spring':.36,'passing':.09}"),
("if environment:self.ensemble(guests+cast,props)","if environment:self.ensemble(guests+cast,props)\n        if environment=='courtyard':self.drops(year.flakes(t))"),
("settings.update(capitalLight=", "settings.update(axisX=float(year.place(t)),capitalLight=")])
patch('shaders/base.glsl',[('uniform float capitalLight;','uniform float axisX,capitalLight;'),('vec3 p=world-vec3(.0,1.5,.02);','vec3 p=world-vec3(axisX,1.5,.02);')])
patch('shaders/world.glsl',[('if(stage==14.||stage==15.)sky=', 'if(stage==19.)sky=mix(vec3(1.,.89,.76),vec3(.407,.703,.965),smoothstep(0.,.48,ray.y));\n        if(stage==18.)sky=mix(vec3(.39,.308,.448),vec3(.063,.148,.347),smoothstep(-.19,.41,ray.y));\n        if(stage==14.||stage==15.)sky=')])
