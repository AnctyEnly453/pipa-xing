from pathlib import Path
import os,subprocess,time,argparse
os.chdir(Path(__file__).resolve().parent)
import numpy as np
import moderngl as gl
from PIL import Image,ImageDraw
import story, stage, player, captions, anatomy
import direction,blocking_days as movement,year
from PIL import ImageFont
identity=np.eye(4,dtype="f4").tobytes()
from functools import lru_cache
from ornament import inlay
import phrasing,glance,pendants,recital,remember,witness
rng=np.random.default_rng(411)
full="""out vec2 uv;
void main(){
    uv=vec2(float((gl_VertexID<<1)&2),float(gl_VertexID&2));
    gl_Position=vec4(2.*uv-1.,0.,1.);
}"""
def read(name):return Path('shaders',name).read_text()
base='#version 330\n'+read('base.glsl')+'\n'+read('narrative.glsl')+'\n'
ctx=gl.create_standalone_context()
def program(v,f):
    pr=ctx.program(vertex_shader=base+v,fragment_shader=base+f)
    slots=['grit','panorama','ornament','reflection','windowTex','picture','lettering','shadowMap','nacre','manuscript','skinMap','hairMap','browMap','lashMap','shopSigns','guestSkin']
    for j,k in enumerate(slots):
        if k in pr:pr[k]=j
    return pr
def uniform(pr,values):
    for k,v in values.items():
        if k in pr:pr[k]=tuple(v) if isinstance(v,np.ndarray) else v

