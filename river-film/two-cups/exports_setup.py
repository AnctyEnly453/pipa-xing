from pathlib import Path
p=Path('deliver.py')
s=p.read_text('utf8')
a=s.index('parts=')
b=s.index('old=',a)
s=s[:a]+"""parts=[('interrupt',9989,10404),('friends',10404,10759),('memory',10759,11592)]
solo='琵琶行-话到唇边.mp4'
full='琵琶行-京城到门前.mp4'
"""+s[b:]
s=s.replace('verify(solo,978)','verify(solo,1603)').replace('verify(full,2289)','verify(full,2914)')
p.write_text(s,'utf8')
p=Path('build.py')
s=p.read_text().replace('    for key,first,last in parts:',"    run(sys.executable,'sculpt_guests.py')\n    run(sys.executable,'secondary.py')\n    for key,first,last in parts:").replace('8773438','9273438').replace('feast_audio','quiet_room')
p.write_text(s)
