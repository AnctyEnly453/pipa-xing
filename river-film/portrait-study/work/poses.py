from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from film import Engine, Image,ImageDraw
engine=Engine(840,378)
secs=[41.0,42.34,43.24,43.7,44.35,44.95,45.5,46.15,46.6,47.0,47.42,48.42,49.2,50.36,52.5,53.84,54.51,55.25,56.55,57.7,58.5,59.37,60.16,61.16,62.58,63.38,64.41,65.54,66.51,67.41]
page=Image.new('RGB',(1140,1900))
pen=ImageDraw.Draw(page)
for i,t in enumerate(secs):
    im=engine.still(t)
    im.save(f'work/phrase{t:.2f}.jpg',quality=96)
    x=380*(i%3)
    y=190*(i//3)
    page.paste(im.resize((380,171)),(x,y))
    pen.text((x,y+171),str(t))
page.save('work/layout.jpg',quality=94)
