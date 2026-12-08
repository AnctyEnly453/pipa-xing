"""Single 60 fps timeline. The song is never cut at a picture edit."""
from pathlib import Path
import os,subprocess,json
os.chdir(Path(__file__).resolve().parent)
TITLE='琵琶行-江上相逢'
FULL=TITLE+'-高清全曲.mp4'
LIGHT=TITLE+'-全曲预览.mp4'
TAIL='琵琶行-良久立至青衫湿.mp4'
FF=['ffmpeg','-loglevel','error','-y']
EDITS=[
    (0,'../river-cut/work/intro.mp4'),
    (1407,'../river-cut/work/invite.mp4'),
    (2438,'../glance-study/work/study.mp4'),
    (3580,'../river-cut/work/figure.mp4'),
    (4072,'../two-voices/work/picture.mp4'),
    (5386,'../after-echo/work/picture.mp4'),
    (8678,'../capital-days/work/capital.mp4'),
    (9989,'../unspoken/work/unspoken.mp4'),
    (11592,'../two-cups/work/red.mp4'),
    (12635,'../two-cups/work/alone.mp4'),
    (13557,'../two-cups/work/answer.mp4'),
    (14626,'work/lodging.mp4'),
    (16008,'work/returning.mp4'),
    (17922,'work/dew.mp4'),
    (20109,None)]
CHAPTERS=[
    (0,'浔阳江头夜送客'),(23.45,'寻声暗问'),(40.633,'犹抱琵琶半遮面'),
    (67.867,'嘈嘈切切错杂弹'),(89.767,'间关莺语花底滑'),(113.98,'银瓶乍破'),
    (133.82,'唯见江心秋月白'),(144.633,'京城少年事'),(166.483,'五陵年少争缠头'),
    (193.2,'老大嫁作商人妇'),(210.573,'归来江口守空船'),(221.325,'夜深忽梦少年事'),
    (237.655,'同是天涯沦落人'),(243.767,'我从去年辞帝京'),(272.095,'莫辞更坐弹一曲'),
    (283.265,'感我此言良久立'),(298.705,'满座重闻皆掩泣'),(309.665,'江州司马青衫湿'),(328.05,'尾声')]
def probe(path):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(path)]))['streams']
def run(*cmd):
    subprocess.run([str(x) for x in cmd],check=True)
def playlist(first,tag):
    rows=['ffconcat version 1.0']
    for (start,path),(end,_) in zip(EDITS,EDITS[1:]):
        if start<first:continue
        video=probe(path)[0]
        assert int(video['nb_frames'])==end-start,path
        assert (video['width'],video['height'],video['r_frame_rate'])==(1920,864,'60/1')
        rows.extend([f"file '../{path}'",f'duration {(end-start)/60:.9f}'])
    name=Path('work',tag+'.ffconcat')
    name.write_text('\n'.join(rows)+'\n','utf8')
    return name
def chapters():
    meta=[';FFMETADATA1','title=琵琶行 · 江上相逢','artist=奇然、沈谧仁','composer=徒有琴']
    for (start,title),(end,_) in zip(CHAPTERS,CHAPTERS[1:]+[(335.15,'')]):
        meta+=['[CHAPTER]','TIMEBASE=1/1000',f'START={round(start*1000)}',f'END={round(end*1000)}','title='+title]
    name=Path('work/chapters.ffmeta')
    name.write_text('\n'.join(meta)+'\n','utf8')
    return name
def mux():
    for first,mix,out in [(14626,'tail',TAIL),(0,'complete',FULL)]:
        opts=[] if first else ['-f','ffmetadata','-i',chapters(),'-map_metadata','2','-map_chapters','2']
        run(*FF,'-f','concat','-safe','0','-i',playlist(first,mix),'-i','work/'+mix+'.wav',*opts,
            '-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','320k','-movflags','+faststart',out)
def proxy():
    run(*FF,'-hwaccel','cuda','-hwaccel_output_format','cuda','-i',FULL,'-map','0:v:0','-map','0:a:0','-map_chapters','0',
        '-vf','scale_cuda=1280:576','-r','30','-frames:v','10055','-c:v','h264_nvenc','-preset','p6','-b:v','2400k',
        '-maxrate','4600k','-bufsize','7M','-c:a','copy','-movflags','+faststart',LIGHT)
if __name__=='__main__':
    mux()
    proxy()
