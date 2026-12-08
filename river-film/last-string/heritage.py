from pathlib import Path
import sys
from film import segment
from story import OPEN
def engine(name,size):
    if name=='intro':
        from overture.film import Engine
    else:
        from cascade.film import Engine
    return Engine(*size)
if __name__=='__main__':
    name=sys.argv[1]
    review=len(sys.argv)>2
    e=engine(name,(800,360) if review else (1920,864))
    if review:
        seq=[9.04,16.2,19.1,22.2] if name=='intro' else [6.8,8.75,10.75,17.77,20.23]
        for i,t in enumerate(seq):
            e.still(t).save(f'work/{name}{i}.jpg')
    else:
        segment(e,0.,OPEN if name=='intro' else 21.9,'work/'+name+'.mp4',3)
