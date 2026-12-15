# [안내] 김진태 줄기 「강원 특구」(cho_q3)와 「반도체 공장」(cho_q5)을 강원도(주 871)에 묶는다 (2026-12-15, 사용자 "공장 부지, 반도체 연계").
import re
W='/home/claude/work/'
DM=W+'common/dynamic_modifiers/TFRKPHN_gangwon_zone_dynamic_modifiers.txt'
open(DM,'w',encoding='utf-8',newline='\n').write('''# [안내] 강원 특구 (tools/gangwon_zone)
TFRKPHN_gangwon_zone = {
	icon = GFX_modifiers_TFRKPHN_gangwon
	enable = { is_controlled_by = KOR }
	remove_trigger = { NOT = { is_owned_by = KOR } }
	local_building_slots = 2
	state_production_speed_buildings_factor = 0.2
}
''')
open(W+'localisation/korean/TFRKPHN_gangwon_zone_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write('''l_korean:
 # [안내] 강원 특구 (tools/gangwon_zone)
 TFRKPHN_gangwon_zone:0 "강원 특구"
 TFRKPHN_gangwon_zone_tt:0 "§Y강원§!에 §Y강원 특구§!가 생깁니다: 건설 슬롯 §G+2§!, 건설 속도 §G+20%§!.\\n§Y강원§!에 민간 공장 §G1개§!가 바로 들어섭니다."
 TFRKPHN_gangwon_semi_tt:0 "§Y원주(강원)§!에 반도체 공장이 들어섭니다: 민간 공장 §G1개§!.\\n§Y강원 특구§!가 있으면 전자 기술 연구에 §G100%§! 보너스를 두 번 받습니다."
''')
p=W+'common/national_focus/TFRKPHN_cho_focus.txt'; s=open(p,encoding='utf-8').read()
OLD='''			random_owned_controlled_state = {
				limit = { is_core_of = ROOT free_building_slots = { building = industrial_complex size > 0 include_locked = yes } }
				add_building_construction = { type = industrial_complex level = 1 instant_build = yes }
			}'''
def blk(fid):
    m=re.search(r'\n\t\tid = TFRKPHN_cho_'+fid+r'\s*\n',s); e=s.find('\n\tfocus',m.end()); return m.end(),e
for fid,new in [('q3','''			custom_effect_tooltip = TFRKPHN_gangwon_zone_tt	# 강원 특구 (tools/gangwon_zone)
			hidden_effect = { 871 = { if = { limit = { is_owned_by = KOR } add_dynamic_modifier = { modifier = TFRKPHN_gangwon_zone } add_extra_state_shared_building_slots = 1 add_building_construction = { type = industrial_complex level = 1 instant_build = yes } } } }'''),
('q5','''			custom_effect_tooltip = TFRKPHN_gangwon_semi_tt	# 반도체 공장 원주 (tools/gangwon_zone)
			hidden_effect = { 871 = { if = { limit = { is_owned_by = KOR } add_extra_state_shared_building_slots = 1 add_building_construction = { type = industrial_complex level = 1 instant_build = yes } } } }
			if = { limit = { 871 = { has_dynamic_modifier = { modifier = TFRKPHN_gangwon_zone } } } add_tech_bonus = { name = TFRKPHN_cho_q5 bonus = 1 uses = 2 category = electronics } }''')]:
    a,e=blk(fid); b=s[a:e]
    if 'gangwon' in b: continue
    assert OLD in b,fid
    s=s[:a]+b.replace(OLD,new)+s[e:]
open(p,'w',encoding='utf-8',newline='').write(s)
print('ok')
