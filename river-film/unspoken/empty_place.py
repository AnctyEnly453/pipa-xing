from pathlib import Path
p=Path('chambers.py')
s=p.read_text().replace('import numpy as np','import numpy as np\nimport shawl')
x=s.index('        m.grid',s.index('# A folded shawl'))
s=s[:x]+'        shawl.left(m)\n'+s[s.index('    return m',x):]
s=s.replace('registry=dict(party=party','registry=dict(wrap=shawl.worn,party=party')
p.write_text(s)
p=Path('after_party.py')
s=p.read_text().replace('return [lady,woman],[],[]',"return [lady,woman],[],[prop('wrap',woman.p,turn(woman.yaw)@tilt(woman.angle[2]))]")
p.write_text(s)
with open('shaders/guests.glsl','a') as f:f.write("""
if(mat==394){
    float light=.57+.33*abs(dot(N,normalize(vec3(.41,.69,.46))));
    vec2 q=vec2(local.x+local.z,local.y)*31.;
    vec2 t=fract(q)-.5;
    float flower=exp(-abs(length(t)-.22-.06*cos(5.*atan(t.y,t.x)))*39.);
    col=vec3(.834,.397,.327)*light+vec3(.54,.39,.15)*flower*.61;
}
""")
