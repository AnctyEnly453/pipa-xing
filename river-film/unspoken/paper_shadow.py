"""Rasterize the mounted traveller into a soft transmission mask for the paper panels."""
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
def mask():
    mesh=np.load('../river-cut/work/horse.npy')
    im=Image.new('L',(704,544))
    brush=ImageDraw.Draw(im)
    xy=mesh[:,:2].copy()
    xy[:,1]-=.145*np.maximum(0,xy[:,0]-.39)
    coords=((xy+[1.86,-2.53])*[200,-200]).astype(int).reshape(-1,6)
    for t in coords.tolist():brush.polygon(t,fill=255)
    return im.filter(ImageFilter.GaussianBlur(5)).convert('RGBA')
