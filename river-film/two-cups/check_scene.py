from film import Engine,Image,ImageDraw
e=Engine(960,432)
dates=[166.52,166.93,167.37,167.76,168.03,168.19,168.31,168.51,168.78,168.94,169.31,169.64,169.98,170.31,170.85,171.23,171.67,172.04,172.54,173.16,173.51,174.57,175.71,176.38,177.22,177.91,178.67,179.12,179.55,180.31,181.17,182.41,183.01,183.51,184.36,184.81,185.68,186.23,187.48,188.36,188.83,189.52,189.89,190.21,190.38,190.72,191.7,192.88]
for page in range(2):
    sheet=Image.new('RGB',(1200,6*153))
    pen=ImageDraw.Draw(sheet)
    for j,t in enumerate(dates[page*24:page*24+24]):
        im=e.still(t)
        im.save(f'work/test{t}.jpg',quality=96)
        x,y=j%4*300,j//4*153
        sheet.paste(im.resize((300,135)),(x,y))
        pen.text((x+4,y+136),str(t))
    sheet.save(f'work/check{page}.jpg',quality=95)
