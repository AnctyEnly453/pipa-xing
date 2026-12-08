import torch, subprocess, numpy as np
from demucs.pretrained import get_model
from demucs.apply import apply_model
from scipy.io.wavfile import write
torch.set_num_threads(6)
model=get_model('htdemucs')
raw=subprocess.check_output(['ffmpeg','-loglevel','error','-i','assets/voice.m4a','-ac','2','-ar','44100','-f','f32le','-'])
x=torch.from_numpy(np.frombuffer(raw,'<f4').copy().reshape(-1,2).T)
scale=x.mean(0).std()
with torch.no_grad():
    stems=apply_model(model,(x/scale)[None],shifts=0,device='cuda' if torch.cuda.is_available() else 'cpu')[0]*scale
for s,v in zip(model.sources,stems):
    write('work/'+s+'.wav',44100,v.mean(0).cpu().numpy())
