from film import Engine,Image,ImageDraw
from year import START
e=Engine(880,396)
dates=[166.51,166.91,167.32,167.71,168.19,168.29,168.78,169.20,169.69,170.12,170.31,170.75,171.11,171.68,171.78,172.34,172.84,173.43,173.77,174.39,174.66,175.17,175.56,176.12,176.48,176.86,177.32,177.78,178.19,178.65,179.22,179.52,179.91,180.52,181.47,182.66]
sheet=Image.new('RGB',(1200,9*153))
pen=ImageDraw.Draw(sheet)
for j,t in enumerate(dates):
    im=e.still(t)
    im.save(f'work/test{t}.jpg',quality=96)
    x,y=j%4*300,j//4*153
    sheet.paste(im.resize((300,135)),(x,y))
    pen.text((x+4,y+136),str(t))
sheet.save('work/first.jpg',quality=95)
