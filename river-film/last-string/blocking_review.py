from film import Engine
from PIL import Image,ImageDraw
e=Engine(600,270)
times=[298.71,299.03,299.44,299.84,300.18,300.89,301.27,301.86,302.31,302.75,303.19,303.56,303.94,304.33,304.61,330.33,331.42,332.33,333.19,334.41]
out=Image.new('RGB',(1200,750))
for n,t in enumerate(times):
    x=n%4*300
    y=n//4*150
    out.paste(e.still(t).resize((300,135)),(x,y))
    ImageDraw.Draw(out).text((x,y+134),str(t))
out.save('work/blocking.jpg',quality=94)

