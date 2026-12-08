"""Render 20,109 frames, then mux the intact studio track once."""
from pathlib import Path
import subprocess,sys,os
import json
from captions import srt
os.chdir(Path(__file__).resolve().parent)
pieces=[('intro',0,1407),('invite',1407,2438),('approved',2438,3580),('figure',3580,4072),
        ('cascade',4072,5386),('recital',5386,8678),('memory',8678,14137),('answer',14137,20109)]
chapters=[(0,'浔阳江头夜送客'),(23.45,'移船相近邀相见'),(40.62,'犹抱琵琶半遮面'),
 (4072/60,'大弦嘈嘈如急雨'),(5386/60,'冰泉冷涩弦凝绝'),(111.73,'银瓶乍破水浆迸'),
 (133.82,'唯见江心秋月白'),(144.62,'自言本是京城女'),(166.62,'一曲红绡不知数'),
 (188.54,'门前冷落鞍马稀'),(209.86,'去来江口守空船'),(221.36,'夜深忽梦少年事'),
 (235.62,'同是天涯沦落人'),(270.27,'为君翻作琵琶行'),(281.73,'却坐促弦弦转急'),
 (304.63,'江州司马青衫湿'),(327.48,'尾声')]
out='琵琶行-灯下江声.mp4'
ff=['ffmpeg','-v','error','-y']
def call(cmd):subprocess.run(list(map(str,cmd)),check=True)
def compose():
    listing=['ffconcat version 1.0']
    for name,a,b in pieces:
        path='work/'+name+'.mp4'
        frames=int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',path]).strip())
        assert frames==b-a,(name,frames,b-a)
        listing+=["file '"+name+".mp4'",f'duration {(b-a)/60:.9f}']
    Path('work/sequence.ffconcat').write_text('\n'.join(listing)+'\n',encoding='ascii')
    meta=[';FFMETADATA1','title=琵琶行 · 灯下江声','artist=奇然、沈谧仁','composer=徒有琴','comment=白居易原诗 · 平行世界工作室音乐 · 三维动画']
    for (start,name),(end,_) in zip(chapters,chapters[1:]+[(335.15,'')]):
        meta+=['[CHAPTER]','TIMEBASE=1/1000',f'START={round(start*1000)}',f'END={round(end*1000)}','title='+name]
    Path('work/credits.ffmeta').write_text('\n'.join(meta)+'\n','utf8')
    call(ff+['-f','concat','-safe','0','-i','work/sequence.ffconcat','-i','assets/voice.m4a','-f','ffmetadata','-i','work/credits.ffmeta',
          '-map','0:v:0','-map','1:a:0','-map_metadata','2','-map_chapters','2','-c','copy','-movflags','+faststart',out])
    srt('琵琶行-全曲歌词.srt')
def proxy():
    call(ff+['-hwaccel','cuda','-hwaccel_output_format','cuda','-i',out,'-map','0:v:0','-map','0:a:0','-map_chapters','0',
        '-vf','scale_cuda=1280:576','-r','30','-c:v','h264_nvenc','-preset','p5','-b:v','2200k','-maxrate','5M','-bufsize','10M',
        '-c:a','copy','-movflags','+faststart','琵琶行-便览.mp4'])
def render(name,a,b):
    if name in ('intro','cascade'):
        call([sys.executable,'heritage.py',name])
    else:
        call([sys.executable,'film.py','--samples',4 if name=='approved' else 3 if name=='figure' else 2,'--from-sec',a/60,'--to-sec',b/60,'--out','work/'+name+'.mp4'])
if __name__=='__main__':
    flags=sys.argv[1:]
    Path('work').mkdir(exist_ok=True)
    if '--compose' not in flags and '--proxy' not in flags:
        for shot in pieces:render(*shot)
    if '--proxy' not in flags:compose()
    proxy()
