"""Create episode-sized playback files using the original time of each part."""
from pathlib import Path
from assemble import ff,call
episodes=[('recital','续一-弦上到江心',3580,8678,['figure','cascade','recital']),
          ('memory','续二-京城旧梦',8678,14137,['memory']),
          ('answer','续三-同是天涯沦落人',14137,20109,['answer'])]
def episode(parts):
    key,name,start,end,pieces=parts
    seq=Path('work',key+'-list.ffconcat')
    seq.write_text("ffconcat version 1.0\n"+''.join("file '"+p+".mp4'\n" for p in pieces),'ascii')
    call(ff+['-hwaccel','cuda','-hwaccel_output_format','cuda','-f','concat','-safe','0','-i',seq,'-ss',start/60,'-i','assets/voice.m4a',
             '-t',(end-start)/60,'-map','0:v:0','-map','1:a:0','-map_chapters','-1','-vf','scale_cuda=1440:648','-c:v','h264_nvenc','-preset','p5',
             '-b:v','4100k','-maxrate','6M','-bufsize','12M','-c:a','aac','-b:a','240k','-af','afade=t=in:d=0.045,afade=t=out:st=%.6f:d=0.13'%((end-start)/60-.13),'-movflags','+faststart',name+'.mp4'])
if __name__=='__main__':
    import sys
    for e in episodes:
        if e[0] in sys.argv or len(sys.argv)==1:episode(e)
