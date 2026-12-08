from pathlib import Path
def edit(name,pairs):
 p=Path(name);s=p.read_text('utf8')
 for a,b in pairs:
    assert a in s,(name,a)
    s=s.replace(a,b)
 p.write_text(s,'utf8')
edit('player.py',[('-.021,.449,0','-.021,.492,0'),('.125-.018*cover','.125+.038*cover'),
    ('.112,.074','.079,.061'),('.107,.076','.074,.063'),('.113,.076','.080,.063'),('.112,.077','.081,.062'),
    ('(-.489,0,.046,.044),(-.48,0,.078,.062),(-.452,0,.106,.073),(-.419,0,.013,.013)','(-.477,0,.001,.002),(-.469,0,.047,.042),(-.452,0,.077,.061),(-.419,0,.013,.013)'),
    ('    # A braided loop', '''    # Folded brocade lapels, with a pale undercollar along the neckline.
    for side in [-1,1]:
        path=np.array([[-.076,.504,side*.051],[-.033,.51,side*.070],[.013,.492,side*.104],
          [.05,.471,side*.123],[.087,.437,side*.104],[.108,.397,side*.076],[.119,.353,side*.022],[.125,.293,-side*.038]])
        for a,b,col in [(0,.015,(.91,.76,.56)),(-.034,-.004,(.42,.075,.047)),(-.036,-.032,binding)]:
            m.grid([[p+[.005,h,0] for h in [a,b]] for p in path],col,160)
    # A braided loop''')])
edit('anatomy.py',[
    ('[18,31,39,34,34]','[42,37,43,44,49]'),
    ("drift=(i-2)*.043","drift=(2-i)*.041"),
    ('A([.102,h-.073,.085])','A([.109,h-.073,.077])'),
    ('-.048+.012*sin(1.37*t),.091','-.048+.012*sin(1.37*t),.087')
])
edit('shaders/skin.glsl',[
('vec3(.82,.53,.37)','vec3(.92,.39,-.04)'),
('vec3(.284,.298,.342)+vec3(.99,.785,.62)*diffuse*.822','vec3(.237,.253,.287)+vec3(1.,.782,.61)*diffuse*.735'),
('if(tx.a<.32)discard;','if(tx.a<(kind==703?.56:.34))discard;'),
('if(kind==704){','if(kind==702||kind==703)col=vec3(.115,.078,.061)+vec3(.18,.125,.095)*(.25+1.-tx.a);\n        if(kind==704){')])
edit('shaders/aboard.glsl', [('if(mat==700||mat==703){','if(mat==702)p.y+=.0025*cos((abs(p.z)-.029)*120.)+.002;\n            if(mat==700||mat==703){')])
edit('story.py',[('face(1.77,4,2),face(.94,-16,4)','face(1.59,1,2),face(.98,-18,4)')])
# Keep the underlying meshes and textures credited in the source package.
Path('assets/anatomy/NOTICE.txt').write_text('Anatomical head and hand meshes, morph targets, weights and surface materials derived from MakeHuman system assets, CC0.\nhttps://github.com/makehumancommunity/makehuman/tree/master/makehuman/data\nhttps://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip\nUsed the young_asian_female skin, ponytail01, eyebrow003, eyelashes01. The animation, ornament, costumes and sets are original to this project.\n','utf8')
