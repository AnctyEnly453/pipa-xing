import subprocess
mix='琵琶行-怀中弦叶上雨.mp4'
dry='怀中弦叶上雨-原声对照.mp4'
if __name__=='__main__':
    for source,name in [('work/mix.wav',mix),('work/dry.wav',dry)]:
        subprocess.run(['ffmpeg','-v','error','-y','-i','work/picture.mp4','-i',source,'-map','0:v:0','-map','1:a:0',
            '-c:v','copy','-c:a','aac','-b:a','320k','-movflags','+faststart',name],check=True)
