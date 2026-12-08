from pathlib import Path
def edit(file,a,b):
    f=Path(file)
    text=f.read_text('utf8')
    assert a in text,a
    f.write_text(text.replace(a,b),'utf8')
def cut(file,start,stop,new=''):
    text=Path(file).read_text('utf8')
    a=text.index(start)
    edit(file,text[a:text.index(stop,a+len(start))],new)
edit('phrasing.py','from math import','import glance\nfrom math import')
edit('phrasing.py','    body=turn(yaw)', '''    cant=0.
    if not memory:
        yaw,pitch,look,nod,cant=glance.pose(t,(yaw,pitch,look,nod))
        if stand: py-=glance.lowering(t)
    body=turn(yaw)''')
edit('phrasing.py','    head=turn(look)@tilt(nod)','    head=turn(look)@tilt(nod)@spin(cant)')
edit('phrasing.py','    orient=turn', '''    if not memory:
        amount=glance.breath(t)
        # Rotate around the atlas; keep the neck seated in the collar.
        pivot=A([-.025,.067,0.])
        neck+=(turn(look)@tilt(pitch)-head)@pivot
        neck+=A([-.24*amount,amount*.86,.08*amount])
    orient=turn''')
edit('phrasing.py','    targets=grip', '''    if not memory:
        bones[0][:3,1]*=1.+.68*amount/.492
    targets=grip''')
edit('phrasing.py','(.034+.008*bell(45.54,.4,t))','(.019+.010*bell(45.54,.4,t))')
edit('story.py',"S(48.85,'heldBreath',C(.033,1.061,1.22,21,7,z=.204),face(1.01,11,4,.073,1.372),face(.64,2,2,.115,1.374),face(.72,1,1,.142,1.369))","S(48.59,'heldBreath',face(.95,3,0,.055,1.30),face(.72,-4,-1,.061,1.354),face(.65,-9,1,.087,1.365),face(.69,-12,1,.094,1.339))")
edit('story.py',"S(51.93,'pressure'", "S(52.66,'pressure'")
edit('story.py','face(.68,0,2,.019,1.807),face(.81,0,3,.036,1.798)','face(.72,0,1,.025,1.792),face(.66,2,1,.059,1.78)')
edit('story.py','face(.76,24,4,.066,1.38),face(.78,5,-3,.143,1.30),C(.125,1.25,1.58,-16,2)','face(.72,-11,3,.084,1.35),face(.78,-14,1,.090,1.33),C(.102,1.238,1.13,-17,1)')
edit('film.py','import phrasing','import phrasing,glance')
edit('film.py',".replace('// ABOARD',read('aboard.glsl'))", ".replace('// ABOARD',read('aboard.glsl')).replace('// MIMIC',read('mimic.glsl'))")
edit('film.py',"        if name in ('arrival','heldBreath','bowHead'):\n            bone=", "        if 'woman' in objects:\n            bone=")
edit('film.py','            eyePoint=', '''            eyeControl,emotion=glance.controls(t,bone[:3,:3])
            self.model['eyes']=eyeControl
            self.model['feeling']=emotion
        if name in ('arrival','heldBreath','bowHead'):
            eyePoint=''')
edit('shaders/base.glsl','uniform int shadowPass;','uniform int shadowPass;\nuniform vec4 eyes,feeling;')
edit('shaders/open_model.vert','// ACTING','out vec2 rimGuide;\n// MIMIC\n// ACTING')
edit('shaders/open_model.vert','    local=pos;', '    rimGuide=articulation.xy;\n    local=pos;')
edit('shaders/open_model.frag','// PORTRAIT','in vec2 rimGuide;\n// PORTRAIT')
cut('shaders/aboard.glsl','            if(mat==700){\n                // Relax','            if(mat==700){\n                float r', '''            if(mat==700||mat==703){
                p=express(p,articulation.xy);
            }
''')
cut('shaders/aboard.glsl','            if(mat==700||mat==703){\n                float area','        }\n        p=(b')
edit('shaders/skin.glsl','+.0013*(1.-smoothstep(0.,.73,u))*bell2((tm-50.35)/.64)','')
cut('shaders/skin.glsl','            float linerY=', '            float top=', '''            float linerY=rimGuide.x+.00015;
            float line=max(y-linerY,0.);
            float thicker=mix(.00055,.0010,smoothstep(.021,.039,z));
            float lineMask=bell2((y-linerY)/thicker)*smoothstep(.017,.022,z)*(1.-smoothstep(.0385,.043,z));
            skin=mix(skin,vec3(.127,.034,.041),.90*lineMask*front);
            float wing=smoothstep(.0365,.040,z)*(1.-smoothstep(.041,.047,z))*bell2((y-.1488-(z-.040)*.30)/.00061)*front;
            skin=mix(skin,vec3(.127,.047,.041),.56*wing);
''')
cut('shaders/skin.glsl','        float glance=', '        float r=length(p);', '''        vec2 globe=vec2(local.z-.02935*sign(local.z),y-.14509);
        vec2 p=globe-eyes.xy;
''')
edit('shaders/skin.glsl','smoothstep(.007,.0074,r)','smoothstep(.0062,.00675,r)')
cut('shaders/skin.glsl','        vec2 high=', '        return color;', '''        // Reflection stays on the cornea while the iris turns underneath.
        vec2 high=vec2(-.0023,.00071);
        color+=vec3(.99,.91,.72)*bell2(length((globe-high)/vec2(.00088,.00112)));
        color+=moonlight*.37*bell2(length(globe-vec2(.0014,-.0030))/.00047);
''')
edit('portrait_render.py','end=4072/60','end=3580/60')
edit('portrait_render.py','琵琶女-灯下初见','琵琶女-欲语还休')
edit('portrait_render.py','st=26.97:d=0.26','st=18.76:d=0.27')
