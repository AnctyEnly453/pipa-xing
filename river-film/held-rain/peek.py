from film import Engine,Image,ImageDraw
from embrace import BASE
e=Engine(880,396)
ts=[.12,1.41,1.99,2.68,3.89,4.79,5.83,6.65,6.93,7.52,8.12,8.57,8.67,8.73,9.57,10.74,11.64,12.66,13.15,13.56,14.91,15.63,16.01,16.17,16.81,17.45,17.56,17.73,17.88,18.54,18.96,19.16,19.57,19.76,20.44,21.76]
page=Image.new('RGB',(1088,9*141))
pen=ImageDraw.Draw(page)
for j,s in enumerate(ts):
    im=e.still(BASE+s)
    im.save(f'work/test{s}.jpg',quality=95)
    x,y=j%4*272,j//4*141
    page.paste(im.resize((272,122)),(x,y))
    pen.text((x+5,y+122),str(s))
page.save('work/grid.jpg',quality=94)
