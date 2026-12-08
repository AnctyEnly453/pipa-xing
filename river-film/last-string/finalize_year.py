from pathlib import Path
exec(Path('configure.py').read_text().split("patch('film.py'")[0])
patch('year.py',[
('C(.0,1.104,2.26,11','C(.0,1.104,1.381,11'),
('C(-.186,.842,1.97,-7','C(-.147,.893,1.32,4'),
('C(-.196,.672,2.13,-23','C(-.084,.923,1.41,12'),
("if shots[index][1]=='enter':cam['focus']+=.43","""if shots[index][1]=='enter':cam['focus']+=.23
    if shots[index][1]=='passing':cam['focal']+=.107*acting.step(174.42,175.13,t)""")])
patch('annual_actors.py',[
("2.01,-1,167.11,168.32","2.01,-1,167.69,169.29"),
("2.82,1,168.17,169.52","2.82,1,168.51,170.32"),
('interval(t,168.42,168.87,169.39,169.81)','interval(t,169.14,169.44,169.69,170.16)'),
('interval(t,169.05,169.35,169.61,170.37)','interval(t,169.58,169.86,170.03,170.43)'),
('170.12,-.34,.11,.46','170.12,-.46,.117,.51'),('170.36,-.32,.17,.47','170.36,-.44,.218,.51'),
("joy=joy,","joy=joy+.094*(1.-step(172.92,174.18,t)),"),
('if pickup>.62:p.mode=\'grip\'','if pickup>.62:p.mode=\'point\''),
('right=mix(right,[.205','right[2]-=.024*pickup\n    right=mix(right,[.205'),
('(.20 if j==1 else .0)*interval(t,168.18,169.43,170.31,171.62)','(.23 if j==1 else .0)*interval(t,168.74,169.45,170.31,171.62)'),
("head,nod,joy=gaze(t)","head,nod,joy=gaze(t)"),
("ready*=rate","ready*=rate")])
patch('shaders/year.vert',[
('q.y+=loose*.067','q.y+=loose*.116'),
('q.z+=loose*.045','q.z+=loose*.067'),
('tm-168.7','tm-169.30')])
patch('shaders/year.frag',[
("float shine=(.52+.47*abs(dot(N,key)));","float shine=(.58+.31*abs(dot(N,key))+.092*cos(local.x*69.+local.y*238.));"),
("col=mix(vec3(.255,.216,.238),vec3(.059,.039,.054),trim);","""col=mix(vec3(.281,.188,.16),vec3(.072,.051,.049),trim);
        float border=abs(mod(world.z+.414,.83)-.414);
        float lamp=exp(-pow((world.y-1.30)/.81,2.))*exp(-pow((border-.14)/.29,2.));
        col+=vec3(.396,.187,.066)*lamp;""")])
patch('film.py',[("**captions.config(t)","**captions.config(max(t,166.655))")])
