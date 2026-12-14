import sys,os; sys.path.insert(0,'/home/claude/trainfx')
from build import *
D='/home/claude/work/gfx/models/supply/trains/'; os.makedirs(D,exist_ok=True)
write_dds(D+'tfrkphn_train_diffuse.dds',atl)
M=[('diesel','tfrkphn_train_diesel'),('coach','tfrkphn_train_coach'),('cargo','tfrkphn_train_cargo'),('ktx_power','tfrkphn_train_ktx_power'),('ktx_car','tfrkphn_train_ktx_car')]
g='# [안내] 지도 위 보급 열차 모델 (디젤 기관차, 무궁화호 객차, 컨테이너 화차, KTX). tools/trainfx/install.py 가 만든다.\nobjectTypes = {\n'
for k,n in M:
    print(n,write_mesh(D+n+'.mesh',n+'_shape',V[k],'tfrkphn_train_diffuse.dds'))
    g+='\tpdxmesh = {\n\t\tname = "%s_mesh"\n\t\tfile = "gfx/models/supply/trains/%s.mesh"\n\t\tmeshsettings = {\n\t\t\tname = "%s_shape"\n\t\t\tindex = 0\n\t\t\ttexture_diffuse = "tfrkphn_train_diffuse.dds"\n\t\t\ttexture_normal = "nonormal.dds"\n\t\t\ttexture_specular = "noproperties.dds"\n\t\t\tshader = "PdxMeshTrain"\n\t\t}\n\t\tscale = 0.5\n\t}\n'%(n,n,n)
g+='}\n'
open(D+'TFRKPHN_trains.gfx','w',encoding='utf-8',newline='\r\n').write(g)
# 원본과 같은 경로의 엔티티 파일을 덮어쓴다 (엔티티 이름은 게임이 직접 찾는 이름이라 그대로 둔다)
open(D+'european_train_locomotive_01.asset','w',encoding='utf-8',newline='\r\n').write('''# [안내] TFRKPHN: 지도 위 기관차를 한국 디젤 기관차 모델로 바꾼다. 원본의 증기 기관차 애니메이션과 연기는 쓰지 않는다.
animation = {
	name = "european_train_locomotive_01_idle"
	file = "european_train_locomotive_01_idle.anim"
}

animation = {
	name = "european_train_locomotive_01_moving"
	file = "european_train_locomotive_01_moving.anim"
}

entity = {
	name = "european_train_locomotive_01_entity"
	pdxmesh = "tfrkphn_train_diesel_mesh"

	default_state = "idle"
	state = { name = "idle" }
	state = { name = "moving" }
}
''')
open(D+'european_train_passenger_waggon_01.asset','w',encoding='utf-8',newline='\r\n').write('# [안내] TFRKPHN: 객차를 무궁화호 객차 모델로 바꾼다.\nentity = {\n\tname = "european_train_passenger_waggon_01_entity"\n\tpdxmesh = "tfrkphn_train_coach_mesh"\n}\n')
open(D+'european_train_cargowaggon_01.asset','w',encoding='utf-8',newline='\r\n').write('# [안내] TFRKPHN: 화차를 컨테이너 화차 모델로 바꾼다.\nentity = {\n\tname = "european_train_cargowaggon_01_entity"\n\tpdxmesh = "tfrkphn_train_cargo_mesh"\n}\n')
