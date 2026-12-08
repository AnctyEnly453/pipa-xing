"""Render the independent portrait study, preserving the original studio clock."""
from film import Engine,segment
from pathlib import Path
from assemble import ff,call
start=40.63333333333333
end=4072/60
title='琵琶女-灯下初见.mp4'
if __name__=='__main__':
    Path('work').mkdir(exist_ok=True)
    engine=Engine(1920,864)
    segment(engine,start,end,'work/study.mp4',samples=4)
    call(ff+['-i','work/study.mp4','-ss',start,'-i','assets/voice.m4a','-map','0:v','-map','1:a',
        '-t',end-start,'-c:v','copy','-c:a','aac','-b:a','240k','-af','afade=t=in:d=0.10,afade=t=out:st=26.97:d=0.26',
        '-movflags','+faststart',title])
