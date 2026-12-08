from pathlib import Path
import os,subprocess,time,argparse

import numpy as np
import moderngl as gl
from PIL import Image,ImageDraw
from models import boat
from shore import shore
from reeds import reedbank
from landing import pier, foreground
from mount import horse
from wardrobe import men
from performance import palette,horse_state
from objects import leaf, twig, porcelain
from blocking import camera, leafpose, cups, rng, particles, shot, accent, DURATION
from poem import title,words,settings
full="""out vec2 uv;
void main(){
    uv=vec2(float((gl_VertexID<<1)&2),float(gl_VertexID&2));
    gl_Position=vec4(2.*uv-1.,0.,1.);
}"""
def read(name):return Path(__file__).parent.joinpath('shaders',name).read_text()
base='#version 330\n'+read('base.glsl')+'\n'
from film import ctx
from continuity import Ensemble
def program(v,f):
    pr=ctx.program(vertex_shader=base+v,fragment_shader=base+f)
    slots=['grit','panorama','ornament','reflection','windowTex','picture','lettering','shadowMap']
    for j,k in enumerate(slots):
        if k in pr:pr[k]=j
    return pr
def uniform(pr,values):
    for k,v in values.items():
        if k in pr:pr[k]=tuple(v) if isinstance(v,np.ndarray) else v

