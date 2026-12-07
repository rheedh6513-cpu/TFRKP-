# 이정현 트리에 북진과 통일 가지를 붙인다 (사용자 2026-12-07 10시 34분 "대아대전이니 이후 북진하고 통일하는거까지", 답 "이정현 트리에").
# 내전 뒤(위원회가 무너지고 이정현 이야기 7337 로 이정현 트리가 걸린 뒤) 대아대전 속에서 북한과 싸워 통일한다.
# 기존 13칸(임시) 오른쪽 x 10~16 에 일곱 중점. 「통일」은 북한이 사라져야 찍힌다 (북한이 이미 없으면 바로 찍힌다).
# 사건 7540~7543. 실존 인물에게 지어낸 범죄를 씌우지 않는다. 북쪽 지도부는 이름을 쓰지 않는다. 다시 돌려도 된다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def W(p, s, enc='utf-8'): open(R + p, 'w', encoding=enc, newline='\n').write(s)
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 이정현 트리의 북진과 통일 가지. tools/ljh_north/build.py 가 만든다.\n'

N = [
 ('n0', 13, 0, [], 'GFX_goal_generic_major_war', '북진 명령',
  '서울은 되찾았지만 전쟁은 끝나지 않았습니다. 대아대전 속에서 휴전선 너머의 북쪽 군대가 아직 남쪽을 노리고 있습니다. 이번에는 휴전선에서 멈추지 않습니다.',
  'add_war_support = 0.05 country_event = { id = tfrkphn.7540 days = 1 }', '', ''),
 ('n1', 11, 1, ['n0'], 'GFX_goal_generic_army_tanks', '판문점을 넘어',
  '전방 군단이 비무장지대를 넘습니다. 칠십 년 넘게 아무도 건너지 않았던 선입니다.',
  'add_timed_idea = { idea = TFRKPHN_ljh_north_push days = 180 }', '', ''),
 ('n2', 15, 1, ['n0'], 'GFX_goal_generic_amphibious_assault', '동해와 서해의 상륙',
  'PDTO 함대의 엄호 아래 원산과 남포 앞바다로 상륙 부대가 들어갑니다. 북쪽 군대는 앞과 뒤에서 동시에 싸워야 합니다.',
  'army_experience = 25 add_timed_idea = { idea = TFRKPHN_ljh_north_sea days = 180 }', '', ''),
 ('n3', 13, 2, ['n1', 'n2'], 'GFX_goal_generic_attack_soviet', '평양으로',
  '두 갈래의 부대가 평양을 향해 모입니다.',
  'add_war_support = 0.05 country_event = { id = tfrkphn.7541 days = 1 }', '', ''),
 ('n4', 11, 3, ['n3'], 'GFX_goal_generic_police_action', '점령지 군정',
  '되찾은 북쪽 땅에 임시 군정을 펴고, 식량과 의약품을 먼저 들여보냅니다. 총보다 쌀이 먼저 닿아야 사람들이 문을 엽니다.',
  'add_ideas = TFRKPHN_ljh_north_admin', '', ''),
 ('n5', 15, 3, ['n3'], 'GFX_goal_generic_national_unity', '북쪽의 이웃들',
  '피난길에 오른 북쪽 주민들이 남쪽 군의 진지 앞에 줄을 섭니다. 그들을 어떻게 맞을지가 이 전쟁의 끝을 정합니다.',
  'add_stability = -0.02 add_manpower = 20000 country_event = { id = tfrkphn.7542 days = 1 }', '', ''),
 ('n6', 13, 4, ['n4', 'n5'], 'GFX_goal_generic_political_rally', '통일',
  '압록강과 두만강까지 태극기가 올라갔습니다. 북쪽 정권은 사라졌습니다. 반도는 다시 하나가 되었습니다.',
  'every_state = { limit = { is_core_of = PRK } add_core_of = KOR } set_global_flag = TFRKPHN_ljh_unified add_stability = 0.05 add_political_power = 100 country_event = { id = tfrkphn.7543 days = 1 }',
  '북쪽의 모든 주가 우리 §Y중심지§!가 됩니다.\n안정도 §G+5%§!\n정치력 §G+100§!',
  'available = { NOT = { country_exists = PRK } }'),
]
IDEA = {
 'TFRKPHN_ljh_north_push': ('북진', '부대가 휴전선을 넘었습니다.', 'army_attack_factor = 0.1 army_speed_factor = 0.1'),
 'TFRKPHN_ljh_north_sea': ('두 바다의 상륙', '동해와 서해로 들어간 부대가 북쪽 군대의 뒤를 칩니다.', 'army_morale_factor = 0.1 naval_invasion_capacity = 2'),
 'TFRKPHN_ljh_north_admin': ('점령지 군정', '총보다 쌀이 먼저 닿습니다.', 'compliance_growth = 0.1 resistance_growth = -0.2'),
}

