"""Cover camera for the original 'half hidden' performance."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parents[1]/'glance-study'))
from PIL import Image,ImageDraw
import film
import numpy as np
from math import cos,sin,radians
studio=film.story.camera
saved=film.captions.config
def blank(t):
    config=saved(t)
    config.update(lineAlpha=0.,titleAlpha=0.)
    return config
film.captions.config=blank
def frame(time,az,d,y,position,aperture=.007,elevation=0):
    a,e=radians(az),radians(elevation)
    ray=np.array((sin(a)*cos(e),sin(e),cos(a)*cos(e)))
    right=np.array((cos(a),0,-sin(a)))
    up=np.cross(ray,right)
    # Offset the camera parallel to the viewing plane so the eyes keep their expression.
    target=np.array([.041,y,.117])+right*(.5-position)*.492*(16/9)*d
    pose=dict(eye=target+ray*d,ahead=-ray,rightward=right,upward=up,focal=.246,focus=d,aperture=aperture)
    film.story.camera=lambda *args:pose.copy()
    return time
def explore():
    engine=film.Engine(640,360)
    out=Image.new('RGB',(1280,4*202))
    poses=[(44.9,0,1.27,1.74,.28),(45.19,12,1.27,1.72,.30),(45.36,-8,1.26,1.72,.30),(45.57,-15,1.36,1.74,.32),
          (45.1,-19,1.09,1.78,.27),(45.34,0,1.10,1.77,.29),(45.49,15,1.24,1.75,.25),(45.65,24,1.32,1.72,.31),
          (45.28,17,1.43,1.70,.62),(45.38,29,1.28,1.72,.65),(45.57,8,1.14,1.77,.63),(45.43,37,1.29,1.74,.64),
          (50.25,4,1.35,1.31,.64),(50.42,-6,1.36,1.28,.36),(50.31,-21,1.23,1.36,.31),(50.3,18,1.25,1.32,.31)]
    for n,pose in enumerate(poses):
        t=frame(*pose)
        im=engine.still(t).resize((320,180),Image.Resampling.LANCZOS)
        x,y=n%4*320,n//4*202
        out.paste(im,(x,y))
        ImageDraw.Draw(out).text((x,y+179),str((n,pose)))
    out.save(ROOT/'work'/'angles.jpg',quality=96)
if __name__=='__main__':explore()

