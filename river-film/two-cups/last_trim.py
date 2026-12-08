from pathlib import Path
exec(Path('configure.py').read_text().split("patch('film.py'")[0])
patch('shaders/tide.vert',[('p.z*=1.-.17*roll*v;', '''p.z*=1.-.17*roll*v;
        float settle=smoothstep(195.53,196.62,tm);
        vec3 draped=vec3(-.079-.101*v+.028*cos(a)+.007*sin(11.*a),
            .25-.465*v+.017*cos(a*4.),sin(a)*(.040+.068*v));
        p=mix(p,draped,settle);''')])
patch('currents.py',[
("prop('manifest',invoice,releasePaper)","prop('manifest',invoice+[.014,-.028,.011],releasePaper)"),
("invoice+[.057,.017,.003]","invoice+release_edge(t)"),
("def trade(t):","def release_edge(t):\n    return np.array([.029,.032,-.014])\n\ndef trade(t):")])
patch('year.py',[
('3.89,35,4','3.62,32,4'),
("C(.671,1.388,4.79,-37,2,z=1.144)","C(.721,1.365,4.47,-34,2,z=1.22)"),
("C(.349,1.36,2.99,-28,2,z=.71)","C(.379,1.349,2.91,-30,2,z=.71)"),
("C(-.23,1.926,1.07,118,2,z=-1.043)","C(-.185,1.921,1.14,105,1,z=-1.043)")])
patch('shaders/tide.frag',[('if(stage==27.)col*=.86;','if(stage==27.)col*=.93;')])
patch('shaders/open_model.frag',[('result=vec4(col,flipY<0.?1.:dot(world-eye,ahead));','if(any(isnan(col))||any(isinf(col)))col=clamp(dye,vec3(.01),vec3(.85))*.77;\n    result=vec4(clamp(col,vec3(0.),vec3(8.)),flipY<0.?1.:dot(world-eye,ahead));')])
patch('shaders/world.glsl',[('result=vec4(col,d);','if(any(isnan(col))||any(isinf(col)))col=vec3(.166,.182,.239);\n    result=vec4(clamp(col,vec3(.0),vec3(8.)),d);')])