def ftxt():
    o = ['\t# ── 북진과 통일 (tools/ljh_north/build.py 가 넣는다) ──']
    for fid, x, y, pre, icon, name, desc, eff, tt, av in N:
        o += ['\tfocus = {', f'\t\tid = TFRKPHN_ljh_{fid}', f'\t\ticon = {icon}', f'\t\tx = {x}', f'\t\ty = {y}', '\t\tcost = 2']
        o += [f'\t\tprerequisite = {{ focus = TFRKPHN_ljh_{p} }}' for p in pre]
        if av: o.append(f'\t\t{av}')
        o.append('\t\tai_will_do = { factor = 3 }')
        o.append(f'\t\tcompletion_reward = {{ custom_effect_tooltip = TFRKPHN_ljh_{fid}_tt hidden_effect = {{ {eff} }} }}' if tt else f'\t\tcompletion_reward = {{ {eff} }}')
        o.append('\t}')
    o.append('\t# ── 북진과 통일 끝 ──')
    return '\n'.join(o) + '\n'

fp = R + 'common/national_focus/TFRKPHN_ljh_focus.txt'
raw = open(fp, encoding='utf-8-sig', newline='').read(); nl = '\r\n' if '\r\n' in raw else '\n'
s = raw.replace('\r\n', '\n')
s = re.sub(r'\t# ── 북진과 통일 \(tools.*?\t# ── 북진과 통일 끝 ──\n', '', s, flags=re.S).rstrip()
assert s.endswith('}')
s = s[:-1].rstrip('\n') + '\n' + ftxt() + '}\n'
open(fp, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))

W('common/ideas/TFRKPHN_ljh_north_ideas.txt', HDR + 'ideas = {\n\tcountry = {\n' + ''.join(
  f'\t\t{k} = {{\n\t\t\tpicture = generic_manpower_bonus\n\t\t\tallowed = {{ always = no }}\n\t\t\tremoval_cost = -1\n\t\t\tmodifier = {{ {m} }}\n\t\t}}\n' for k, (n, d, m) in IDEA.items()) + '\t}\n}\n')

