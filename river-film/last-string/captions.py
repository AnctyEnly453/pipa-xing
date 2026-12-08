from PIL import Image,ImageDraw,ImageFont
import json
from pathlib import Path
from bisect import bisect_right
import numpy as np
from performance import step
lines=json.loads(Path('assets/lyrics.json').read_text('utf8'))
begins=np.array([ts[0] for _,ts in lines])
endings=[min((begins[j+1]-.092 if j+1<len(lines) else 327.17),ts[-1]+4.) for j,(_,ts) in enumerate(lines)]
endings[9]=29.94
endings[-1]=327.48
def config(t):
    idx=max(0,bisect_right(begins,t+.084)-1)
    text,ts=lines[idx]
    start,end=ts[0],endings[idx]
    a=step(start-.086,start+.017,t)*(1.-step(end-.081,end,t))
    ages=np.full(7,-100.)
    k=0 if len(ts)==7 else 2
    ages[k:k+len(ts)]=t-np.array(ts)
    return dict(lineIndex=float(idx),lineAlpha=a,wordAges=ages,titleAlpha=step(329.43,330.64,t)*(1-step(333.89,335.05,t)))
def words():
    size=95
    im=Image.new('RGBA',(7*size,104*size))
    font=ImageFont.truetype('C:/Windows/Fonts/STKaiti.TTF',80)
    d=ImageDraw.Draw(im)
    for j,(text,ts) in enumerate(lines):
        k=0 if len(text)==7 else 2
        for i,ch in enumerate(text):
            a,b,c,e=d.textbbox((0,0),ch,font=font)
            d.text(((k+i+.5)*size-(a+c)*.5,(j+.5)*size-(b+e)*.5),ch,font=font,fill='white',stroke_width=1)
    d.text((47,9832),'茶',font=font,fill='white',anchor='mm')
    return im
def credit():
    im=Image.new('RGBA',(840,440))
    d=ImageDraw.Draw(im)
    head=ImageFont.truetype('C:/Windows/Fonts/STXINGKA.TTF',135)
    sub=ImageFont.truetype('C:/Windows/Fonts/STKaiti.TTF',39)
    d.text((407,82),'琵 琶 行',font=head,anchor='mm',fill=(255,243,215))
    for j,t in enumerate(['原诗  白居易      作曲、编曲  徒有琴','演唱  奇然、沈谧仁      念白  巫医子','琵琶  远坂麦芽      音乐出品  平行世界']):
        d.text((422,213+j*63),t,font=sub,anchor='mm',fill=(255,243,219))
    return im
def ink():
    im=Image.new('RGBA',(1920,896))
    d=ImageDraw.Draw(im)
    font=ImageFont.truetype('C:/Windows/Fonts/STXINGKA.TTF',78)
    title=ImageFont.truetype('C:/Windows/Fonts/STXINGKA.TTF',109)
    data=['琵琶行','浔阳江头夜送客','枫叶荻花秋瑟瑟','主人下马客在船','举酒欲饮无管弦','醉不成欢惨将别','别时茫茫江浸月','忽闻水上琵琶声','主人忘归客不发','东船西舫悄无言','唯见江心秋月白','同是天涯沦落人','相逢何必曾相识','座中泣下谁最多','江州司马青衫湿','白居易']
    for j,line in enumerate(data):
        x=1764-104*j
        for k,c in enumerate(line):
            d.text((x,115+k*(106 if j==0 else 97)+(293 if j==15 else 0)),c,anchor='mm',font=title if j==0 else font,fill=(39,29,25))
    d.rounded_rectangle((166,660,235,727),5,fill=(166,42,22))
    for i,ch in enumerate('浔阳江月'):
        d.text((185+i//2*32,675+i%2*31),ch,font=ImageFont.truetype('C:/Windows/Fonts/STLITI.TTF',29),anchor='mm',fill=(239,212,167))
    return im
def srt(path):
    def time(s):
        sec=int(round(1000*s))
        return f'00:{sec//60000:02}:{sec//1000%60:02},{sec%1000:03}'
    Path(path).write_text(''.join(f'{j+1}\n{time(ts[0])} --> {time(endings[j])}\n{text}\n\n' for j,(text,ts) in enumerate(lines)),encoding='utf-8-sig')

