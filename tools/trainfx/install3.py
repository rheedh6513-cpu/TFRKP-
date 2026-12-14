# 부산항 컨테이너 부두를 랜드마크 건물로 넣는다. 피해를 입으면 원본 항구처럼 모델은 그대로 두고 연기만 피운다.
# 부산(1409)은 칸이 하나(4056)이고 landmark_spawn 은 부산타워가 쓰므로, 부산에 없는 dam_spawn 자리를 빌려 쓴다.
# 원본 항구 모델은 그대로 두고, 새 부두는 그 옆 바닷가에 선다.
import sys,re,os; sys.path.insert(0,'/home/claude/trainfx')
from build3 import *
W='/home/claude/work/'; D=W+'gfx/models/buildings/landmarks/TFRKPHN/'
dif,nrm,spc=weather(A,seed=9); PORT.atl=dif
write_dds(D+'tfrkphn_port_diffuse.dds',dif); write_dds(D+'tfrkphn_port_normal.dds',nrm); write_dds(D+'tfrkphn_port_specular.dds',spc)
print(write_mesh(D+'tfrkphn_busan_port.mesh','tfrkphn_busan_portShape',PORT,'tfrkphn_port_diffuse.dds'),write_mesh(D+'tfrkphn_busan_port_destroyed.mesh','tfrkphn_busan_port_destroyedShape',WRECK,'tfrkphn_port_diffuse.dds'))
def wr(p,t,bom=False,nl='\r\n'): open(W+p,'w',encoding='utf-8-sig' if bom else 'utf-8',newline=nl).write(t)
wr('gfx/entities/TFRKPHN_deco.gfx','''# [안내] 부산항 컨테이너 부두 모델. tools/trainfx/install3.py 가 만든다.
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
	pdxmesh = {
		name = "tfrkphn_busan_port_destroyed_mesh"
		file = "gfx/models/buildings/landmarks/TFRKPHN/tfrkphn_busan_port_destroyed.mesh"
		meshsettings = {
			name = "tfrkphn_busan_port_destroyedShape"
			index = 0
			texture_diffuse = "tfrkphn_port_diffuse.dds"
			texture_normal = "tfrkphn_port_normal.dds"
			texture_specular = "tfrkphn_port_specular.dds"
			shader = "PdxMeshAdvancedSnow"
		}
	}
}
''')
LOC=[('damage_locator_01','-15.5 9.0 -10.0'),('damage_locator_02','0.5 9.0 -10.0'),('damage_locator_03','-8.0 3.0 0.0'),('damage_locator_04','8.0 5.0 -15.0'),('damage_locator_05','17.0 4.0 5.0')]
locs=''.join('\tlocator = { name = "%s" position = { %s } }\n'%l for l in LOC)
ev=''.join('\t\tevent = { time = 0.1 node = "%s" particle = "building_damaged_particle" keep_particle = yes }\n'%l[0] for l in LOC)
wr('gfx/entities/TFRKPHN_deco.asset','''# [안내] 부산항 컨테이너 부두 (랜드마크 건물). 피해를 입으면 부서진 모형으로 바뀌고 다섯 군데에서 연기가 난다.
entity = {
	name = "building_landmark_tfrkphn_busan_port"
	pdxmesh = "tfrkphn_busan_port_mesh"
	default_state = "idle"
	state = { name = "idle" animation_blend_time = 0.3 looping = no }
	scale = 0.08
}
entity = {
	name = "building_landmark_tfrkphn_busan_port_destroyed"
	pdxmesh = "tfrkphn_busan_port_destroyed_mesh"
'''+locs+'''	default_state = "idle"
	state = { name = "idle" animation_blend_time = 0.3 looping = no
'''+ev+'''	}
	state = { name = "destroy" animation_blend_time = 0.0 looping = no
		event = { time = 0 particle = "building_explode_effect" keep_particle = yes }
'''+ev+'''	}
	scale = 0.08
}
''')
wr('common/buildings/TFRKPHN_port_buildings.txt','''# [안내] 부산항 컨테이너 부두. 랜드마크와 같은 꼴이지만 자리는 dam_spawn 을 빌린다 (부산은 칸이 하나라 landmark_spawn 을 부산타워가 쓴다).
buildings = {
	landmark_tfrkphn_busan_port = {
		show_on_map = 1
		base_cost = 20000
		damage_factor = 1
		icon_frame = 22
		value = 5
		is_buildable = no
		disable_grow_animation = yes
		spawn_point = dam_spawn
		repair_speed_factor = 0.15
		only_display_if_exists = yes
		special_icon = GFX_tfrkphn_busan_port_icon_small
		level_cap = {
			province_max = 1
		}
		always_shown = yes
		drawn_at_distance = no
		show_modifier = yes
		country_modifiers = {
			enable_for_controllers = { KOR }
			modifiers = {
				consumer_goods_factor = -0.01
				industrial_capacity_dockyard = 0.03
			}
		}
	}
}
''',nl='\n')
wr('localisation/korean/TFRKPHN_port_l_korean.yml','''l_korean:
 # [안내] 부산항 컨테이너 부두 이름과 설명.
 landmark_tfrkphn_busan_port:0 "부산항 컨테이너 부두"
 landmark_tfrkphn_busan_port_plural:0 "부산항 컨테이너 부두"
 landmark_tfrkphn_busan_port_desc:0 "나라의 수출입 화물 대부분이 드나드는 컨테이너 부두입니다. 안벽 크레인이 밤낮으로 배에서 컨테이너를 내리고 싣습니다."
''',bom=True,nl='\n')
# 아이콘 (작은 것 30x30 두 칸, 큰 것 80x80 두 칸: 멀쩡한 모습과 피해 입은 모습)
render([(PORT,np.zeros(3))],dif,'/tmp/port_icon.png',W=640,H=640,az=215,el=34,bg=(40,60,70)); WRECK.atl=dif; render([(WRECK,np.zeros(3))],dif,'/tmp/port_icon2.png',W=640,H=640,az=215,el=34,bg=(40,60,70))
ic=Image.open('/tmp/port_icon.png').convert('RGBA'); w2=Image.open('/tmp/port_icon2.png').convert('RGBA'); dm=Image.blend(w2,w2.convert('L').convert('RGBA'),0.5).point(lambda v:int(v*0.75))
os.makedirs(W+'gfx/interface/buildings/TFRKPHN',exist_ok=True)
for nm,s in (('tfrkphn_busan_port_icon_small',30),('tfrkphn_busan_port_icon',80)):
    c=Image.new('RGBA',(s*2,s)); c.paste(ic.resize((s,s),Image.LANCZOS),(0,0)); c.paste(dm.resize((s,s),Image.LANCZOS),(s,0)); c.save(W+'gfx/interface/buildings/TFRKPHN/%s.png'%nm)
