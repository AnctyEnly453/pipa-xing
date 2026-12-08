from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from film import *
seq=list(map(float,sys.argv[1:]))
e=Engine(720,324)
page=Image.new('RGB',(900,151*((len(seq)+2)//3)))
pen=ImageDraw.Draw(page)
for i,t in enumerate(seq):
    x,y=(i%3)*300,(i//3)*151
    im=e.still(t)
    page.paste(im.resize((300,135)),(x,y))
    pen.text((x+7,y+134),str(t))
page.save('work/montage.jpg',quality=94)
