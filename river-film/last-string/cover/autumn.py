"""Foreground maple. Lobes radiate from the joint of leaf and petiole."""
from PIL import Image,ImageDraw,ImageFilter
from math import sin,cos
import numpy as np
def maple(image):
    scale=image.width/1280
    layer=Image.new('RGBA',image.size)
    pen=ImageDraw.Draw(layer)
    def branch(path,diam):
        for j,(a,b) in enumerate(zip(path,path[1:])):
            color=(65,35,42) if diam>3 else (118,57,53)
            pen.line([tuple(np.array(a)*scale),tuple(np.array(b)*scale)],color,width=max(1,round(scale*diam*(1-j/len(path)))))
    branch([(-27,129),(43,81),(112,58),(154,32),(250,-6)],6)
    branch([(103,60),(174,60),(214,48),(269,48)],3)
    branch([(19,96),(56,98),(82,99)],2)
    branch([(124,52),(119,14),(108,-8)],3)
    branch([(218,8),(262,10),(294,2)],2)
    def leaf(origin,angle,length,slim,light):
        joint=np.array(origin)+length*.37*np.array([sin(angle),cos(angle)])
        def coords(x,y):
            return tuple(scale*(joint+length*np.array([y*sin(angle)+slim*x*cos(angle),y*cos(angle)-slim*x*sin(angle)])))
        top=coords(0,0)
        pen.line([tuple(np.array(origin)*scale),top],(155,68,62),max(1,round(scale)))
        for k,a in enumerate([-1.82,-1.14,-.53,0,.55,1.1,1.94]):
            h=[.33,.60,.83,1,.86,.62,.30][k]
            for side in [-1,1]:
                path=[top]
                for y,w in [(.18,.094),(.34,.122),(.5,.118),(.478,.083),(.642,.103),(.62,.068),(.748,.064),(.735,.037),(1.,0.)]:
                    p=y*h
                    r=w*side*h
                    path.append(coords(np.sin(a)*p+cos(a)*r,cos(a)*p-sin(a)*r))
                shade=light*(.78+.15*cos(a-angle)+side*.10)
                rgb=tuple((np.array([181,53,48])*shade+np.array([24,5,15])).astype('uint8'))
                pen.polygon(path,rgb)
    for row in [
        ((0,112),-.13,45,.95,.62),((17,97),-.61,55,.58,.79),
        ((46,84),1.08,36,.9,.68),((81,99),.50,32,.84,1.18),
        ((119,14),-.89,48,.82,.87),((111,59),.49,22,.61,.73),
        ((157,31),1.90,42,.9,1.03),((174,60),.01,29,.68,.81),
        ((224,48),.89,29,.72,1.2),((250,48),.28,17,.74,.98),
        ((273,8),1.27,35,.69,1.13),((288,3),.13,17,.56,.77),
        ((20,-8),.89,54,.96,.52),((316,99),1.13,20,.42,1.23)
    ]:leaf(*row)
    layer=layer.convert('RGBa').filter(ImageFilter.GaussianBlur(1.7*scale)).convert('RGBA')
    image.paste(layer,(0,0),layer)

