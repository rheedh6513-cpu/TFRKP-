# 부산항 컨테이너 부두를 지도 장식물로 넣고, 부산의 원본 항구 모델은 땅 밑으로 내린다 (시험).
import sys,re; sys.path.insert(0,'/home/claude/trainfx')
from build3 import *
W='/home/claude/work/'; D=W+'gfx/models/buildings/landmarks/TFRKPHN/'
dif,nrm,spc=weather(A,seed=9)
write_dds(D+'tfrkphn_port_diffuse.dds',dif); write_dds(D+'tfrkphn_port_normal.dds',nrm); write_dds(D+'tfrkphn_port_specular.dds',spc)
print(write_mesh(D+'tfrkphn_busan_port.mesh','tfrkphn_busan_portShape',PORT,'tfrkphn_port_diffuse.dds'))
open(W+'gfx/entities/TFRKPHN_deco.gfx','w',encoding='utf-8',newline='\r\n').write('''# [안내] 지도 장식물 모델 (부산항 컨테이너 부두). tools/trainfx/install3.py 가 만든다.
objectTypes = {
	pdxmesh = {
		name = "tfrkphn_busan_port_mesh"
		file = "gfx/models/buildings/landmarks/TFRKPHN/tfrkphn_busan_port.mesh"
		meshsettings = {
			name = "tfrkphn_busan_portShape"
			index = 0
			texture_diffuse = "tfrkphn_port_diffuse.dds"
			texture_normal = "tfrkphn_port_normal.dds"
			texture_specular = "tfrkphn_port_specular.dds"
			shader = "PdxMeshAdvancedSnow"
		}
	}
}
''')
open(W+'gfx/entities/TFRKPHN_deco.asset','w',encoding='utf-8',newline='\r\n').write('''# [안내] 부산항 컨테이너 부두 지도 장식 (map/ambient_object.txt). 건물이 아니라 효과도 없고 부서지지 않는다.
entity = {
	name = "tfrkphn_busan_port_deco_entity"
	pdxmesh = "tfrkphn_busan_port_mesh"
	scale = 1.0
}
''')
# 지도 장식물 줄 (있으면 갈아 끼움)
p=W+'map/ambient_object.txt'; s=open(p,encoding='utf-8',newline='').read()
blk='type={\r\n\ttype="tfrkphn_busan_port_deco_entity"\r\n\tuse_animation=no\r\n\tscale=0.080000\r\n\talways_visible=yes\r\n\tobject={\r\n\t\tname="tfrkphn_busan_port_deco"\r\n\t\tposition={\r\n\t\t\t4823.00 9.50 1236.00 \r\n\t\t}\r\n\t\trotation={\r\n\t\t\t0 64 0 \r\n\t\t}\r\n\t}\r\n}\r\n'
s=re.sub(r'type=\{\r\n\ttype="tfrkphn_busan_port_deco_entity".*?\r\n\}\r\n','',s,flags=re.S)
if not s.endswith('\r\n'): s+='\r\n'
open(p,'w',encoding='utf-8',newline='').write(s+blk)
# 부산(1409)의 원본 항구 모델을 땅 밑으로
p=W+'map/buildings.txt'; s=open(p,encoding='utf-8',newline='').read()
old='1409;naval_base_spawn;4823.00;9.50;1236.00;1.11;7932'; new='1409;naval_base_spawn;4823.00;3.50;1236.00;1.11;7932'
assert old in s or new in s; s=s.replace(old,new); open(p,'w',encoding='utf-8',newline='').write(s)
