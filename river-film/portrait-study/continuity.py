"""Share the same lit cabin and articulated player with the earlier shots."""
import numpy as np
from film import Engine,uniform,rig
import anatomy,stage,story
from functools import lru_cache

class Ensemble:
    def __init__(self):
        self.e=Engine(320,144)
    def draw(self,local,flip,scoreTime):
        e=self.e
        t=scoreTime
        u=stage.settings(t,'perform')
        p,phase=story.note(t)
        v=dict(local)
        v.update(u)
        v.update(tm=t,flipY=flip,beat=p)
        uniform(e.model,v)
        e.model['digits'].write(anatomy.fingers(round(t*60)))
        e.model['playerBones'].write(rig(round(t*60),0,False))
        e.cast(stage.stages['perform'][1],t)
