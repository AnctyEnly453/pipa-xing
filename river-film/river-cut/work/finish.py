from pathlib import Path
f=Path('制作说明.txt')
s=f.read_text('utf8').replace('江上相逢','灯下江声').replace('重建四个段落','重建八个段落')
s=s.replace('anatomy.py 控制手指','glance.py 和 pendants.py 负责眼神、呼吸与首饰的运动，recital.py 编排演奏停顿，remember.py 和 witness.py 负责身世与诗人的回应。anatomy.py 控制手指')
s+='\n成片保留了《欲语还休》通过的 1142 帧原始画面。重新渲染时，这些帧会由当前版本的模型和着色器计算。可在完整渲染后运行 python exports.py 输出三个分段便览。\n'
f.write_text(s,'utf8')
p=Path('assets/anatomy/NOTICE.txt')
s=p.read_text('utf8').split('Used the')[0]+'The base mesh, male/female morph targets and young_asian_female skin are used for the characters. The earlier texture set also included ponytail01, eyebrow003, eyelashes01. Hair, lash curves, facial motion, costumes and sets for this cut are authored in this project.\n'
p.write_text(s,'utf8')
from zipfile import ZipFile,ZIP_DEFLATED
files=[*Path('.').glob('*.py'),*Path('.').glob('*.txt'),Path('render.cmd')]
for folder in ['assets','shaders','cascade','overture']:
    files.extend(p for p in Path(folder).rglob('*') if p.is_file() and '__pycache__' not in p.parts)
with ZipFile('灯下江声-渲染工程.zip','w',ZIP_DEFLATED) as z:
    for p in sorted(files):z.write(p)
with ZipFile('灯下江声-渲染工程.zip') as z:assert not z.testzip()
