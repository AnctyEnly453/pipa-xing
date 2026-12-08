"""Render and typeset the standalone 16:9 cover in print-sized coordinates."""
from finish import *
from PIL import ImageFilter
from autumn import maple
handhold=film.phrasing.grip
def lift_grip(t,orient,root,stand,w):
    pair=handhold(t,orient,root,stand,w)
    hand,rotation=pair[1]
    pair[1]=hand+.084*orient[:,1],rotation
    return pair
film.phrasing.grip=lift_grip
orig=film.phrasing.pose
def smaller(t,scene,w):
    bones=orig(t,scene,w)
    bones[2,:3,:3]*=.85
    return bones
film.phrasing.pose=smaller

filename=ROOT/'琵琶行-江上相逢-封面.png'
scale=2
def point(x,y):
    return int(x*scale),int(y*scale)
def brush(text,w,h,turn=0):
    size=440
    glyph=Image.new('L',(640,640))
    font=ImageFont.truetype(str(ROOTFONT/'STXINGKA.TTF'),size)
    ImageDraw.Draw(glyph).text((320,310),text,anchor='mm',fill=255,font=font)
    if turn:glyph=glyph.rotate(turn,resample=Image.Resampling.BICUBIC)
    return glyph.crop(glyph.getbbox()).resize(point(w,h),Image.Resampling.LANCZOS)
def inscription(image):
    title=Image.new('L',image.size)
    for ch,at,size,rotation in [('琵',(79,263),(148,159),-3),('琶',(230,247),(153,163),2),('行',(379,241),(168,186),-2)]:
        mark=brush(ch,*size,rotation)
        title.paste(mark,point(*at),mark)
    shadow=title.filter(ImageFilter.GaussianBlur(10*scale)).point(lambda a:a*.58)
    image.paste((3,11,31),mask=shadow)
    # Chalk particles in the ink, kept just visible at full size.
    box=title.getbbox()
    grain=np.random.default_rng(516).normal(size=(box[3]-box[1],box[2]-box[0]))
    silk=np.array([248,243,227])[None,None,:]+grain[:,:,None]*2.8
    image.paste(Image.fromarray(np.uint8(np.clip(silk,0,255))),box,title.crop(box))
    d=ImageDraw.Draw(image)
    font=ImageFont.truetype(str(ROOTFONT/'STKAITI.TTF'),33*scale)
    for j,ch in enumerate('江上相逢'):
        d.text(point(221+j*48,475),ch,fill=(238,223,195),font=font,anchor='mm')
    for x in (129,397):
        d.line([point(x,478),point(x+57,478)],fill=(180,154,114),width=scale)
    # A narrow, hand-stamped vermilion place seal beside the title.
    size=point(34,59)
    stamp=Image.new('RGBA',size)
    d=ImageDraw.Draw(stamp)
    d.rounded_rectangle((0,0,size[0]-1,size[1]-1),radius=6,fill=(167,43,35))
    d.rounded_rectangle((5,5,size[0]-6,size[1]-6),radius=3,outline=(242,206,171),width=2)
    font=ImageFont.truetype(str(ROOTFONT/'STLITI.TTF'),23*scale)
    for ch,y in [('浔',15),('阳',39)]:
        d.text(point(17,y),ch,font=font,anchor='mm',fill=(255,236,200))
    stamp=stamp.rotate(-4,resample=Image.Resampling.BICUBIC,expand=True)
    image.paste(stamp,point(545,367),stamp)
def render():
    size=point(1280,720)
    e=film.Engine(*size)
    t=focus(.846,1.794,.703,1.743,.59,.20,.48,45.29)
    im=Image.frombytes('RGB',size,e.pixels(t,4)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    maple(im)
    inscription(im)
    im.save(filename)
    im.resize((1920,1080),Image.Resampling.LANCZOS).save(filename.with_suffix(".jpg"),quality=95,subsampling=0,optimize=True)
    im.resize((1024,576),Image.Resampling.LANCZOS).save(ROOT/'work/draft.jpg',quality=96)
if __name__=='__main__':render()