class Engine:
    def __init__(self,w,h):
        self.size=(w,h)
        self.jitter=(0.,0.)
        self.world=program(full,read('stream.glsl')+read('world.glsl').replace('vec3 ray=beam(uv);','vec3 ray=beam(uv);'+read('lodging.sky')).replace('// WAKE',read('freight_wake.glsl')))
        self.model=program(read('open_model.vert').replace('    rimGuide=articulation.xy;',read('capital.vert').replace('p=(propPlacement*',read('year.vert')+'\n'+read('tide.vert')+read('lodging.vert')+'\np=(propPlacement*')+'\n    rimGuide=articulation.xy;').replace('// ACTING',read('acting.glsl')).replace('// PLAYER',read('motion.glsl')).replace('// ABOARD',read('aboard.glsl')).replace('// MIMIC',read('mimic.glsl')),read('open_model.frag').replace('    // TIMBER','    // TIMBER\n'+read('capital.frag')+'\n'+read('year.frag')+'\n'+read('guests.glsl')+'\n'+read('tide.frag')+read('finale.frag')+read('lodging.frag')).replace('// COAT',read('coat.glsl')).replace('// FABRICS',read('fabrics.glsl')).replace('// PORTRAIT',read('skin.glsl')+'\n'+read('witness.glsl')).replace('// TIMBER',read('timber.glsl')))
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
        pano=ctx.texture((4096,1536),4,dtype='f1')
        self.tex.append(pano)
        target=ctx.framebuffer(pano)
        target.use()
        ctx.vertex_array(sky,[]).render(vertices=3)
        pano.build_mipmaps()
        pano.use(1)
        textures=[(2,captions.credit()),(6,captions.words()),(8,inlay()),(9,captions.ink())]
        for i,name in enumerate(['skin','hair','brow','lash']):
            textures.append((10+i,Image.open('assets/anatomy/'+name+'.png').convert('RGBA')))
        textures.append((15,Image.open('assets/anatomy/guestskin.png').convert('RGBA')))
        atlas=Image.new('RGB',(384,320))
        label=ImageDraw.Draw(atlas)
        font=ImageFont.truetype('C:/Windows/Fonts/simkai.ttf',85)
        for j,word in enumerate(['鮮果','花市','綾羅']):
            for i,ch in enumerate(word):label.text((64+128*j,97+i*116),ch,fill='white',anchor='mm',font=font)
        from paper_shadow import mask
        atlas=Image.new('RGB',(768,256))
        draw=ImageDraw.Draw(atlas)
        large=ImageFont.truetype('C:/Windows/Fonts/simkai.ttf',175)
        draw.text((128,122),'茶',fill='white',font=large,anchor='mm')
        small=ImageFont.truetype('C:/Windows/Fonts/simkai.ttf',37)
        for j,s in enumerate(['浮梁茶引','春茶陸箱','細茶貳籠','茶價已付','水路起運','收訖']):
            for i,ch in enumerate(s):draw.text((693-67*j,47+46*i),ch,fill='white',font=small,anchor='mm')
        textures.append((14,atlas.convert('RGBA')))
        for slot,im in textures:
            tx=ctx.texture(im.size,4,im.transpose(Image.Transpose.FLIP_TOP_BOTTOM).tobytes())
            tx.repeat_x=tx.repeat_y=False
            tx.build_mipmaps()
            tx.anisotropy=8.0
            self.tex.append(tx)
            tx.use(slot)
        self.mesh={}
        self.pbuffer=ctx.buffer(reserve=360000,dynamic=True)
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
        self.lightDepth=ctx.depth_texture((1536,1536))
        self.lightDepth.compare_func=''
        self.lightBuffer=ctx.framebuffer(depth_attachment=self.lightDepth)
        self.lightDepth.use(7)
        self.haveWindow=False
    def drops(self,data):
        self.pbuffer.write(data.astype(np.float32).tobytes())
        self.pvao.render(gl.TRIANGLE_STRIP,vertices=4,instances=len(data))
    def model_for(self,name):
        if name not in self.mesh:
            cache=Path('work',name+'.npy')
            person=name.startswith(("person_","extra_"))
            source=None if person else stage.registry[name]
            if source and (not cache.exists() or Path(source.__module__+'.py').stat().st_mtime>cache.stat().st_mtime):
                np.save(cache,source().array())
            buf=ctx.buffer(np.load(cache).tobytes())
            layout=('3f 3f 3f 1f 3f','pos','norm','color','tag','articulation') if person or name in ('actor','poet') else ('3f 3f 3f 1f','pos','norm','color','tag')
            if person and name.split('_')[1] in ['scholar','guest','traveller','elder','visitor','merchant','poet']:
                layout=('3f 3f 3f 1f 3f 3f 3f','pos','norm','color','tag','articulation','mouthKey','cheekKey')
            self.mesh[name]=ctx.vertex_array(self.model,[(buf,*layout)])
        return self.mesh[name]

    def cast(self,objects,t):
        for name in objects:
            va=self.model_for(name)
            if name=='horse':
                for i in range(4):
                    self.model['horseIndex'].value=float(i)
                    va.render()
            elif name in ('veil','wedding'):
                ctx.enable(gl.BLEND)
                ctx.blend_func=(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ZERO,gl.ONE)
                va.render()
                ctx.disable(gl.BLEND)
            else:va.render()

    def ensemble(self,cast,props):
        shader=self.model
        shader['propPlacement'].write(identity)
        for p in cast:
            shader['role']=movement.roles[p.name]
            shader['seating']=float(p.seated)
            shader['costume']=p.tint
            shader['stride']=p.walk
            shader['delight']=p.joy
            shader['expressionCue']= (getattr(p,'talk',0.),getattr(p,'brow',0.))
            shader['eyes']=(p.look,p.lookY,.164+p.close,p.bl)
            shader['feeling']=getattr(p,'feel',(.13,.085,.10,.12))
            shader['digits'].write(p.data[1])
            shader['playerBones'].write(p.data[0])
            self.model_for(p.mesh).render()
            if p.name=='player' and self.model['tm'].value<179.316:self.model_for('drape').render()
            if p.lute:self.model_for('lute').render()
        shader['role']=0
        for asset,matrix in props:
            shader['propPlacement'].write(matrix)
            self.model_for(asset).render()
        shader['propPlacement'].write(identity)

    def draw(self,t,index,target,reflection=False):
        name=story.shots[index][1]
        cam=story.camera(t,index)
        settings=stage.settings(t,name)
        look,objects=stage.stages[name]
        p,_=story.note(t)
        macro=False
        environment=direction.scene.get(name)
        cast,guests,props=direction.company_frame(round(t*60),environment) if environment else ([],[],[])
        self.model['propPlacement'].write(identity)
        self.model['role']=0
        self.model['delight']=0.
        if 'woman' in objects:
            bones=remember.pose(t,name,0.)
            self.model['digits'].write(movement.fingers('offer')[1])
            self.model['playerBones'].write(bones.transpose(0,2,1).tobytes())
            self.model['gravity'].write(pendants.directions(t,'perform'))
            self.model['eyes'],self.model['feeling']=remember.eyes(t,name)
        settings.update(year.settings(t,name))
        def visible(p):
            delta=p.p-cam['eye']
            z=np.dot(cam['ahead'],delta)
            return z>-.5 and abs(np.dot(cam['rightward'],delta))<z*.56+.79 and abs(np.dot(cam['upward'],delta))<z*.26+1.1
        guests=[p for p in guests if visible(p)]
        pos=np.array(settings['lamplight'])-cam['eye']
        z=max(.001,np.dot(pos,cam['ahead']))
        lamp=(.5+.5*np.dot(pos,cam['rightward'])/z/cam['focal']*self.size[1]/self.size[0],.5+.5*np.dot(pos,cam['upward'])/z/cam['focal'])
        u=settings['penProgress']
        col=16*u
        stroke=col%1
        fade=.5-.5*np.cos(2*np.pi*stroke)
        nib=(1.04-2.08*u+.012*np.sin(col*29.),.008+.08*max(0.,np.sin((stroke-.72)*6.28)),-.293+.61*fade)
        if name=='written':nib=(-.968,.019+.06*(t-320.78),.218)
        options=dict(showLyrics=float(not reflection),size=self.size,jitter=self.jitter,tm=t,
             beat=p,lampOn=.89 if 'skiff' in objects else 0.,lamp=lamp,flipY=1.,penAt=nib,**cam,**settings,**captions.config(max(t,193.28)))
        if 231.63<t<237.49:options['lineAlpha']*=1.-movement.step(231.63,232.12,t)
        for pr in (self.world,self.model,self.particle,self.post):uniform(pr,options)
        ctx.enable_only(gl.DEPTH_TEST)
        self.lightBuffer.use()
        self.lightBuffer.clear()
        self.model['shadowPass']=1
        self.cast([n for n in objects if n in ('woman','styled','actor','lute')],t)
        if environment:self.ensemble(cast,props)
        self.model['shadowPass']=0
        self.ref.use();self.ref.clear()
        if look in (0,5,7,9,23,24,25,27) or name in ('charge','silver'):
            self.model['flipY']=-1.
            self.cast([obj for obj in objects if obj not in ('crown','tip','drop')],t)
            if environment:self.ensemble(cast,props)
            self.model['flipY']=1.
            if macro:self.ref.color_attachments[0].build_mipmaps()
        self.raw.use();self.raw.clear()
        self.blank[self.world].render(vertices=3)
        self.cast(objects,t)
        if environment:self.ensemble(guests+cast,props)
        if environment=='courtyard':self.drops(year.flakes(t))
        ctx.enable_only(0)
        tex=self.raw.color_attachments[0]
        tex.build_mipmaps()
        tex.use(5)
        target.use()
        self.blank[self.post].render(vertices=3)

    def pixels(self,t,samples):
        j=story.index(t)
        old=story.shots[j-1][1]
        new=story.shots[j][1]
        dt=t-story.times[j]
        duration={'drink':.34,'windowRain':.38,'notice':.29,'cross':.21,'water':.77,'thanks':.21,'knot':.21,'pair':.12,'setCup':.30,'flower':.34,'palm':.12,'talk':.37,'held':.12,'dozing':.27,'watch':.15,'alike':.18}.get(new,0.)
        mixed=dt<duration and j>0
        if samples==1 and not mixed:
            self.jitter=(0.,0.)
            self.draw(t,j,self.out)
            return self.out.read(components=3,alignment=1)
        weights=[(j,1.)]
        if mixed:
            u=dt/duration
            u=u*u*(3-2*u)
            weights=[(j,u),(j-1,1.-u)]
        self.sum.use();self.sum.clear()
        for index,weight in weights:
            for n in range(samples):
                clock=t+((n+.5)/samples-.5)*.010
                self.jitter=[(-.26,.24),(.26,-.24),(-.27,-.24),(.27,.24)][n%4]
                self.draw(clock,index,self.out)
                self.sum.use()
                ctx.enable_only(gl.BLEND)
                ctx.blend_func=(gl.ONE,gl.ONE)
                self.out.color_attachments[0].use(5)
                self.mix['weight'].value=weight/samples
                self.blank[self.mix].render(vertices=3)
        return self.sum.read(components=3,alignment=1)
    def still(self,t):
        return Image.frombytes('RGB',self.size,self.pixels(t,1)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)