EV = {
 7540: ('휴전선 앞에서', 'GFX_TFRKPHN_rok_armed_forces',
  "철원 북쪽의 관측소에서는 비무장지대 너머가 맑게 보였다. 철책 건너편 언덕의 초소들은 비어 있지 않았다. 북쪽 군대는 대아대전이 터진 날부터 그 언덕에 들어앉아 있었다.\n\n"
  "이정현은 상황실의 지도 앞에서 오래 서 있었다. 그는 군인이 아니었다. 지도 위의 화살표가 무엇을 뜻하는지는 참모들이 설명해야 했다. 다만 그 화살표가 휴전선에서 멈추면 이 전쟁이 끝나지 않는다는 것은 설명을 듣지 않아도 알았다. 북쪽 군대는 내전 동안 두 번 휴전선을 넘어왔다.\n\n"
  "그는 명령서에 서명했다. 펜을 내려놓고 참모총장에게 한 가지만 물었다. 이번에는 어디서 멈추느냐고. 참모총장은 강 이름을 둘 댔다.",
  '이번에는 휴전선에서 멈추지 않는다.'),
 7541: ('대동강', 'GFX_TFRKPHN_army_after',
  "선두 부대가 대동강 남쪽 둑에 닿은 것은 새벽이었다. 강 건너 평양에는 불이 꺼져 있었다. 다리 셋 가운데 둘은 이미 끊겨 있었고, 남은 하나 위로는 피난민들이 남쪽으로 건너오고 있었다.\n\n"
  "중대장은 부대를 멈추고 다리 앞을 비우라고 했다. 피난민들은 군인들 사이를 말없이 지나갔다. 보따리를 진 노인과 아이의 손을 잡은 여자, 군복 상의만 걸친 젊은 남자도 있었다. 그 남자는 중대장과 눈이 마주치자 고개를 숙이고 걸음을 빨리했다.\n\n"
  "마지막 피난민이 지나가자 중대장은 무전기를 들었다. 강 건너는 조용했다. 그 조용함이 무엇을 뜻하는지는 아무도 몰랐다.",
  '강을 건넌다.'),
 7542: ('북쪽의 이웃들', 'GFX_TFRKPHN_angry_rally',
  "개성 외곽의 학교 운동장에 천막이 줄지어 섰다. 북쪽에서 내려온 사람들은 이름과 나이와 고향을 적고 담요 한 장과 쌀 한 봉지를 받았다. 적는 일을 맡은 것은 남쪽의 교사들이었다. 교사들은 이름 옆에 출신 성분을 적는 칸이 있느냐고 묻는 사람들에게 그런 칸은 없다고 답했다.\n\n"
  "그날 저녁 천막 사이에서 한 노인이 남쪽 병사에게 담배를 청했다. 병사는 담배를 건넸다. 노인은 불을 붙이고 한참 연기를 내뿜다가 물었다. 이제 어떻게 되는 거냐고. 병사는 대답하지 못했다. 그도 몰랐다.\n\n"
  "천막의 수는 일주일 만에 두 배가 되었다.",
  '그들을 맞는다.'),
 7543: ('하나의 지도', 'GFX_TFRKPHN_rok_armed_forces',
  "신의주의 압록강 둑에 태극기가 꽂힌 사진은 그날 저녁 모든 신문의 1면에 실렸다. 사진 속 병사들은 웃지 않았다. 대부분 너무 지쳐 있었다.\n\n"
  "이정현은 그날 밤 대국민 담화를 하지 않았다. 대신 비서실에 지도 한 장을 가져오라고 했다. 휴전선이 그려지지 않은 한반도 지도였다. 그런 지도는 국토지리정보원 창고에 한 장도 없었다. 결국 학교 사회과 부도에서 한 장을 오려 왔다.\n\n"
  "그는 그 지도를 집무실 벽에 붙였다. 다음 날 아침 출근한 비서관이 그 앞에서 한참 서 있었다. 이정현이 무엇을 보느냐고 묻자, 비서관은 선이 없어서 어디를 봐야 할지 모르겠다고 했다.\n\n"
  "이정현은 그게 맞다고 했다. 이제부터 어디를 봐야 할지 정하는 게 우리 일이라고 했다.",
  '선이 없는 지도.'),
}
out = ['add_namespace = tfrkphn']
for i, (t, pic, d, a) in EV.items():
    out.append(f'country_event = {{\n\tid = tfrkphn.{i}\n\ttitle = tfrkphn.{i}.t\n\tdesc = tfrkphn.{i}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {{ name = tfrkphn.{i}.a }}\n}}')
W('events/TFRKPHN_ljh_north_events.txt', HDR + '\n'.join(out) + '\n')

L = ['l_korean:', ' # [안내] 이정현 트리의 북진과 통일. tools/ljh_north/build.py 가 만든다. 글은 Claude가 씀.']
for fid, x, y, pre, icon, name, desc, eff, tt, av in N:
    L += [f' TFRKPHN_ljh_{fid}:0 "{name}"', f' TFRKPHN_ljh_{fid}_desc:0 "{esc(desc)}"']
    if tt: L.append(f' TFRKPHN_ljh_{fid}_tt:0 "{esc(tt)}"')
for k, (n, d, m) in IDEA.items():
    L += [f' {k}:0 "{n}"', f' {k}_desc:0 "{d}"']
for i, (t, pic, d, a) in EV.items():
    L += [f' tfrkphn.{i}.t:0 "{t}"', f' tfrkphn.{i}.d:0 "{esc(d)}"', f' tfrkphn.{i}.a:0 "{a}"']
txt = '\n'.join(L) + '\n'
bad = {c for c in txt if not (('\uac00' <= c <= '\ud7a3') or ord(c) < 128 or c in '§')}
assert not bad, bad
W('localisation/korean/TFRKPHN_ljh_north_l_korean.yml', txt, 'utf-8-sig')
print('ok', len(N), len(EV))
