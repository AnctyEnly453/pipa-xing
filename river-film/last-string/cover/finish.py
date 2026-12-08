from cover import *
from PIL import ImageFont
moon[:]=[-.474,.109]
ROOTFONT=Path('C:/Windows/Fonts')
def light(name):
    s=shader(name)
    if name=='sky.glsl':
        s=s.replace('1.01,1.02,1.01','1.51,1.52,1.51').replace('.025,.026','.018,.0186')
        s=s.replace('float h=','float h=.51*')
    if name=='world.glsl':
        s=s.replace('vec3(-.30,.157,-.94)','vec3(-.454,.126,-.89)').replace('vec3(.34,.39,.55)','vec3(.44,.51,.66)')
        s=s.replace('result=vec4(col,d);','vec2 co=vec2(atan(ray.x,-ray.z),asin(ray.y));float moonR=distance(co,vec2(-.474,.109));col=mix(col,vec3(1.,1.014,1.04)*(.846+.124*fb(co*194.)),1.-smoothstep(.018,.0187,moonR));result=vec4(col,d);')
    if name=='skin.glsl':
        s=s.replace('float occ=occlusion(world);','float occ=.67+.33*occlusion(world);')
        s=s.replace('vec3(1.,.36,.38)','vec3(.46,.44,.78)')
        s=s.replace('vec3(-.81,.43,-.72)','vec3(-.88,.47,-.43)').replace('+.31*side+.60*side*fres','+.48*side+.75*side*fres')
    if name=='post.glsl':
        s=s.replace('col=verse(col,uv);','col*=.66+.34*smoothstep(.22,.48,uv.x);col=verse(col,uv);')
    return s
film.read=light
def focus(d,y,across,level,roll,x,head,at=45.34,tele=1.4):
    t=angle(at,24,d,y,across,x,level,roll,head,.0026)
    shot=film.story.camera()
    shot['eye']-=shot['ahead']*(tele-1)*d
    shot['focal']/=tele
    film.story.camera=lambda *args:shot.copy()
    return t

candidates=[
(.83,1.795,.67,1.696,.69,.233,.43),
(.81,1.792,.70,1.732,.57,.222,.51),
(.85,1.791,.68,1.773,.53,.217,.55),
(.915,1.774,.675,1.76,.57,.22,.61),
(.94,1.763,.67,1.805,.45,.196,.72),
(.87,1.786,.68,1.738,.84,.251,.74),
(.89,1.783,.67,1.752,.86,.257,.49),
(.99,1.767,.684,1.758,.78,.265,.52),
(.95,1.782,.664,1.753,.71,.238,.67)]
def look():
    engine=film.Engine(800,450)
    out=Image.new('RGB',(1200,3*240))
    for n,args in enumerate(candidates):
        t=focus(*args)
        im=engine.still(t).resize((400,225),Image.Resampling.LANCZOS)
        x,y=n%3*400,n//3*240
        out.paste(im,(x,y))
        ImageDraw.Draw(out).text((x,y+225),str(n))
    out.save(ROOT/'work'/'focus.jpg',quality=98)
if __name__=='__main__':look()



