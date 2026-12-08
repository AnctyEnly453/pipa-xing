from pathlib import Path
import os,subprocess,time,argparse

import numpy as np
import moderngl as gl
from PIL import Image,ImageDraw
from models import pipa,boat
from shore import shore
from ornament import inlay
from captions import config,words as atlas
def settings(t):return config(t+4072/60.)
from cascade.movement import camera, rng, is_instrument, smooth, water_particles, raindrops, instrument_particles, PASS, LAND, ECHO
from cascade.score import dynamics, punch, HITS
from cascade.gestures import pick_pose,plectrum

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
    slots=['grit','panorama','ornament','reflection','windowTex','picture','lettering']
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
        self.model=program(read('model.vert'),read('model.frag'))
        self.particle=program(read('particle.vert'),read('particle.frag'))
        self.post=program(full,read('post.glsl').replace('// VERSE', read('verse.glsl')))
        self.crown=program(read('crown.vert'),read('crown.frag'))
        self.mix=program(full,"in vec2 uv;uniform sampler2D picture; uniform float weight;out vec4 result; void main(){result=texture(picture,uv)*weight;}")
        self.blank={p:ctx.vertex_array(p,[]) for p in [self.world,self.crown,self.post,self.mix]}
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
        for slot,im in [(2,inlay()),(6,atlas())]:
            tx=ctx.texture(im.size,4,im.transpose(Image.Transpose.FLIP_TOP_BOTTOM).tobytes())
            tx.repeat_x=tx.repeat_y=False
            tx.build_mipmaps()
            tx.anisotropy=8.0
            self.tex.append(tx)
            tx.use(slot)
        self.mesh={}
        for name,gen in [('boat',boat),('shore',shore),('pipa',pipa),('plectrum',plectrum)]:
            cached=Path('work','cascade_'+name+'.npy')
            if not cached.exists() or max(Path('models.py').stat().st_mtime,Path('shore.py').stat().st_mtime)>cached.stat().st_mtime:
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
        pos=np.array([-1.277,1.86,.768])-cam['eye']
        z=max(.01,np.dot(pos,cam['ahead']))
        lamp=(.5+.5*np.dot(pos,cam['rightward'])/z/cam['focal']*self.size[1]/self.size[0],.5+.5*np.dot(pos,cam['upward'])/z/cam['focal'])
        motion,shine=dynamics(t)
        offset,visible=pick_pose(t)
        hidden=target is self.window
        bias=.0
        if hidden:bias*=smooth((t-8.25)/.43)
        lamp=(lamp[0]+bias,lamp[1])
        rainWood=float(smooth((t-3.213)/.077)*(1.-smooth((t-4.91)/.188)))
        elapsed=t-max([a for a,typ,w,*rest in HITS if a<=t and w>.71] or [-5])
        params=dict(rainWood=rainWood,hitAge=elapsed,bias=bias,pickAt=offset,excite=shine,beat=punch(t),showLyrics=float(not hidden),jitter=self.jitter,size=self.size,tm=t,flipY=1.,stage=float(stage),rain=.22,shakes=motion,
                    lamp=lamp,lampOn=float(not stage),**cam,**settings(t))
        for p in [self.world,self.model,self.particle,self.crown,self.post]:uniform(p,params)
        ctx.enable_only(gl.DEPTH_TEST)
        if not stage:
            self.ref.use()
            self.ref.clear()
            self.model['flipY']=-1.
            self.ensemble.draw(params,-1.,t+4072/60.)
            self.model['flipY']=1.
        self.raw.use()
        self.raw.clear()
        self.blank[self.world].render(vertices=3)
        if stage:
            self.mesh['pipa'].render()
            if visible:self.mesh['plectrum'].render()
            self.drops(instrument_particles(t))
        else:
            self.ensemble.draw(params,1.,t+4072/60.)
            self.mesh['shore'].render()
            if LAND<t<LAND+.84 or ECHO<t<ECHO+.63:
                self.blank[self.crown].render(gl.TRIANGLE_STRIP,vertices=722,instances=15)
            self.drops(water_particles(t))
            ctx.enable(gl.BLEND)
            ctx.blend_func=(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ZERO,gl.ONE)
            self.raw.depth_mask=False
            self.drops(raindrops(t))
            self.raw.depth_mask=True
        ctx.enable_only(0)
        tex=self.raw.color_attachments[0]
        tex.build_mipmaps()
        tex.use(5)
        target.use()
        self.blank[self.post].render(vertices=3)
    def single(self,t):
        stage=is_instrument(t)
        if t<PASS and (not self.haveWindow or t>4.3):
            self.draw(t,False,self.window)
            self.haveWindow=True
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
            if is_instrument(clock)!=is_instrument(t):clock=t
            self.single(max(0.,clock))
            self.sum.use()
            ctx.enable_only(gl.BLEND)
            ctx.blend_func=(gl.ONE,gl.ONE)
            self.out.color_attachments[0].use(5)
            self.blank[self.mix].render(vertices=3)
        return self.sum.read(components=3,alignment=1)
    def still(self,t):
        return Image.frombytes('RGB',self.size,self.pixels(t)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)

