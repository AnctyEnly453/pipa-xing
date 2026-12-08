from pathlib import Path
exec(Path('work/lighting.py').read_text('utf8').split("edit('stage.py'")[0])
edit('film.py',"        if 'host' in objects:", """        if name in ('arrival','heldBreath','bowHead'):
            bone=np.frombuffer(rig(round(t*60),look,False,scene),np.float32).reshape(-1,4,4)[1].T
            eyePoint=(bone@np.array([.062,.146,.021,1.]))[:3]
            cam['focus']=float(np.dot(eyePoint-cam['eye'],cam['ahead']))
        if 'host' in objects:""")
edit('shaders/world.glsl','float y=-.045-.028*rnd;', 'float y=-.032-.102*rnd*rnd;')
edit('shaders/world.glsl','(.34+1.1*rnd)','(.032+.72*rnd*rnd)')
edit('coiffure.py','for i in range(9):\n            u=i/8','for i in range(5):\n            u=(i+1)/6')
edit('coiffure.py','(.078+.005*cos(i),.165+.027*u','(.071+.004*cos(i),.165+.037*u')
edit('coiffure.py','(.026-.033*u,.042,.071*s),(-.008-.058*u,-.032-u*.069,.099*s)','(.021-.033*u,.073,.072*s),(-.042-.037*u,-.005-u*.095,.105*s)')
edit('coiffure.py','.005,.003,[0,0,1],u','.0036,.0021,[0,0,1],u')
edit('player.py','rouge,160,70,.078','rouge,160,74,.013')
# Tuck the start of the shawl underneath the back of the shoulder, with gravity at rest.
edit('player.py','keys=[(.129,.28,s*.079),(.107,.397,s*.099),(.036,.46,s*.115),(-.034,.48,s*.121),','keys=[(-.028,.401,s*.103),(-.079,.423,s*.100),')
edit('player.py','(-.209,.338,s*.186),(-.355,.391,s*.253),(-.582,.255,s*.39),(-.793,.18,s*.49)','(-.209,.31,s*.186),(-.355,.19,s*.253),(-.582,.21,s*.39),(-.793,.12,s*.49)')
edit('shaders/open_model.frag','if(cut>.041)silk=vec3(.845,.705,.647);','if(cut>.041){silk=vec3(.915,.756,.627);textile=.58+.20*max(0.,dot(N,keyLight));}')
edit('shaders/skin.glsl','.32+.68*sum/16.','.49+.51*sum/16.')
# Light follows the curves of the comb instead of emphasizing individual ridges.
edit('shaders/skin.glsl','spec*vec3(.16,.111,.084)*thread','spec*vec3(.12,.078,.051)*thread')
edit('shaders/skin.glsl','float browY=.159','float browY=.159+.0013*(1.-smoothstep(0.,.73,u))*bell2((tm-50.35)/.64)')
edit('shaders/aboard.glsl','            if(mat==700 && p.y<.025)','''            if(mat==700){
                // Relax the corners of the mouth on the held breath.
                float exhale=exp(-pow(abs(tm-50.38)/.70,2.));
                p.y+=.0014*exhale*smoothstep(.007,.019,abs(p.z))*exp(-pow(abs(p.y-.089)/.011,2.));
            }
            if(mat==700 && p.y<.025)''')
