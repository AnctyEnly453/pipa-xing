from film import Engine,Image,ImageDraw
from embrace import BASE
e=Engine(880,396)
ts=[.34,1.41,1.91,2.61,3.29,3.61,3.99,4.34,4.63,4.9,5.16,5.73,5.88,5.94,6.42,6.51,7.16,7.93,8.96,10.21,10.69,10.83,11.41,11.46,12.09,12.79,13.49,14.15,14.24,14.34,14.92,15.57,16.34,17.74,19.14,21.66]
page=Image.new('RGB',(1088,9*141))
pen=ImageDraw.Draw(page)
for j,s in enumerate(ts):
    im=e.still(BASE+s)
    im.save(f'work/test{s}.jpg',quality=95)
    x,y=j%4*272,j//4*141
    page.paste(im.resize((272,122)),(x,y))
    pen.text((x+5,y+122),str(s))
page.save('work/grid.jpg',quality=94)
