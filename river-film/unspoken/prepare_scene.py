from pathlib import Path
exec(Path('configure.py').read_text().split("patch('film.py'")[0])
patch('film.py',[
("'shopSigns']","'shopSigns','guestSkin']"),
("+read('year.frag')","+read('year.frag')+'\\n'+read('guests.glsl')"),
("atlas=Image.new", "textures.append((15,Image.open('assets/anatomy/guestskin.png').convert('RGBA')))\n        atlas=Image.new"),
("self.mesh[name]=ctx.vertex_array", "if person and name.split('_')[1] in ['scholar','guest']:\n                layout=('3f 3f 3f 1f 3f 3f 3f','pos','norm','color','tag','articulation','mouthKey','cheekKey')\n            self.mesh[name]=ctx.vertex_array"),
("shader['delight']=p.joy","shader['delight']=p.joy\n            shader['acting']= (getattr(p,'talk',0.),getattr(p,'brow',0.))"),
("if p.name=='player':self.model_for('drape').render()","if p.name=='player' and self.model['tm'].value<179.316:self.model_for('drape').render()"),
("duration={'spring':.36,'passing':.09}","duration={'blossom':.21,'bare':.13,'doorway':.11}"),
("shader['acting']","shader['expressionCue']")])
patch('shaders/open_model.vert',[('in vec3 pos, norm','in vec3 mouthKey,cheekKey;\nin vec3 pos, norm')])
patch('shaders/base.glsl',[('uniform float axisX','uniform vec2 expressionCue;uniform sampler2D guestSkin;\nuniform float axisX')])
patch('shaders/aboard.glsl',[('vec3 base=express(p,articulation.xy);','vec3 base=express(p,articulation.xy);'),
('                p=base;','''                p=base;
                if(role==5 || role==6){
                    p+=mouthKey*expressionCue.x+cheekKey*delight*.47;
                    p.y+=.0042*expressionCue.y*exp(-pow((p.y-.16)/.012,2.))*smoothstep(.024,.043,p.x);
                }''')])
patch('shaders/mimic.glsl',[('float corners=mound','float corners=(role==5||role==6?.16:1.)*mound')])
patch('shaders/year.vert',[('q.y+=loose*.116','q.x+=.21*loose;\n    q.y-=.17*loose;\n    q.y+=loose*.076'),
('p.x-=loose*loose*(.188+.052*sin(8.*tm+pos.z*43.));','p.x+=loose*loose*.043*sin(8.*tm+pos.z*43.)*(1.-seating);')])
with open('shaders/year.vert','a') as f:f.write("""
if(mat==392){
    float dt=tm-190.39;
    float angle=dt*9.;
    vec3 q=pos;
    float lean=smoothstep(.46,1.08,q.x)*smoothstep(.91,1.51,q.y);
    q.xy=rot(-.29*lean)*(q.xy-vec2(.49,1.23))+vec2(.49,1.23);
    q.y+=.047*cos(angle);
    if(color.r==67.)q.y+=.14*sin(angle+4.*q.x);
    p=vec3(-.537+dt*2.37+q.x*.79,.24+q.y*.775,-.495+.001*q.z);
}
""")
