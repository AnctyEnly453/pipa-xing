from pathlib import Path
exec(Path('work/lighting.py').read_text('utf8').split("edit('stage.py'")[0])
edit('shaders/aboard.glsl','if(mat==700 && p.y<.025){float wide=length(p.xz);if(wide>.051)p.xz*=.051/wide;}', '''if(mat==700){
                float r=length(p.xz);
                float width=.039+.049*smoothstep(.027,.062,p.y);
                if(p.y<.062&&r>width)p.xz*=width/r;
                p.y-=.029*(1.-smoothstep(.003,.036,p.y));
                p.x-=.0037*exp(-pow(abs(p.y-.087)/.012,2.))*smoothstep(.045,.067,p.x);
            }''')
cut('player.py','    # A soft white silk','    return m\ndef lute()', '''    profile(m,[(.453,-.017,.062,.080),(.495,-.017,.054,.058),(.518,-.017,.049,.048)],(.87,.67,.57),160,64,.004)
''')
edit('shaders/open_model.frag','col=silk*textile+.13*moonlight*rim+.10*lampcolor*spec;','''if(mat==160&&cut_dummy_placeholder){
            float oblique=local.y+.79*local.z-.468;
            float collar=smoothstep(.012,.009,abs(oblique));
            silk=mix(vec3(.919,.690,.564)+pet*vec3(.18,.167,.106),vec3(.801,.452,.32),.58*collar);
            silk+=.146*exp(-pow((abs(oblique)-.008)*780.,2.));
        }
        col=silk*textile+.13*moonlight*rim+.10*lampcolor*spec;'''.replace('cut_dummy_placeholder','local.y-.325-abs(local.z+.01)*1.83>.041'))
edit('shaders/skin.glsl','color+=vec3(.67,.65,.83)*side*pow(fres,.62)*(.4+.60*thread);','color+=vec3(.68,.72,.94)*side*pow(fres,.62)*(.4+.60*thread);')
edit('story.py','face(.57,-3,2,.124,1.374),face(.72,-9,1,.174,1.38)','face(.64,2,2,.115,1.374),face(.72,1,1,.142,1.369)')
edit('phrasing.py','51.10,1.11,.012,.41,.035','51.10,1.11,.012,.53,.035')
