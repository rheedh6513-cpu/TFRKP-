"""Generate only the Babel landmark's map records, entities and game scripts."""
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
STAGES=['국가 연산망','공공 데이터 개방','한국어 기반 모델','연구 자동화','초지능','깨어남']

def save(path,text,bom=False):
    (ROOT/path).write_bytes(text.replace('\n','\r\n').encode('utf-8-sig' if bom else 'utf-8'))

def register():
    gfx='objectTypes = {\n'
    entities=''
    buildings='buildings = {\n'
    icons='spriteTypes = {\n'
    loc='l_korean:\n'
    for i,label in enumerate(STAGES,1):
        key=f'tfrkphn_babel_{i}'
        gfx+=f'''	pdxmesh = {{
		name = "{key}_mesh"
		file = "gfx/models/buildings/landmarks/TFRKPHN/{key}.mesh"
		meshsettings = {{
			name = "{key}Shape"
			index = 0
			texture_diffuse = "tfrkphn_lm_atlas_diffuse.dds"
			texture_normal = "tfrkphn_lm_atlas_normal.dds"
			texture_specular = "tfrkphn_lm_atlas_specular.dds"
			shader = "PdxMeshAdvancedSnow"
		}}
	}}
'''
        for suffix in ('','_destroyed'):
            entities+=f'''entity = {{
	name = "building_landmark_{key}{suffix}"
	pdxmesh = "{key}_mesh"
	default_state = "idle"
	state = {{ name = "idle" animation_blend_time = 0.3 looping = no }}
	scale = 0.16
}}
'''
        buildings+=f'''	landmark_{key} = {{
		show_on_map = 1
		base_cost = 20000
		damage_factor = 0
		icon_frame = 22
		value = 0
		is_buildable = no
		disable_grow_animation = yes
		spawn_point = dam_spawn
		only_display_if_exists = yes
		special_icon = GFX_{key}_icon_small
		level_cap = {{ province_max = 1 }}
		always_shown = yes
		drawn_at_distance = no
	}}
'''
        for suffix in ('','_small'):
            name=f'{key}_icon{suffix}'
            icons+=f'	spriteType = {{ name = "GFX_{name}" texturefile = "gfx/interface/buildings/TFRKPHN/{name}.png" noOfFrames = 2 }}\n'
        for suffix in ('','_plural'):
            loc+=f' landmark_{key}{suffix}:0 "바벨탑 {i}단계 - {label}"\n'
        loc+=f' landmark_{key}_desc:0 "대전 국가 초지능 연구소의 바벨탑입니다. 현재 연구 단계는 {label}입니다."\n'
    save('gfx/entities/TFRKPHN_babel.gfx',gfx+'}\n')
    save('gfx/entities/TFRKPHN_babel.asset',entities)
    save('interface/TFRKPHN_babel_icons.gfx',icons+'}\n')
    save('common/buildings/TFRKPHN_babel_buildings.txt',buildings+'}\n')
    save('localisation/korean/TFRKPHN_babel_map_l_korean.yml',loc,True)

def place():
    # Mirror the 8 province anchors in state 525. Only 11977 receives a tower.
    # The mesh is offset relative to Hanbit, so the anchor stays inside the same province.
    file=ROOT/'map/buildings.txt'
    original=file.read_bytes()
    anchors=[row for row in original.splitlines(keepends=True) if row.startswith(b'525;landmark_spawn;')]
    assert len(anchors)==8
    slots=[r.replace(b'landmark_spawn',b'dam_spawn') for r in anchors]
    present=[r for r in original.splitlines(keepends=True) if r.startswith(b'525;dam_spawn;')]
    if present:
        assert present==slots, 'Unexpected existing dam anchor in state 525'
        return
    file.write_bytes(original.replace(anchors[-1],anchors[-1]+b''.join(slots)))

def sync():
    # Check the highest finished stage. This also covers 7991 and existing saves.
    action='''on_actions = {
	on_daily_KOR = {
		effect = {
			if = {
				limit = {
					has_country_flag = TFRKPHN_ahn_babel_s1
					owns_state = 525
					controls_state = 525
				}
'''
    def test(i):
        return f'any_province_building_level = {{ province = {{ id = 11977 }} building = landmark_tfrkphn_babel_{i} level > 0 }}'
    for i in range(6,0,-1):
        keyword='if' if i==6 else 'else_if'
        action+=f'''				{keyword} = {{
					limit = {{ has_country_flag = TFRKPHN_ahn_babel_s{i} }}
					525 = {{
						if = {{
							limit = {{ NOT = {{ {test(i)} }} }}
							TFRKPHN_babel_replace_{i} = yes
						}}
					}}
				}}
'''
    save('common/on_actions/TFRKPHN_babel_map_on_actions.txt',action+'			}\n		}\n	}\n}\n')
    effect='# State 525. Remove the former stage only from Daejeon.\nTFRKPHN_babel_clear = {\n'
    for i in range(1,7):
        effect+=f'''	if = {{
		limit = {{ {test(i)} }}
		remove_building = {{ type = landmark_tfrkphn_babel_{i} level = 1 province = 11977 }}
	}}
'''
    effect+='}\n'
    # One effect per stage: HOI4 scripted effects take no arguments.
    for i in range(1,7):
        effect+=f'''TFRKPHN_babel_replace_{i} = {{
	TFRKPHN_babel_clear = yes
	add_building_construction = {{ type = landmark_tfrkphn_babel_{i} level = 1 province = 11977 instant_build = yes }}
}}
'''
    save('common/scripted_effects/TFRKPHN_babel_map_effects.txt',effect)

if __name__=='__main__':
    place()
    register()
    sync()