@lru_cache(maxsize=6)
def rig(t,look,solo,scene):
    if scene=='threshold':
        return phrasing.pose(54.11+(t/60.-188.46)*.8,'shutOut',0.).transpose(0,2,1).tobytes()
    if scene in stage.remembered:
        return remember.pose(t/60.,scene,anatomy.shape(t/60.)[1]).transpose(0,2,1).tobytes()
    if scene in stage.recited:
        return recital.performance(t/60.,scene).transpose(0,2,1).tobytes()
    if scene:
        return phrasing.pose(t/60.,scene,anatomy.shape(t/60.)[1]).transpose(0,2,1).tobytes()
    pulse,phase=story.note(t/60.)
    return player.rig(t/60.,pulse,phase,solo,look).transpose(0,2,1).tobytes()
@lru_cache(maxsize=6)
def host(t,name,house):
    b=stage.listener(t/60.,stage.shift(t/60.,name),house)
    return np.concatenate([b,b]).transpose(0,2,1).tobytes()

def segment(engine,first,last,out,samples=2):
    first,last=round(first*60),round(last*60)
    w,h=engine.size
    args=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','60','-i','-','-an',
          '-vf','vflip,scale=out_color_matrix=bt709,format=yuv420p','-c:v','h264_nvenc','-preset','p5','-rc','vbr','-cq','21','-b:v','0',
          '-maxrate','16M','-bufsize','32M','-g','120','-bf','2','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',str(out)]
    proc=subprocess.Popen(args,stdin=subprocess.PIPE)
    try:
        for n in range(first,last):
            proc.stdin.write(engine.pixels(n/60,samples))
            if n%900==0:print('frame',n,flush=True)
    finally:
        proc.stdin.close()
        if proc.wait()!=0:raise RuntimeError('encode failed')
