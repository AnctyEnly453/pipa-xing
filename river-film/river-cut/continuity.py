"""Share the player across the river opening and the reflection in the droplet."""
import numpy as np
from film import Engine,uniform,rig
import anatomy,stage,story,glance,pendants

class Ensemble:
    def __init__(self):
        self.e=Engine(320,144)
        self.e.lightBuffer.clear()
    def draw(self,local,flip,scoreTime):
        e=self.e
        t=scoreTime
        v=dict(local)
        v.update(stage.settings(t,'perform'))
        v.update(tm=t,flipY=flip,beat=story.note(t)[0])
        uniform(e.model,v)
        idx=round(t*60)
        e.model['digits'].write(anatomy.fingers(idx))
        bones=rig(idx,0,False,'')
        e.model['playerBones'].write(bones)
        e.model['eyes']=(.000,-.0027,.27,0.)
        e.model['feeling']=(.17,.0,.09,0.)
        e.model['gravity'].write(pendants.directions(t,'perform'))
        e.cast(stage.stages['perform'][1],t)
