from PIL import Image,ImageDraw,ImageFont
import numpy as np
LINES=[
('浔阳江头夜送客',[6.098,6.282,6.465,6.65,6.84,7.19,7.37]),
('枫叶荻花秋瑟瑟',[7.567,7.777,8.017,8.205,8.421,8.672,8.884]),
('主人下马客在船',[9.132,9.319,9.505,9.665,9.867,10.172,10.43]),
('举酒欲饮无管弦',[12.102,12.318,12.493,12.68,12.84,13.19,13.39]),
('醉不成欢惨将别',[13.565,13.78,14.012,14.193,14.42,14.72,14.92]),
('别时茫茫江浸月',[15.102,15.319,15.469,15.656,15.842,16.095,16.371]),
('忽闻水上琵琶声',[18.103,18.313,18.536,18.725,18.944,19.307,19.55]),
('主人忘归客不发',[21.102,21.325,21.524,21.706,21.922,22.316,22.588])
]
def smooth(x):
    x=min(1.,max(0.,x))
    return x*x*(3.-2.*x)
def settings(t):
    idx=0
    for i,(_,ts) in enumerate(LINES):
        if t>ts[0]-.099:idx=i
    _,ts=LINES[idx]
    a=smooth((t-ts[0]+.099)/.093)
    if idx<7:a*=1.-smooth((t-LINES[idx+1][1][0]+.169)/.072)
    return dict(lineIndex=float(idx),wordAges=t-np.asarray(ts),lineAlpha=a,titleAlpha=smooth((t-.16)/.78)*(1.-smooth((t-5.1)/.77)))
def words():
    font=ImageFont.truetype('C:/Windows/Fonts/STKaiti.TTF',120)
    im=Image.new('L',(7*144,8*144))
    d=ImageDraw.Draw(im)
    for j,(text,_) in enumerate(LINES):
        for i,ch in enumerate(text):
            box=d.textbbox((0,0),ch,font=font)
            d.text((i*144+72-(box[0]+box[2])*.5,j*144+72-(box[1]+box[3])*.5),ch,font=font,fill=255,stroke_width=1)
    result=Image.new('RGBA',im.size,(255,255,255))
    result.putalpha(im)
    return result
def title():
    font=ImageFont.truetype('C:/Windows/Fonts/STXINGKA.TTF',162)
    credit=ImageFont.truetype('C:/Windows/Fonts/STKaiti.TTF',34)
    seal=ImageFont.truetype('C:/Windows/Fonts/STLITI.TTF',28)
    im=Image.new('RGBA',(264,546))
    d=ImageDraw.Draw(im)
    for j,ch in enumerate('琵琶行'):
        d.text((150+[0,8,-10][j],94+j*138),ch,font=font,anchor='mm',fill=(252,245,223))
    for j,ch in enumerate('白居易'):
        d.text((44,218+j*41),ch,font=credit,anchor='mm',fill=(255,238,208))
    d.rounded_rectangle((24,338,65,418),3,fill=(174,41,25))
    for j,ch in enumerate('浔阳'):
        d.text((44,356+j*31),ch,fill=(254,234,198),font=seal,anchor='mm')
    return im
