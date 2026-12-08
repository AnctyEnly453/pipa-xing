from pathlib import Path
import av
import numpy as np
from PIL import Image,ImageDraw
def contact(file,times,name):
    sheet=Image.new('RGB',(1080,142*((len(times)+3)//4)))
    d=ImageDraw.Draw(sheet)
    with av.open(str(file)) as f:
        v=f.streams.video[0]
        v.thread_type='AUTO'
        for i,t in enumerate(times):
            f.seek(int(t/v.time_base),stream=v)
            for frame in f.decode(v):
                if frame.time>=t-.0001:break
            x=(i%4)*270;y=(i//4)*142
            img=frame.reformat(width=268,height=121).to_image()
            sheet.paste(img,(x,y))
            d.text((x+3,y+121),str(round(t,2)))
    sheet.save('work/'+name+'.jpg',quality=94)
if __name__=='__main__':
    contact(next(Path('.').glob('*舱船*.mp4')),[1.1,3.38,5.71,8.13,12.03,13.63,15.33,16.13,17.4,18.1,19.88,20.5,22.03,23.13,24.88,26.6,38.99,39.28,39.38,39.48,39.70,39.84,40.05,40.33],'review-cabin')