wr('interface/TFRKPHN_port_icons.gfx','''spriteTypes = {
	spriteType = { name = "GFX_tfrkphn_busan_port_icon_small" texturefile = "gfx/interface/buildings/TFRKPHN/tfrkphn_busan_port_icon_small.png" noOfFrames = 2 }
	spriteType = { name = "GFX_tfrkphn_busan_port_icon" texturefile = "gfx/interface/buildings/TFRKPHN/tfrkphn_busan_port_icon.png" noOfFrames = 2 }
}
''')
# 지도 장식물로 넣었던 덩이는 지운다
p=W+'map/ambient_object.txt'; s=open(p,encoding='utf-8',newline='').read()
s=re.sub(r'type=\{\r\n\ttype="tfrkphn_busan_port_deco_entity".*?\r\n\}\r\n','',s,flags=re.S); open(p,'w',encoding='utf-8',newline='').write(s)
# 지도 좌표: 원본 항구 모델은 땅 밑으로, 새 부두는 dam_spawn 자리에
p=W+'map/buildings.txt'; s=open(p,encoding='utf-8',newline='').read()
s=s.replace('1409;naval_base_spawn;4823.00;3.50;1236.00;1.11;7932','1409;naval_base_spawn;4823.00;9.50;1236.00;1.11;7932')   # 숨기기는 그만둠 (땅 밑에 있는 것이 어색하다는 사용자 판단 2026-12-14)
s=s.replace('1409;dam_spawn;4823.00;9.50;1236.00;1.11;0\r\n','')
row='1409;dam_spawn;4824.60;9.50;1234.80;1.11;0\r\n'; anchor='1409;landmark_spawn;4821.50;9.80;1236.50;0.00;0\r\n'   # 원본 항구와 겹치지 않게 남동쪽 바닷가로
'1409;landmark_spawn;4821.50;9.80;1236.50;0.00;0\r\n'
if row not in s: assert anchor in s; s=s.replace(anchor,anchor+row)
open(p,'w',encoding='utf-8',newline='').write(s)
# 주 역사: 부산 칸에 건물 배치
p=W+'history/states/1409-Busan.txt'; s=open(p,encoding='utf-8',newline='').read()
if 'landmark_tfrkphn_busan_port' not in s:
    a='4056 = { naval_base = 6 landmark_tfrkphn_busan_tower = 1 }'; assert a in s; s=s.replace(a,'4056 = { naval_base = 6 landmark_tfrkphn_busan_tower = 1 landmark_tfrkphn_busan_port = 1 }')
    open(p,'w',encoding='utf-8',newline='').write(s)
