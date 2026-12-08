"""Quieter coiffures for the people at the tables and a separate traveller."""
import numpy as np
from models import Mesh
from landing import profile
from company import cluster
from math import sin
def ward():
    for j,name in enumerate(['traveller','elder','visitor']):
        src=np.load('work/person_'+('scholar' if j!=2 else 'guest')+'.npy')
        a=src.reshape(-1,3,19)
        hair=np.isin(a[:,0,9],[169,342])
        low=(a[:,:,1].mean(1)>.233)|(a[:,:,1].mean(1)<.141)
        a=a[~(hair&low)].reshape(-1,19)
        m=Mesh()
        dark=(.099,.074,.083)
        if j==0:
            profile(m,[(.184,-.021,.096,.083),(.201,-.023,.097,.084),(.222,-.027,.093,.083),(.265,-.061,.063,.059),(.286,-.075,.017,.018)],(.334,.275,.221),342,34)
            m.tube([(-.104,.189,0),(-.15,.146,.01),(-.181,.082,.007)],[.016,.014,.007],(.263,.229,.21),342)
        elif j==1:
            profile(m,[(.192,-.021,.098,.084),(.208,-.023,.092,.083),(.251,-.035,.078,.068),(.294,-.075,.039,.041),(.311,-.084,.01,.012)],dark,342,33)
            for k in range(46):
                z=.018*sin(k*6.91)
                m.tube([(.064,.067,z),(.068,.042,z),(.054,.013+.028*sin(k*3.6),z*.37)],[.002,.003,.0004],(.181,.142,.113),342,4)
        else:
            m.ellipsoid((-.052,.229,.0),(.053,.032,.046),dark,169)
            m.ellipsoid((-.076,.253,0),(.03,.026,.031),dark,169)
            m.tube([(-.066,.241,-.072),(-.073,.251,.077)],.003,(.705,.412,.16),342)
        result=np.concatenate([a,np.pad(m.array(),((0,0),(0,9)))])
        if j==0:np.save('work/person_traveller.npy',result)
        else:np.save('work/extra_'+name+'.npy',cluster(result))
if __name__=='__main__':ward()
