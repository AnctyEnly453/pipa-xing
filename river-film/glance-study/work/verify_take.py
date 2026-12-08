from pathlib import Path
import subprocess,json
from frames import contact
file=Path('琵琶女-欲语还休.mp4')
samples=[44.47,44.94,45.06,45.22,45.42,45.79,45.97,46.31,
         48.62,49.10,49.29,49.52,49.84,50.01,50.39,50.76,
         51.02,51.12,51.24,51.54,51.93,52.37,57.64,58.39]
contact(file,[t-2438/60 for t in samples],'final-review')
def probe(*args):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-of','json',*args,str(file)]))
video,audio=probe('-show_entries','stream=width,height,nb_frames,r_frame_rate,duration,channels')['streams']
assert video['nb_frames']=='1142' and video['r_frame_rate']=='60/1'
assert audio['channels']==2 and abs(float(audio['duration'])-float(video['duration']))<.003
print(video,audio)
subprocess.run(['ffmpeg','-v','error','-xerror','-i',str(file),'-f','null','-'],check=True)
# Keep a second, direct playback of the main gesture at its natural speed.
subprocess.run(['ffmpeg','-v','error','-y','-ss','7.96666667','-i',str(file),'-t','4.0666667','-vf','scale=1440:648','-c:v','h264_nvenc','-b:v','6M',
                '-c:a','aac','-b:a','192k','-movflags','+faststart','先有情-眼神特写.mp4'],check=True)
