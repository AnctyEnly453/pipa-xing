from PIL import Image, ImageDraw,ImageFont
import numpy as np
from math import sin,cos,pi
import random

# A custom scrolling floral roundel, drawn as shell fragments set in lacquer.
def inlay():
    N=1200
    im=Image.new('RGBA',(N,N))
    d=ImageDraw.Draw(im)
    rng=random.Random(901)
    gold=(215,156,68,255)
    ink=(51,24,19,255)
    shell=[(182,212,195,255),(131,184,185,255),(232,201,133,255),(215,154,109,255),(174,197,207,255)]
    def xy(z):
        return (600+z.real,600+z.imag)
    def polar(a):
        return complex(cos(a),sin(a))
    def dot(p,r,col):
        x,y=xy(p)
        d.ellipse((x-r,y-r,x+r,y+r),fill=col)
    def stroke(path,col,width):
        d.line([xy(p) for p in path],col,width,joint='curve')
    def blade(p,axis,length,width,bend,col):
        t=np.linspace(0,1,28)
        center=p+axis*length*(t+1j*bend*t*t)
        radius=width*np.sin(pi*t)**.64*(1+.16*np.cos(7*pi*t))
        points=list(center+1j*axis*radius)+list((center-1j*axis*radius)[::-1])
        d.polygon([xy(q) for q in points],fill=col)
        stroke(center[:23],ink,2)
        for k in (7,11,15):
            for side in [-1,1]:
                stroke([center[k], center[k+4]+axis*1j*radius[k+4]*side*.74],ink,1)
    # Scalloped eight-lobed rim with bead borders and tessellated rosettes.
    theta=np.linspace(0,2*pi,800)
    rim=[(485+43*cos(8*a))*polar(a) for a in theta]
    d.polygon([xy(p) for p in rim],fill=ink)
    for scale,width in [(1,6),(.984,2),(.94,3)]:
        stroke([p*scale for p in rim],gold,width)
    for a in np.linspace(0,2*pi,256,endpoint=False):
        dot((485+43*cos(8*a))*.96*polar(a),2.6,gold)
    for j in range(8):
        axis=polar(j*pi/4)
        for s in [-1,1]:
            center=axis*(295+65j*s)
            pts=[center+axis*polar(t*6.1*s+pi)*126*(1-t*.93) for t in np.linspace(0,1,73)]
            stroke(pts,gold,4)
            dot(pts[-1],7,shell[0])
            for n in [4,10,16,22,30,37,44]:
                v=pts[n+1]-pts[n]
                blade(pts[n],v/abs(v)*polar(-.74*s),rng.uniform(33,56),8,.4*s,rng.choice(shell))
        for k in range(9):
            blade(axis*424,polar(k*2*pi/9),43,10,.22,shell[(j+k)%5])
        dot(axis*424,10,gold)
        for k in [-1,0,1]:
            blade(axis*128,axis*polar(.36*k),85,16,.22*k,shell[2])
        for n in range(3):
            dot(polar(j*pi/4+.393)*(378+n*14),5-n,gold)
    for r,length,num in [(45,78,16),(23,53,12),(5,30,9)]:
        for j in range(num):
            axis=polar(j*2*pi/num+r)
            blade(r*axis,axis,length,length*.19,.20,shell[j%5])
    dot(0j,9,gold)
    return im

def titles():
    im=Image.new('RGBA',(340,640))
    d=ImageDraw.Draw(im)
    f=ImageFont.truetype('C:/Windows/Fonts/STXINGKA.TTF',149)
    small=ImageFont.truetype('C:/Windows/Fonts/STKaiti.ttf',28)
    for i,(char,dx) in enumerate(zip('琵琶行',[0,9,-7])):
        d.text((170+dx,104+126*i),char,(255,246,220,255),font=f,anchor='mm',stroke_width=0)
    for i,char in enumerate('白居易'):
        d.text((57,276+i*35),char,(255,238,210,255),font=small,anchor='mm')
    d.rounded_rectangle((44,378,73,435),radius=3,fill=(175,37,23))
    for i,ch in enumerate('浔阳'):
        d.text((58,390+i*24),ch,fill=(255,226,177),font=ImageFont.truetype('C:/Windows/Fonts/STKaiti.ttf',22),anchor='mm')
    return im
