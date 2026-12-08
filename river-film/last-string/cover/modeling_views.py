"""Inspection views of the actual cover rig, with and without its materials."""
from poster import *
original=film.read
def inspect(name):
    src=original(name)
    if name=='open_model.vert':
        src='noperspective out vec3 tri;\n'+src
        import re
        src=re.sub(r'void main\(\)\s*{','void main(){tri=vec3(0.);tri[gl_VertexID%3]=1.;',src)
    if name=='open_model.frag':
        src='noperspective in vec3 tri;uniform int viewMode;\n'+src
        pos=src.rfind('result=vec4(col,')
        src=src[:pos]+'''
    if(viewMode>0){
        vec3 key=normalize(vec3(-.64,.77,.67));
        vec3 fill=normalize(vec3(.95,.18,.17));
        float light=.39+.48*max(0.,dot(key,N))+.23*max(0.,dot(fill,N));
        col=vec3(.90,.905,.94)*light+.16*rim;
        vec3 edge=tri/max(vec3(1e-5),fwidth(tri));
        if(viewMode==1 && (mat==700||mat==160)){
            float line=1.-smoothstep(.20,.88,min(edge.x,min(edge.y,edge.z)));
            col=mix(col,vec3(.114,.207,.307),line*.64);
        }
    }
    '''+src[pos:]
    if name=='world.glsl':
        src='uniform int viewMode;\n'+src
        src=src.replace('result=vec4(col,d);','if(viewMode>0)col=mix(vec3(.12,.17,.236),vec3(.32,.388,.464),uv.y);result=vec4(col,d);')
    if name=='post.glsl':src=src.replace('col*=.66+.34*smoothstep(.22,.48,uv.x);','')
    return src
film.read=inspect
def generate():
    size=(960,990)
    e=film.Engine(*size)
    panels=[
        (1,'woman actor','01','头脸网格','保留眼睑、鼻唇和下颌的形状'),
        (2,'woman actor styled lute','02','造型白模','发髻、簪饰与琴弦都有几何形体'),
        (0,'woman actor styled lute','03','材质与灯光','肤色、木纹和螺钿在这里显出来')]
    guide=Image.new('RGB',(1496,621),(18,27,40))
    pen=ImageDraw.Draw(guide)
    heading=ImageFont.truetype(str(ROOTFONT/'msyh.ttc'),28)
    note=ImageFont.truetype(str(ROOTFONT/'msyh.ttc'),19)
    for n,(mode,group,num,title,caption) in enumerate(panels):
        film.stage.stages['arrival']=(0,group.split())
        t=focus(.853,1.794,.455,1.743,.59,.20,.48,45.29)
        e.model['viewMode']=mode
        e.world['viewMode']=mode
        im=Image.frombytes('RGB',size,e.pixels(t,4)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
        x=16+n*492
        guide.paste(im.resize((480,495),Image.Resampling.LANCZOS),(x,16))
        pen.text((x+7,526),num,fill=(228,181,116),font=heading)
        pen.text((x+55,525),title,fill=(240,240,244),font=heading)
        pen.text((x+7,572),caption,fill=(180,196,210),font=note)
    guide.save(ROOT/'琵琶女-建模拆解.jpg',quality=95)
if __name__=='__main__':generate()

