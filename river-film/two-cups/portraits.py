from film import Engine,Image
e=Engine(1920,864)
for t,center in [(165.17,722),(154.87,780),(163.46,895),(162.61,978),(177.21,659)]:
    im=Image.frombytes('RGB',e.size,e.pixels(t,4)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    im.crop((center-258,110,center+258,627)).save(f'work/portrait{t}.png')
