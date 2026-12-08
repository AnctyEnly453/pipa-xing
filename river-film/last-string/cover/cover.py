"""A dedicated still, using the same face, lute, and hand rig as the film."""
from portrait import *
base=film.phrasing.meeting
savedpose=film.glance.pose
savedeyes=film.glance.controls
read=film.read
moon=[-.46,.164]
def shader(name):
    s=read(name)
    if name=='sky.glsl':
        s=s.replace('vec2(-.305,.157)',f'vec2({moon[0]},{moon[1]})').replace('smoothstep(.036,.0373','smoothstep(.025,.026')
    return s
film.read=shader
film.stage.stages['arrival']=(0,'woman actor styled lute'.split())
def angle(time,az,d,y,at,x,level,roll,head,aperture=.004):
    def meeting(t):
        values=base(t).copy()
        values[7]=x-.049
        values[8]=level-1.176+film.glance.lowering(t)+.008
        values[9]=roll+.154
        return values
    def headpose(t,v):
        yaw,pitch,look,nod,cant=savedpose(t,v)
        return yaw,pitch,look+head,nod,cant
    def gaze(t,b):
        eyes,emotion=savedeyes(t,b)
        return (.001,.001,eyes[2]+.045,eyes[3]),emotion
    film.glance.controls=gaze
    film.glance.pose=headpose
    film.phrasing.meeting=meeting
    film.rig.cache_clear()
    return frame(time,az,d,y,at,aperture)
def tests():
    engine=film.Engine(800,450)
    out=Image.new('RGB',(1200,4*245))
    shots=[
      (45.51,21,.96,1.774,.64,.19,1.603,.42,.16),
      (45.48,21,.94,1.767,.63,.20,1.659,.37,.27),
      (45.45,18,.89,1.775,.64,.19,1.641,.25,.41),
      (45.46,15,.90,1.77,.68,.22,1.685,.11,.49),
      (45.46,19,1.02,1.747,.63,.198,1.703,.38,.47),
      (45.46,23,.99,1.752,.65,.228,1.701,.54,.49),
      (45.46,23,.89,1.783,.68,.255,1.68,.77,.52),
      (45.50,25,1.02,1.762,.64,.257,1.703,.70,.30),
      (45.46,23,.84,1.792,.68,.241,1.68,.43,.21),
      (45.46,22,.95,1.774,.65,.245,1.725,.37,.60),
      (45.53,26,.99,1.745,.66,.247,1.726,.53,.54),
      (45.47,24,.96,1.771,.68,.254,1.744,.60,.55)]
    for i,args in enumerate(shots):
        t=angle(*args)
        im=engine.still(t).resize((400,225),Image.Resampling.LANCZOS)
        x,y=i%3*400,i//3*245
        out.paste(im,(x,y))
        ImageDraw.Draw(out).text((x,y+226),str(i))
    out.save(ROOT/'work/choose.jpg',quality=97)
if __name__=='__main__':tests()