class Engine:
    def __init__(self,w,h):
        self.ensemble=Ensemble()
        self.size=(w,h)
        self.jitter=(0.,0.)
        self.world=program(full,read('world.glsl'))
        self.model=program(read('open_model.vert').replace('// ACTING',read('acting.glsl')),read('open_model.frag').replace('// COAT',read('coat.glsl')))
        self.particle=program(read('particle.vert'),read('particle.frag'))
        self.post=program(full,read('post.glsl').replace('// VERSE', read('verse.glsl')))
        self.mix=program(full,"in vec2 uv;uniform sampler2D picture; uniform float weight;out vec4 result; void main(){result=texture(picture,uv)*weight;}")
        self.blank={p:ctx.vertex_array(p,[]) for p in [self.world,self.post,self.mix]}
        self.tex=[]
        noise=ctx.texture((256,256),3,rng.integers(0,256,(256,256,3),dtype=np.uint8).tobytes())
        noise.build_mipmaps()
        self.tex.append(noise)
        noise.use(0)
        sky=program(full,read('sky.glsl'))
        pano=ctx.texture((8192,3072),4,dtype='f1')
        self.tex.append(pano)
        target=ctx.framebuffer(pano)
        target.use()
        ctx.vertex_array(sky,[]).render(vertices=3)
        pano.build_mipmaps()
        pano.use(1)
        for slot,im in [(2,title()),(6,words())]:
            tx=ctx.texture(im.size,4,im.transpose(Image.Transpose.FLIP_TOP_BOTTOM).tobytes())
            tx.repeat_x=tx.repeat_y=False
            tx.build_mipmaps()
            tx.anisotropy=8.0
            self.tex.append(tx)
            tx.use(slot)
        self.mesh={}
        for name,gen in [('boat',boat),('shore',shore),('pier',pier),('horse',horse),('men',men),('reeds',reedbank),('leaf',leaf),('twig',twig),('porcelain',porcelain),('foreground',foreground)]:
            cached=Path('work','overture_'+name+'.npy')
            if not cached.exists() or max(Path(p).stat().st_mtime for p in ['models.py','shore.py','objects.py','landing.py','mount.py','wardrobe.py'])>cached.stat().st_mtime:
                np.save(cached,gen().array())
            buf=ctx.buffer(np.load(cached).tobytes())
            self.mesh[name]=ctx.vertex_array(self.model,[(buf,'3f 3f 3f 1f','pos','norm','color','tag')])
        self.pbuffer=ctx.buffer(reserve=240000,dynamic=True)
        self.pvao=ctx.vertex_array(self.particle,[(self.pbuffer,'3f 1f 1f 1f /i','pos','radius','kind','spin')])
        def frame(dtype='f2'):
            col=ctx.texture(self.size,4,dtype=dtype)
            col.repeat_x=col.repeat_y=False
            depth=ctx.depth_renderbuffer(self.size)
            return ctx.framebuffer(col,depth)
        self.shadow=ctx.depth_texture((1536,1536))
        self.shadow.repeat_x=self.shadow.repeat_y=False
        self.shadow.compare_func=''
        self.shadow.filter=(gl.LINEAR,gl.LINEAR)
        self.shadowFbo=ctx.framebuffer(depth_attachment=self.shadow)
        self.shadow.use(7)
        self.shadowTime=-1
        self.ref=frame()
        self.raw=frame()
        self.window=frame()
        self.out=frame('f1')
        self.sum=frame('f2')
        self.ref.color_attachments[0].use(3)
        self.window.color_attachments[0].use(4)
        ctx.depth_func='<='
        self.haveWindow=False
    def drops(self,data):
        self.pbuffer.write(data.astype(np.float32).tobytes())
        self.pvao.render(gl.TRIANGLE_STRIP,vertices=4,instances=len(data))
    def draw(self,t,stage,target):
        cam=camera(t,stage)
        if stage==2:cam["focal"]*=1.27
        light=[(-3.56,2.704,-.68),(.3,1.45,-.77),(-1.277,1.86,.768)][stage]
        pos=np.array(light)-cam['eye']
        z=max(.01,np.dot(pos,cam['ahead']))
        lamp=(.5+.5*np.dot(pos,cam['rightward'])/z/cam['focal']*self.size[1]/self.size[0],.5+.5*np.dot(pos,cam['upward'])/z/cam['focal'])
        at,rot=leafpose(t)
        a,b=cups(t)
        params=dict(lamplight=light,leafAt=at,cupL=a,cupR=b,beat=accent(t),
                    showLyrics=float(target is not self.window),jitter=self.jitter,size=self.size,tm=t,stage=float(stage),
                    rain=0.,flipY=1.,lamp=lamp,lampOn=float(stage!=1),**cam,**settings(t))
        for pr in [self.world,self.model,self.particle,self.post]:uniform(pr,params)
        self.model['leafMat'].write(rot.T.astype('f4').tobytes())
        if stage!=1:
            self.model['joints'].write(palette(t,stage==2).transpose(0,2,1).tobytes())
            pos,sag,roll,poll,feet=horse_state(t)
            self.model['mountAt'].value=tuple(pos)
            birth=8.35 if t<9.7 else 9.88
            start,drop,_,angle,_=horse_state(birth)
            self.post['vaporOrigin'].value=tuple(start+[-.4-.89*np.cos(angle)-.20*np.sin(angle),1.22+.20*np.cos(angle)-.89*np.sin(angle)+drop,.07])
            self.model['mountLoad'].value=(sag,roll,poll)
            self.model['footOffset'].write(feet.astype('f4').tobytes())
        visible=[['pier','horse','men','shore','twig','leaf','reeds'],['porcelain'],['boat','shore','foreground']][stage]
        ctx.enable_only(gl.DEPTH_TEST)
        if stage==0 and self.shadowTime!=round(t*60):
            self.shadowTime=round(t*60)
            self.shadowFbo.use()
            self.shadowFbo.clear(depth=1.)
            self.model['shadowPass']=1
            for item in ['horse','men','pier']:self.mesh[item].render()
            self.model['shadowPass']=0
        if stage!=1:
            self.ref.use()
            self.ref.clear()
            self.model['flipY']=-1.
            for name in visible:
                if name=='boat':self.ensemble.draw(params,-1.,t)
                else:self.mesh[name].render()
            self.model['flipY']=1.
        self.raw.use()
        self.raw.clear()
        self.blank[self.world].render(vertices=3)
        for name in visible:
            if name=='boat':self.ensemble.draw(params,1.,t)
            else:self.mesh[name].render()
        droplets=particles(t,stage)
        if len(droplets):self.drops(droplets)
        ctx.enable_only(0)
        tex=self.raw.color_attachments[0]
        tex.build_mipmaps()
        tex.use(5)
        target.use()
        self.blank[self.post].render(vertices=3)
    def single(self,t):
        stage=shot(t)
        if stage==1 and t>14.89:
            self.draw(t,2,self.window)
        self.draw(t,stage,self.out)
    def pixels(self,t,samples=1,fps=30):
        if samples==1:
            self.single(t)
            return self.out.read(components=3,alignment=1)
        self.sum.use()
        self.sum.clear()
        self.mix['weight']=1/samples
        for j in range(samples):
            self.jitter=[(-.375,-.125),(.125,-.375),(-.125,.375),(.375,.125)][j%4]
            clock=t+((j+.5)/samples-.5)*.60/fps
            if shot(clock)!=shot(t):clock=t
            self.single(max(0.,clock))
            self.sum.use()
            ctx.enable_only(gl.BLEND)
            ctx.blend_func=(gl.ONE,gl.ONE)
            self.out.color_attachments[0].use(5)
            self.blank[self.mix].render(vertices=3)
        return self.sum.read(components=3,alignment=1)
    def still(self,t):
        return Image.frombytes('RGB',self.size,self.pixels(t)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)

