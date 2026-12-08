from pathlib import Path
p=Path('deliver.py')
s=p.read_text('utf8')
s=s[:s.index('parts=')]+"""parts=[('veil',11592,11927),('ledger',11927,12635),('alone',12635,13557),('answer',13557,14626)]
solo='琵琶行-两盏茶.mp4'
full='琵琶行-从京城到天涯.mp4'
old=Path('../unspoken/琵琶行-京城到门前.mp4')
"""+s[s.index('ff='):]
p.write_text(s[:s.index('def compose():')]+"""def compose():
    mux(parts,'mix',solo)
    subprocess.run(ff+['-i',str(old),'-map','0:v:0','-c:v','copy','work/before.mp4'],check=True)
    mux([('before',8678,11592),*parts],'extended',full)
    verify(solo,3034)
    verify(full,5948)
if __name__=='__main__':compose()
""",'utf8')
