from pathlib import Path
import numpy as np
from models import Mesh
from landing import profile
from math import sin,cos,pi
def dress():
    base=np.load('work/person_player.npy')
    main=base[~np.isin(base[:,9],[169,167,342])]
    hair=np.load('work/styled.npy')
    hair=hair[np.isin(hair[:,9],[169,167])]
    np.save('work/person_singer.npy',np.concatenate((main,np.pad(hair,((0,0),(0,3))))))

    for i,name in enumerate(['merchant','poet']):
        base=np.load('work/person_'+('guest' if i==0 else 'scholar')+'.npy').reshape(-1,3,19)
        hair=np.isin(base[:,0,9],[169,342])
        y=base[:,:,1].mean(axis=1)
        base=base[~(hair&((y>.195)|(y<.147)))].reshape(-1,19)
        m=Mesh()
        color=(.149,.126,.108) if not i else (.128,.104,.117)
        profile(m,[(.184,-.020,.109,.088),(.20,-.018,.109,.090),(.227,-.026,.087,.08),(.261,-.048,.074,.069),(.277+i*.016,-.057,.042,.047),(.287+i*.016,-.065,.017,.024)],color,342,46)
        profile(m,[(.194,-.025,.101,.088),(.203,-.026,.102,.088)],(.47,.231,.112) if not i else (.28,.17,.142),342,41)
        for side in (-1,1):
            m.grid([[(-.077-(.17 if i else .095)*u,.212-.113*u+.025*sin(u*5)+w*.011,side*(.043+.074*u)) for w in (-1,1)] for u in np.linspace(0,1,19)],color,342)
        rng=np.random.default_rng(819+i)
        for j in range(252 if i else 132):
            z=rng.uniform(-.021,.021)
            x=.066+rng.uniform(-.003,.003)
            y=.065+rng.uniform(-.008,.006)
            h=(.032+.033*i)*rng.uniform(.56,1.)*(1.-17*abs(z))
            m.tube([(x,y,z),(x+.003,y-.01,z),(x-.007,y-h,z*.39)],[.0015,.0011,.00023],(.182,.125,.103),342,4)
        np.save('work/person_'+name+'.npy',np.concatenate((base,np.pad(m.array(),((0,0),(0,9))))))
if __name__=='__main__':dress()
