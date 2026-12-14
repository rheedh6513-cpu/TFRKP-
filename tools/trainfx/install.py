import sys,os; sys.path.insert(0,'/home/claude/trainfx')
from build import *
from build2 import E8,atl2
MIX=True   # 기관차 자리에 7500호대와 8200호대를 함께 넣고 동작 확률로 하나만 보이게 하는 시험. 게임에서 안 되면 False.
D='/home/claude/work/gfx/models/supply/trains/'; os.makedirs(D,exist_ok=True)
write_dds(D+'tfrkphn_train_diffuse.dds',atl); write_dds(D+'tfrkphn_train2_diffuse.dds',atl2)
M=[('diesel','tfrkphn_train_diesel'),('coach','tfrkphn_train_coach'),('cargo','tfrkphn_train_cargo'),('ktx_power','tfrkphn_train_ktx_power'),('ktx_car','tfrkphn_train_ktx_car')]
g='# [안내] 지도 위 보급 열차 모델 (디젤 기관차, 무궁화호 객차, 컨테이너 화차, KTX). tools/trainfx/install.py 가 만든다.\nobjectTypes = {\n'
for k,n in M:
    print(n,write_mesh(D+n+'.mesh',n+'_shape',V[k],'tfrkphn_train_diffuse.dds'))
    g+='\tpdxmesh = {\n\t\tname = "%s_mesh"\n\t\tfile = "gfx/models/supply/trains/%s.mesh"\n\t\tmeshsettings = {\n\t\t\tname = "%s_shape"\n\t\t\tindex = 0\n\t\t\ttexture_diffuse = "tfrkphn_train_diffuse.dds"\n\t\t\ttexture_normal = "nonormal.dds"\n\t\t\ttexture_specular = "noproperties.dds"\n\t\t\tshader = "PdxMeshTrain"\n\t\t}\n\t\tscale = 0.5\n\t}\n'%(n,n,n)
print('e8200',write_mesh(D+'tfrkphn_train_e8200.mesh','tfrkphn_train_e8200_shape',E8,'tfrkphn_train2_diffuse.dds'))
g+='\tpdxmesh = {\n\t\tname = "tfrkphn_train_e8200_mesh"\n\t\tfile = "gfx/models/supply/trains/tfrkphn_train_e8200.mesh"\n\t\tmeshsettings = {\n\t\t\tname = "tfrkphn_train_e8200_shape"\n\t\t\tindex = 0\n\t\t\ttexture_diffuse = "tfrkphn_train2_diffuse.dds"\n\t\t\ttexture_normal = "nonormal.dds"\n\t\t\ttexture_specular = "noproperties.dds"\n\t\t\tshader = "PdxMeshTrain"\n\t\t}\n\t\tscale = 0.5\n\t}\n'
write_mix_mesh(D+'tfrkphn_train_loco_mix.mesh','tfrkphn_train_loco_mix_shape',[(V['diesel'],'tfrkphn_train_diffuse.dds',1),(E8,'tfrkphn_train2_diffuse.dds',2)])
write_pose_anim(D+'tfrkphn_train_show_a.anim','a'); write_pose_anim(D+'tfrkphn_train_show_b.anim','b')
g+='\tpdxmesh = {\n\t\tname = "tfrkphn_train_loco_mix_mesh"\n\t\tfile = "gfx/models/supply/trains/tfrkphn_train_loco_mix.mesh"\n\t\tanimation = { id = "show_a" type = "tfrkphn_train_show_a" }\n\t\tanimation = { id = "show_b" type = "tfrkphn_train_show_b" }\n'
for i,t in ((0,'tfrkphn_train_diffuse.dds'),(1,'tfrkphn_train2_diffuse.dds')):
    g+='\t\tmeshsettings = {\n\t\t\tname = "tfrkphn_train_loco_mix_shape"\n\t\t\tindex = %d\n\t\t\ttexture_diffuse = "%s"\n\t\t\ttexture_normal = "nonormal.dds"\n\t\t\ttexture_specular = "noproperties.dds"\n\t\t\tshader = "PdxMeshTrain"\n\t\t}\n'%(i,t)
g+='\t\tscale = 0.5\n\t}\n'
g+='}\n'
open(D+'TFRKPHN_trains.gfx','w',encoding='utf-8',newline='\r\n').write(g)
# 원본과 같은 경로의 엔티티 파일을 덮어쓴다 (엔티티 이름은 게임이 직접 찾는 이름이라 그대로 둔다)
LOCO_MIX="""# [안내] TFRKPHN: 지도 위 기관차. 7500호대 디젤과 8200호대 전기 기관차를 한 모델에 함께 넣고, 동작이 뽑힐 때 확률로 하나만 보이게 한다 (시험).
animation = {
	name = "european_train_locomotive_01_idle"
	file = "european_train_locomotive_01_idle.anim"
}

animation = {
	name = "european_train_locomotive_01_moving"
	file = "european_train_locomotive_01_moving.anim"
}

animation = {
	name = "tfrkphn_train_show_a"
	file = "tfrkphn_train_show_a.anim"
}

animation = {
	name = "tfrkphn_train_show_b"
	file = "tfrkphn_train_show_b.anim"
}

entity = {
	name = "european_train_locomotive_01_entity"
	pdxmesh = "tfrkphn_train_loco_mix_mesh"

	default_state = "idle"
	state = { name = "idle"   animation = "show_a" animation_blend_time = 0.0 looping = yes chance = 1 }
	state = { name = "idle"   animation = "show_b" animation_blend_time = 0.0 looping = yes chance = 1 }
	state = { name = "moving" animation = "show_a" animation_blend_time = 0.0 looping = yes chance = 1 }
	state = { name = "moving" animation = "show_b" animation_blend_time = 0.0 looping = yes chance = 1 }
}
"""
LOCO_ONE="""# [안내] TFRKPHN: 지도 위 기관차를 7500호대 디젤 기관차 모델로 바꾼다.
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
"""
open(D+'european_train_locomotive_01.asset','w',encoding='utf-8',newline='\r\n').write(LOCO_MIX if MIX else LOCO_ONE)
open(D+'european_train_passenger_waggon_01.asset','w',encoding='utf-8',newline='\r\n').write('# [안내] TFRKPHN: 객차를 무궁화호 객차 모델로 바꾼다.\nentity = {\n\tname = "european_train_passenger_waggon_01_entity"\n\tpdxmesh = "tfrkphn_train_coach_mesh"\n}\n')
open(D+'european_train_cargowaggon_01.asset','w',encoding='utf-8',newline='\r\n').write('# [안내] TFRKPHN: 화차를 컨테이너 화차 모델로 바꾼다.\nentity = {\n\tname = "european_train_cargowaggon_01_entity"\n\tpdxmesh = "tfrkphn_train_cargo_mesh"\n}\n')
