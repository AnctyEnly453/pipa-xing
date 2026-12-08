from film import Engine,Image,ImageDraw
e=Engine(960,432)
ts=[90.41,91.4,93.17,95.43,96.42,99.28,99.65,105.95,110.95,113.91,114.06,114.32,114.85,115.65,116.55,116.82,117.33,118.41,120.74,122.65,126.78,126.92,128.86,129.08,129.405,129.48,129.57,129.74,130.45,134.98,139.53,144.55]
page=Image.new('RGB',(1200,8*152))
pen=ImageDraw.Draw(page)
for j,s in enumerate(ts):
    im=e.still(s)
    im.save(f'work/test{s}.jpg',quality=94)
    x,y=j%4*300,j//4*152
    page.paste(im.resize((300,135)),(x,y))
    pen.text((x+5,y+135),str(s))
page.save('work/grid.jpg',quality=94)
