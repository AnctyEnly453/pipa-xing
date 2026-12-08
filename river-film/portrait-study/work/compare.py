from pathlib import Path
import av
from PIL import Image,ImageFont,ImageDraw
import subprocess,json
file=Path('琵琶女-灯下初见.mp4')
old=Path('../琵琶行-江上相逢.mp4')
offset=2438/60
def frames(path,seconds,base):
    images=[]
    with av.open(str(path)) as container:
        stream=container.streams.video[0]
        stream.thread_type='AUTO'
        for t in seconds:
            instant=t-base
            container.seek(max(0,int(instant/stream.time_base)),stream=stream)
            for frame in container.decode(stream):
                if frame.time>=instant-.001:
                    images.append(frame.to_image())
                    break
    return images
def compare():
    instants=[45.40,50.48,58.22]
    pairs=[frames(old,instants,0),frames(file,instants,offset)]
    sheet=Image.new('RGB',(1406,710),(22,18,23))
    pen=ImageDraw.Draw(sheet)
    font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',25)
    for col,images in enumerate(pairs):
        x=706*col
        pen.text((x+26,12),['上一版','灯下初见'][col],font=font,fill=(239,223,202))
        for row,im in enumerate(images[:2]):
            sheet.paste(im.resize((700,315),Image.Resampling.LANCZOS),(x,67+320*row))
    sheet.save('同句对照.jpg',quality=96)
    for im,title in zip(pairs[1],['半遮面','先有情','低眉']):
        im.save(title+'.jpg',quality=96)
    instants=[41,42.65,43.37,44.58,44.94,45.4,46.24,46.58,47.62,49.11,49.66,50.13,50.48,50.93,51.31,51.72,53.4,55.6,57.45,58.2,59.19,61.6,64.71,66.9]
    review=Image.new('RGB',(1120,126*6))
    for i,im in enumerate(frames(file,instants,offset)):
        review.paste(im.resize((280,126),Image.Resampling.LANCZOS),(280*(i%4),126*(i//4)))
    review.save('work/review.jpg',quality=93)
def check():
    info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=width,height,nb_frames,duration,channels,r_frame_rate','-of','json',str(file)]))
    print(info)
    video,audio=info['streams']
    assert video['nb_frames']=='1634' and video['r_frame_rate']=='60/1'
    assert abs(float(audio['duration'])-float(video['duration']))<.02 and audio['channels']==2
    subprocess.run(['ffmpeg','-v','error','-xerror','-i',file,'-f','null','-'],check=True)
compare()
check()
