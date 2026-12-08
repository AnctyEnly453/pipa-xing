from salon_set import Mesh,box,rod,post,lamp,candle,table,peony,twigtree,bouquet,fruit,bowl,jar,pavilion,red,umber,blue,ochre,gold
from table_scene import clusters
import numpy as np
import shawl
from math import sin,cos,pi
from landing import profile
from pathlib import Path
wood=(.36,.183,.117)
jade=(.198,.517,.486)
def roundtable(m,x,z,r):
    a=np.linspace(0,2*pi,44)
    levels=[(0,.58),(.062,.50),(.104,.119),(.474,.103),(.513,.70),(.526,.99),(.559,1.),(.56,.0001)]
    m.grid([[(x+cos(u)*w*r,y,z+sin(u)*w*r) for u in a] for y,w in levels],wood,350)
    m.tube([(x+cos(u)*r,.54,z+sin(u)*r) for u in a],.004,gold,350,5)
def cushion(m,x,z):
    table(m,x,.349,z,.41,.382)
    m.ellipsoid((x,.37,z),(.222,.051,.212),(.516,.166,.169),350,9)
def party():
    m=Mesh()
    box(m,(-.86,-.071,-.4),(14,.14,11.1),wood,358)
    for x in [-6.48,-3.93,-1.38,1.17,3.72,6.27]:
        post(m,x,-3.62)
        lamp(m,x+.328,-3.042,1.79+.26*cos(x),.17)
        lamp(m,x-.21,-3.461,2.319,.113)
        rod(m,(x,3.36,-3.62),(x,3.36,4.),.088)
        # Tie-back on just one side of each open window bay.
        m.grid([[(x+.04+.82*u*(1.-.67*sin(t*pi*.79)),3.42-3.03*t,-3.73+.062*sin(31*u)-.081*t) for u in np.linspace(0,1,44)] for t in np.linspace(0,1,26)],(.652,.112,.168),387)
    for x in (-6.03,4.57):
        for i in range(10):
            z=(i-5)*.86
            box(m,(x,1.36,z),(.06,2.72,.832),(.256,.413,.369),388)
            if i%3==1:lamp(m,x+(.43 if x<0 else -.42),z,1.85,.136)
    for j,x in enumerate([-9,-2.48,4.,10.2]):pavilion(m,x,-1.64,-11.-j%2,5.37,3.91,3.23)
    for j,(x,z,r,n) in enumerate(clusters):
        roundtable(m,x,z,r)
        jar(m,x+.121,.561,z-.188,.22,jade)
        for side in [-1,1]:
            bowl(m,x-.235,.561,z+side*.174,.061,gold)
        if j!=1:
            fruit(m,x+.147,.562,z+.085,11)
        for k in range(2):
            candle(m,x+.244,.561,z-.108+k*.091,.305-.111*k)
    for x,z in [(.26,-.19),(1.296,.637),(-3.68,1.40),(-3.16,1.45)]:
        cushion(m,x,z)
    for x,z in [(-2.61,-2.67),(2.435,-1.01),(-4.94,1.1)]:
        jar(m,x,0,z,.592,jade)
        bouquet(m,x,.565,z,.457,21)
    return m

def bedchamber(bloom):
    m=Mesh()
    box(m,(0,-.054,-2),(13,.10,13),(.51,.36,.229),358)
    # The double doors at the end of the dressing room are open onto a garden.
    for x,w in [(2.46,5.03),(-3.61,2.91)]:
        box(m,(x,1.42,-2.01),(w,2.84,.079),(.881,.794,.652),357)
    for x in [-2.175,-.055]:
        post(m,x,-1.99)
        box(m,(x,1.086,-2.29),(.05,2.168,.67),red)
    for x in [.41,1.13,1.85]:
        box(m,(x,1.27,-1.868),(.693,2.42,.066),(.242,.501,.453),359)
    pavilion(m,.14,-.14,-12,7.41,4.1,2.62)
    if bloom:
        twigtree(m,-1.25,-.36,-5.99)
        twigtree(m,.43,-.19,-7.78)
    else:
        rod(m,(-2.39,0,-4.86),(-2.145,1.68,-4.37),.092,wood)
        for j in range(6):
            m.tube([(-2.15,1.4,-4.4),(-2.06+j*.11,1.52+j*.076,-4.4),(-2.11+j*.257,1.59+j*.12,-4.64)],[.046,.025,.003],wood,350,7)
    cushion(m,.027,.031)
    cushion(m,-.506,-.29)
    table(m,.13,.662,.69,1.57,.51)
    jar(m,.51,.669,.69,.205,jade)
    if bloom:bouquet(m,.513,.844,.69,.127,8)
    for x in [.01,.15,.28]:bowl(m,x,.667,.612,.051,ochre)
    # A folded shawl on the older woman's stool when her place is empty.
    if not bloom:
        shawl.left(m)
    return m
def roadBag():
    m=Mesh()
    profile(m,[(.093,-.167,.031,.052),(.13,-.172,.086,.139),(.237,-.172,.099,.152),(.322,-.176,.077,.126),(.365,-.171,.033,.042)],(.336,.477,.505),355,24,.08)
    for z in (-.087,.082):
        m.tube([(-.243,.17,z),(-.265,.235,z),(-.219,.343,z),(-.179,.385,z)],.007,(.749,.561,.392),350,6)
    m.grid([[(x,y,z+w*.021) for w in (-1,1)] for x,y,z in [(-.167,.27,.088),(-.08,.395,.12),(-.007,.473,.108),(.067,.415,.095),(.111,.305,.004),(.09,.218,-.121),(-.12,.19,-.088)]],(.29,.465,.491),355)
    m.tube([(-.214,.385,-.165),(-.201,.40,.23)],.044,(.441,.343,.219),350,12)
    return m
def door():
    m=Mesh()
    box(m,(0,-.042,.3),(7,.08,4),wood,358)
    for i in range(6):
        x=-.452+(i-2.5)*1.102
        box(m,(x,1.546,-.524),(1.071,1.73,.039),(.893,.8,.606),391)
        box(m,(x,.389,-.46),(1.071,.77,.09),wood)
        for side in [-1,1]:box(m,(x+side*.52,1.49,-.44),(.057,3.,.13),umber)
        for y in [.68,.766,.825,2.18,2.30]:
            box(m,(x,y,-.427),(1.04,.027,.07),umber)
        for j in range(5):
            box(m,(x+(j-2)*.183,1.53,-.455),(.013,1.512,.021),wood)
        for h in [1.01,1.759,1.826,2.01]:
            box(m,(x,h,-.457),(1.042,.013,.020),wood)
    # Horizontal bolt and its two brackets bridge the gap between the leaves.
    box(m,(-.41,1.11,-.37),(.493,.061,.067),(.374,.238,.132))
    for x in [-.553,-.371]:
        box(m,(x,1.105,-.334),(.031,.115,.018),(.363,.295,.209))
        m.ellipsoid((x,1.128,-.32),(.008,.008,.004),gold,370,7)
    return m
registry=dict(wrap=shawl.worn,party=party,bloomRoom=lambda:bedchamber(True),bareRoom=lambda:bedchamber(False),roadBag=roadBag,door=door)
