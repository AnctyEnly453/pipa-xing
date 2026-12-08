from pathlib import Path
import subprocess,sys,json
from deliver import mix,dry
sys.path.insert(0,'work')
from frames import contact
import numpy as np
from scipy.signal import correlate
from scipy.io.wavfile import read
contact(mix,[.333,1.89,2.54,2.62,4.46,5.5,6.63,6.8,7.71,8.26,8.55,8.6667,8.7,9.97,11.43,13.88,15.52,16.09,17.38,17.56,17.7,18.91,19.09,21.6],'verified')
def run(args):return subprocess.check_output(args)
info=json.loads(run(['ffprobe','-v','error','-show_entries','stream=width,height,nb_frames,duration,r_frame_rate,channels','-of','json',mix]))['streams']
print(info)
assert info[0]['nb_frames']=='1314' and info[0]['r_frame_rate']=='60/1'
assert info[0]['duration']==info[1]['duration']=='21.900000'
def track(path):
    samples=run(['ffmpeg','-v','error','-i',path,'-vn','-f','f32le','-'])
    return np.frombuffer(samples,'<f4').reshape(-1,2)
def same(path):
    return run(['ffmpeg','-v','error','-i',path,'-map','0:v','-c:v','copy','-f','hash','-hash','sha256','-'])
assert same(mix)==same(dry)
added=track(mix)-track(dry)
fs,fx=read('work/wet.wav')
for time in [.162,2.548,6.64,16.022,17.551,18.914]:
    area=slice(int((time-.023)*fs),int((time+.12)*fs))
    ref=fx[area,0]
    offset=correlate(added[area,0],ref,method='fft').argmax()-len(ref)+1
    print('lag in samples',time,offset)
    assert abs(offset)<25
subprocess.run(['ffmpeg','-loglevel','error','-xerror','-i',mix,'-f','null','-'],check=True)
