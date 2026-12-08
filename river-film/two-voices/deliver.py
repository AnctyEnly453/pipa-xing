import subprocess
mix='琵琶行-嘈嘈切切错杂弹.mp4'
solo='嘈嘈切切-单听弦雨.mp4'
dry='嘈嘈切切-原曲对照.mp4'
if __name__=='__main__':
    for track,name in [('mix',mix),('dry',dry),('fx',solo)]:
        subprocess.run(['ffmpeg','-v','error','-y','-i','work/picture.mp4','-i','work/'+track+'.wav','-map','0:v','-map','1:a',
            '-c:v','copy','-c:a','aac','-b:a','320k','-movflags','+faststart',name],check=True)
