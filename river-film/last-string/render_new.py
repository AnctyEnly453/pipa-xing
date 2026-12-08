import subprocess,sys
parts=[('red',11592,12635),('alone',12635,13557),('answer',13557,14626)]
if __name__=='__main__':
    for key,a,b in parts:
        subprocess.run([sys.executable,'film.py','--samples','3','--from-sec',str(a/60),'--to-sec',str(b/60),'--out','work/'+key+'.mp4'],check=True)
