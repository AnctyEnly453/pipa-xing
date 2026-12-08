"""Sample the rendered frames, including both sides of each editorial join."""
import cv2,bisect
from PIL import Image,ImageDraw
from assembly import EDITS,FULL
def sheet(name,stamps,assembled=False):
    out=Image.new('RGB',(1200,153*((len(stamps)+3)//4)))
    pen=ImageDraw.Draw(out)
    prev=None
    for i,t in enumerate(stamps):
        n=round(t*60)
        start,path=(0,FULL) if assembled else EDITS[bisect.bisect_right([pt for pt,_ in EDITS],n)-1]
        if prev!=path:
            if prev:video.release()
            video=cv2.VideoCapture(path)
            prev=path
        video.set(cv2.CAP_PROP_POS_FRAMES,n-start)
        ok,frame=video.read()
        assert ok,(t,path)
        im=Image.fromarray(cv2.resize(frame,(300,135),interpolation=cv2.INTER_AREA)[:,:,::-1])
        x,y=(i%4)*300,(i//4)*153
        out.paste(im,(x,y))
        pen.text((x+1,y+135),str(round(t,3)))
    out.save('work/'+name+'.jpg',quality=94)
if __name__=='__main__':
    sheet('first',[2,8.8,9.57,10.54,11.56,13.52,16.12,20.4,23.4,23.47,25,32.1,40.5,42.7,45.3,48.53,49.73,51.13,57.68,61.3,67.84,68.88,72.8,89.75,89.767,94.13,113.99,144.65])
    sheet('closing',[244.1,246.1,248.4,250.,252.66,254.75,256.15,257.61,259.9,262.68,263.43,265.1,269.88,271.3,272.0,273.6,278.61,283.76,285.51,287.51,288.63,289.2,299.53,303.86,307.3,311.3,313.88,320.72,323.26,325.42,327.5,332.3])

