"""Wardrobe, hairstyles and face silhouettes for the capital company."""
import numpy as np
from math import pi,sin,cos
from models import Mesh
from landing import profile
from coiffure import flower
from pathlib import Path
gold=(.94,.62,.233)
ink=(.057,.045,.067)
red=(.67,.09,.045)
ivory=(.97,.823,.58)

def pad(m):
    a=m.array()
    return np.pad(a,((0,0),(0,3)))
def cluster(a):
    # Distant ensemble. Keep a representative normal and material at each grid cell.
    scale=np.where(a[:,9:10]>=700,.009,.019)
    xyz=np.rint(a[:,:3]/scale).astype('i4')
    ids=a[:,9].astype('i8')*25000000+xyz[:,0]*65536+xyz[:,1]*256+xyz[:,2]
    _,first,inv=np.unique(ids,return_index=True,return_inverse=True)
    tri=inv.reshape(-1,3)
    ok=(tri[:,0]!=tri[:,1])&(tri[:,1]!=tri[:,2])&(tri[:,0]!=tri[:,2])
    return a[first[tri[ok].flatten()]]
def wardrobe(kind):
    m=Mesh()
    male=kind in ('tutor','scholar','guest','porter')
    a=np.load('work/woman.npy').reshape(-1,3,10)
    # Sleeves survive from the river figure. The torso is recut to end in
    # a sloping collar with a closed inner return around the neck root.
    a=a[np.isin(a[:,0,9],[163,164])]
    m.chunks.append(a.reshape(-1,10))
    u=np.linspace(0,2*pi,73)
    torso=[(.214,-.009,.104,.121),(.266,-.008,.114,.126),(.316,-.004,.119,.142),
           (.382,-.012,.121,.154),(.424,-.019,.112,.165),(.452,-.024,.092,.148),
           (.474,-.031,.069,.105),(.488,-.035,.052,.062),(.493,-.036,.046,.052),
           (.489,-.036,.027,.026)]
    rings=[]
    for height,x,rx,rz in torso:
        y=height-.017*np.maximum(0,np.cos(u))**2*min(1,max(0,(height-.427)/.06))
        rings.append(np.column_stack((x+rx*np.cos(u),y,rz*np.sin(u))))
    m.grid(rings,red,160)
    profile(m,[(-.863,0,.223,.25),(-.823,-.008,.215,.251),(-.47,-.016,.19,.204),(-.09,.015,.156,.174),(.168,0,.112,.14),(.24,-.009,.109,.128)],red,340,56,.057)
    # Raised fabric return, dipping over the breastbone. The narrow silk
    # border is modelled on the same continuous surface as the shoulder.
    collar=[]
    for v in np.linspace(0,1,6):
        rise=.486+.019*v
        x=-.038+.002*v
        rx=.055-.010*v
        rz=.059-.015*v
        y=rise-.021*np.maximum(0.,np.cos(u))**2
        collar.append(np.column_stack((x+rx*np.cos(u),y,rz*np.sin(u))))
    m.grid(collar,ivory,341)
    m.tube(collar[-1],.0013,gold,341,5)
    # Crossed collar borders follow the fitted torso.
    profile(m,[(.219,-.011,.118,.138),(.254,-.009,.115,.14)],(.24,.133,.116) if male else (.79,.35,.158),160,38)
    if not male:
        for j in range(2):
            m.grid([[(.117+.087*u,.239-.62*u,.061-j*.041+.02*sin(u*9+j)+.012*w) for w in [-1,1]] for u in np.linspace(0,1,23)],(.78,.326,.151),340)
    # Hair gathered at different positions for each generation.
    for c,r in [((-.042,.176,0),(.079,.081,.080)),((-.018,.215,0),(.081,.050,.071)),((-.086,.118,0),(.042,.054,.056))]:
        m.ellipsoid(c,r,ink,169,13)
    if male:
        if kind=='porter':
            profile(m,[(.183,-.019,.092,.085),(.208,-.019,.093,.084)],(.40,.307,.216),342,30)
            m.ellipsoid((-.072,.258,0),(.036,.038,.035),ink,169,12)
        else:
            profile(m,[(.186,-.014,.104,.090),(.205,-.016,.103,.089),(.258,-.026,.079,.074),(.284,-.045,.058,.056),(.302,-.062,.015,.022)],ink,342,36)
            for s in [-1,1]:
                m.grid([[(-.08-.137*t,.208-.078*t+.012*sin(t*6)+w*.012,s*(.03+.091*t)) for w in [-1,1]] for t in np.linspace(0,1,9)],ink,342)
        if kind=='tutor':
            rng=np.random.default_rng(216)
            # Beard grows out of a shaded area of the jaw, with tapered ends.
            for k in range(254):
                z=rng.uniform(-.025,.025)
                length=.046+rng.random()*.035-abs(z)*1.48
                x=.064-.28*abs(z)+rng.uniform(-.004,.003)
                y=.061+rng.random()*.014
                c=rng.choice([(.32,.269,.223),(.43,.397,.341),(.62,.59,.532)])
                m.tube([(x-.003,y,z),(x+.008,y-.017,z*.92),(x+.005,y-length*.68,z*.70),(x-.005,y-length,z*.44)], [.0015,.0018,.0013,.00028],c,342,4)
    else:
        # Existing hand-combed fringe frames the face. Replace the crown and ornaments.
        from coiffure import styled
        a=styled().array().reshape(-1,3,10)
        center=a[:,:,:3].mean(axis=1)
        # Keep complete swept locks (including the roots). Cropping by
        # individual triangles left small gaps around both temples.
        hair=a[a[:,0,9]==169].reshape(-1,10).copy()
        high=hair[:,1]>.238
        hair[high,1]=.238+(hair[high,1]-.238)*.43
        low=hair[:,1]<.072
        hair[low,1]=.072+(hair[low,1]-.072)*.37
        hair[low,0]=np.maximum(hair[low,0],-.155)
        m.chunks.append(hair)
        if kind=='pupil':
            for s in [-1,1]:
                c=np.array([-.056,.248,s*.072])
                m.ellipsoid(c,(.043,.047,.036),ink,169,13)
                m.tube([c+[.040*cos(u),-.021,.031*sin(u)] for u in np.linspace(0,2*pi,29)],.004,(.92,.29,.158),342,5)
                for j in range(2):
                    m.grid([[c+[-.013-.106*u,-.022-u*(.15+.048*j),.019*s+(.01+j*.016)*sin(u*8)+.005*w] for w in [-1,1]] for u in np.linspace(0,1,18)],(.84,.186,.101),342)
        elif kind=='aunt':
            m.ellipsoid((-.118,.157,0),(.058,.058,.05),ink,169,15)
            m.tube([(-.115,.137,-.097),(-.098,.183,.11)],.003,gold,342)
        else:
            center=np.array([-.069,.258,-.016 if kind=='player' else .048])
            m.ellipsoid(center,(.052,.064 if kind=='player' else .041,.063),ink,169,15)
            side=1 if kind=='player' else -1
            for j in range(3):
                c=np.array([-.036+j*.024,.212+j*.014,side*(.081-j*.009)])
                flower(m,c,.024-j*.003,(.99,.40,.37) if kind=='player' else (.95,.84,.48),[.8,.22,side*.61],j)
            for j in range(4):
                m.tube([(-.05,.207,side*.084),(-.085,.195-j*.016,side*(.108-j*.003))],.0013,gold,342)
        for s in [-1,1]:
            m.ellipsoid((-.006,.088,s*.071),(.003,.009,.003),gold,342,6)
    face=np.load('work/actor.npy')
    if male and kind!='tutor':
        head=np.load('assets/anatomy/poet.npz')['mesh'].copy()
        face=np.concatenate((head,face[face[:,9]>=705]))
    # Preserve the eye spacing while varying jaw breadth between actors.
    mask=face[:,9]<705
    zscale={'aunt':1.14,'companion':.92,'scholar':1.07,'guest':1.19,'tutor':1.12}.get(kind,1.)
    y=face[:,1]
    width=1.+(zscale-1.)*np.exp(-((y-.102)/.062)**2)
    if male:width=np.ones_like(y)*.98
    width+=.043*np.exp(-((y-.066)/.022)**2)
    face[mask,2]*=width[mask]
    face[mask,1]+=.0021*np.exp(-((y[mask]-.055)/.015)**2)
    if kind=='companion':
        face[mask,2]*=1.+.12*np.exp(-((y[mask]-.090)/.05)**2)
        face[mask,0]-=.004*np.exp(-((y[mask]-.117)/.013)**2)
    if kind=='aunt':
        face[mask,0]+=.005*np.exp(-((y[mask]-.111)/.021)**2)
    if male:
        face[mask,2]*=1.+.015*np.exp(-((y[mask]-.068)/.026)**2)
        face[mask,0]+=.0015*np.exp(-((y[mask]-.121)/.022)**2)
        for s in [-1,1]:
            m.ellipsoid((-.046,.169,s*.059),(.051,.048,.022),ink,169,13)

    if kind=='pupil':
        face[mask,2]*=1.045
    return np.concatenate([pad(m),face])
if __name__=='__main__':
    for k in ['pupil','aunt','player','companion','tutor','scholar','guest','porter']:
        a=wardrobe(k)
        np.save('work/person_'+k+'.npy',a)
        np.save('work/extra_'+k+'.npy',cluster(a))