def contact(engine):
    sample=[]
    for j,(t,name,_) in enumerate(story.shots[:-1]):
        if name=='master':continue
        sec=t+.52*(story.times[j+1]-t)
        sample.append((sec,name))
    for page in range((len(sample)+23)//24):
        subset=sample[page*24:page*24+24]
        sheet=Image.new('RGB',(1200,150*((len(subset)+3)//4)))
        pen=ImageDraw.Draw(sheet)
        for n,(sec,name) in enumerate(subset):
            print(name,flush=True)
            im=engine.still(sec)
            im.save(f'work/view-{sec:.0f}.jpg',quality=96)
            x=(n%4)*300;y=(n//4)*150
            sheet.paste(im.resize((300,135)),(x,y))
            pen.text((x+3,y+135),f'{sec:.2f} {name}')
        sheet.save(f'work/story-{page}.jpg',quality=95)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--contact',action='store_true')
    ap.add_argument('--from-sec',type=float,default=year.START)
    ap.add_argument('--to-sec',type=float,default=year.END)
    ap.add_argument('--out',default='work/part.mp4')
    ap.add_argument('--samples',type=int,default=2)
    args=ap.parse_args()
    Path('work').mkdir(exist_ok=True)
    engine=Engine(*( (900,406) if args.contact else (1920,864)))
    if args.contact:contact(engine)
    else:segment(engine,args.from_sec,args.to_sec,args.out,args.samples)




