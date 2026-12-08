exec(open('work/direct.py',encoding='utf8').read().split("edit('phrasing.py'")[0])
edit('shaders/skin.glsl','    discard;\n    return vec3(.064,.019,.030);','    return vec3(.115,.038,.024);')
edit('shaders/skin.glsl','smoothstep(.0062,.00675,r)','smoothstep(.00685,.00732,r)')
edit('shaders/skin.glsl','float thick=.00225','float thick=.00195')
edit('shaders/skin.glsl','lip*.71','lip*.59')
edit('shaders/mimic.glsl','air=feeling.y','air=.52*feeling.y')
edit('shaders/aboard.glsl','                p=express(p,articulation.xy);\n            }','''                p=express(p,articulation.xy);
            }
            if(mat==700||mat==701||mat==703){
                float soften=.0022*tanh((abs(p.z)-.030)*122.);
                p.y-=soften*exp(-pow(abs(p.y-.145)/.016,2.))*smoothstep(.021,.047,p.x);
            }''')
edit('glance.py','local_z=.0078','local_z=.0069')
edit('glance.py','[51.36,.53,.77','[51.36,.39,.77')
edit('glance.py','[51.83,.58,.49','[51.83,.43,.49')
edit('glance.py','[52.24,.45,.35','[52.24,.39,.35')
edit('phrasing.py','(.019+.010*bell','(.040+.010*bell')
edit('film.py','import phrasing,glance','import phrasing,glance,pendants')
edit('film.py',"            self.model['eyes']=eyeControl","            self.model['gravity'].write(pendants.directions(t,name))\n            self.model['eyes']=eyeControl")
edit('coiffure.py','m.tube([root,top,top-[0,length,0]],.00065,gold,167,6)', 'm.tube([root,top],.00065,gold,167,6)\n        m.tube([top,top-[0,length,0]],.00065,gold,310+i,6)')
edit('coiffure.py','(.0019,.0031,.0019),pearl,167','(.0019,.0031,.0019),pearl,310+i')
edit('coiffure.py','jade if i==1 else rose,167','jade if i==1 else rose,310+i')
edit('coiffure.py','root=np.array([-.010,.102,.068*s])','kind=313+int(s>0)\n        root=np.array([-.010,.102,.068*s])')
edit('coiffure.py','],.0008,gold,167,5','],.0008,gold,kind,5')
edit('coiffure.py','(.0018,.0027,.0018),pearl,167','(.0018,.0027,.0018),pearl,kind')
edit('coiffure.py','(.0038,.007,.0036),pearl,167','(.0038,.007,.0036),pearl,kind')
edit('shaders/motion.glsl','uniform vec3 train','uniform vec3 gravity[5];\nuniform vec3 train')
cut('shaders/motion.glsl','            if(tag==167){','            if(tag==168){')
edit('shaders/motion.glsl','    }else if(tag>=400)', '''    }else if(tag>=310&&tag<=314){
        int index=tag-310;
        float y=index<3?.239+.003*float(index):.102;
        float drop=max(0.,y-p.y);
        mat4 head=playerBones[1];
        p=(head*vec4(p,1.)).xyz+drop*(gravity[index]+head[1].xyz);
        n=mat3(head)*n;
    }else if(tag>=400)''')
edit('shaders/open_model.frag','if(mat==167)col','if(mat==167||(mat>=310&&mat<=314))col')
