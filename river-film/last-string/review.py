from pathlib import Path
import subprocess,sys,json
from deliver import mix,dry
sys.path.insert(0,'work')
from frames import contact
import numpy as np
from scipy.signal import correlate
from scipy.io.wavfile import read
contact(mix,[.41,1.87,1.95,2.57,3.28,3.97,4.64,4.97,5.11,5.88,5.94,6.03,7.89,9.91,10.69,10.87,11.41,12.15,12.77,13.48,14.06,14.14,14.23,14.33,14.38,15.52,15.85,16.78,17.59,17.82,19.14,21.8],'verified')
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
fs,fx=read('work/add.wav')
for time in [1.864,2.548,3.229,4.594,5.105,5.884,5.979,6.436,6.557,11.413,12.773,14.139,14.229,15.190,17.551,18.914]:
    area=slice(int((time-.023)*fs),int((time+.12)*fs))
    ref=fx[area,0]
    offset=correlate(added[area,0],ref,method='fft').argmax()-len(ref)+1
    print('lag in samples',time,offset)
    assert abs(offset)<25
subprocess.run(['ffmpeg','-loglevel','error','-xerror','-i',mix,'-f','null','-'],check=True)

