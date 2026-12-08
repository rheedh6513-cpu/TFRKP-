# 심상정 루트: 중점과 개혁 「페미니즘 정부」 (사용자 2026-12-08 19시 39분).
#  중점 이름과 설명, 중점 효과, 결정 여덟의 이름과 효과와 조건, 사건 「강남역에 서서」의 제목과 본문과 선택지는 사용자 원안 [사람이 씀].
#  사건 「페미니즘 대통령이 되겠습니다」의 본문과 선택지, 결정 설명, 탭 설명은 Claude가 쓴 글 (사용자 원안은 제목만).
#  정의로운 전환(tools/sim_jt)과 같은 틀: 중점이 탭을 열고, 「여성이 당당한 나라」까지 마치면 개혁이 통과해 바위가 한 칸 오른다.
#  그림: 사용자가 준 화면 두 장 (방송사 표시와 자막은 잘라 냄), 이벤트 필터는 tools/event_filter.py 로 얹는다. 다시 돌려도 된다.
import os, re, subprocess
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
HDR = '# [안내] 심상정 정부 페미니즘 정부. tools/sim_fem/build.py 가 만든다.\n'
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')

INC = 'set_temp_variable = {{ income_var_temp = {v} }} add_income_with_inflation = yes'
PEO = 'add_to_variable = {{ TFRKPHN_sim_people = {v} }}'
SEAT = 'custom_trigger_tooltip = { tooltip = TFRKPHN_sim_def_need_seats_tt check_variable = { TFRKPHN_sim_seats > 150.5 } }'
# (키, 이름, 정치력, 조건, 효과, 툴팁, 설명)
T = [
 ('fem_1', '비동의강간죄 도입', 50, SEAT, PEO.format(v=3) + ' add_stability = 0.025',
  '민중 지지도 §G+3§!\n안정도 §G+2.5%§!',
  '폭행이나 협박이 있었는지가 아니라 동의가 있었는지를 강간죄의 기준으로 삼습니다.'),
 ('fem_2', '성평등부 설립', 50, '', PEO.format(v=2) + ' ' + INC.format(v=-10),
  '민중 지지도 §G+2§!\n유동성 §R-10§!',
  '여성가족부를 성평등부로 넓혀, 부처마다 흩어진 성평등 정책을 한곳에서 챙깁니다.'),
 ('fem_3', '낙태죄 대체입법', 50, SEAT, PEO.format(v=2),
  '민중 지지도 §G+2§!',
  '헌법불합치 결정 뒤 비어 있던 자리를 새 법으로 채웁니다. 처벌이 아니라 건강과 선택의 권리를 기준으로 삼습니다.'),
 ('fem_4', '미프진 허용', 50, '', PEO.format(v=2) + ' add_stability = 0.02',
  '민중 지지도 §G+2§!\n안정도 §G+2%§!',
  '먹는 임신중지약을 허가해 병원과 약국에서 안전하게 쓸 수 있게 합니다.'),
 ('fem_5', '공공 생리대 도입', 50, '', PEO.format(v=3) + ' ' + INC.format(v=-10),
  '민중 지지도 §G+3§!\n유동성 §R-10§!',
  '학교와 공공기관 화장실에 생리대를 둡니다. 돈이 없어 생리대를 사지 못하는 일이 없게 합니다.'),
 ('fem_6', '임금격차 해소', 50, '', 'add_stability = -0.05',
  '안정도 §R-5%§!',
  '기업마다 성별 임금을 공개하게 하고, 같은 일에 같은 임금을 주도록 법으로 정합니다.'),
 ('fem_7', '출산휴가 보장', 50, '', INC.format(v=-10) + ' ' + PEO.format(v=2.5),
  '유동성 §R-10§!\n민중 지지도 §G+2.5§!',
  '고용 형태와 상관없이 모든 일하는 사람이 출산휴가를 쓰게 하고, 그 동안의 소득을 나라가 받쳐 줍니다.'),
]
LAST = ('fem_8', '여성이 당당한 나라', 75,
  '사건 §Y강남역에 서서§!가 일어납니다.',
  '앞의 일곱 과제를 모두 마치면 고를 수 있습니다. 여성이 당당한 나라를 선언하고 개혁 §Y페미니즘 정부§!를 마무리합니다.')
N_ALL = len(T) + 1

FOCUS_NAME = '페미니즘 정부'
FOCUS_DESC = '심상정 정부는 구조화된 차별부터 유리천장,친밀한 관계에서 계속되는 범죄,여성혐오,임금격차,경력단절 등 우리사회에서 여성에 대한 모든 차별을 없애고 성평등의 가치를 실현할 것입니다.'

EV1_T = '페미니즘 대통령이 되겠습니다'
EV1_D = ('청와대 춘추관의 연단 위에 원고 한 장이 놓여 있었다. 대통령은 그것을 펼치지 않았다.\n\n'
 '대선 후보 시절 그는 전국을 돌며 공약을 발표하던 자리에서, 차별은 빼고 평등은 더하겠다고 말했다. 페미니스트 대통령이 되겠다는 약속을 확실하게 지키겠다는 말도 그 자리에서 나왔다. 그때 그 말을 받아 적던 기자들 가운데 몇은 오늘도 맨 앞줄에 앉아 있었다.\n\n'
 '대통령은 정부가 오늘부터 성평등 정책을 하나의 개혁으로 묶어 국회에 올린다고 밝혔다. 질문이 쏟아졌다. 야당은 나라가 전쟁 뒤를 수습하는 마당에 성별 갈등부터 키운다고 했고, 거리의 여성 단체들은 약속을 문서로 확인하기 전에는 박수를 아끼겠다고 했다.\n\n'
 '기자회견이 끝난 뒤 비서실은 그날 밤 청와대 게시판에 올라온 글을 세어 보고했다. 응원하는 글과 비난하는 글이 거의 같은 수였다.')
EV1_A = '약속을 지킬 차례다.'

EV2_T = '강남역에 서서'
EV2_D = ('2016년 이후 매년 그날이면 강남역을 찾는 지현은 1년만에 또다시 이곳을 찾았다.\n\n'
 '돌이켜보면 참 정신없는 나날을 보냈노라고 생각한다.\n\n'
 '2016년 강남역에서 여성혐오 범죄로 무고한 여성이 살해당한 이후 대한민국에서 페미니즘과 여성인권은 주요 담론으로 급부상했다.\n\n'
 '정치권,커뮤니티,뉴스,정치권은 물론\n그녀가 재학중이던 대학교 안까지도.\n\n'
 '대학에서 우연히 들은 강의 하나가 지현을 일깨웠다. \n\n'
 '그날 강남역 그곳에 있었더라면 자신이 아무리 조심했더라도, 옷차림을 신경써도,\n어두운 곳으로 다니지 않아도 여자라는 이유만으로 살해당할수 있었다.\n\n'
 '강의를 듣고나서야 지현은 본인이 여자였다는 사실을 깨달았다. \n여성운동에 몸담았고, 교내 동아리를 조직하고 집회나 대자보, 서명운동을 주도했다.\n\n'
 '이런 운동은 확실히 세상을 바꿨다.\n정치권에서는 여성정책을 속속들이 입법했고, 사회분위기도 성희롱과 성추행에 \n과거와 같이 관대하지 않았다. 미투 운동으로 \n제아무리 높으신 분이라도 한순간에 저 아래로 추락했다.\n\n'
 '대학을 졸업한 뒤로는 회사와 정신없는 사회생활속에 운동에서 멀어졌지만\n1년에 한번 강남역 살해사건 추모식에 참여하는건 그녀에게 포기할수 없는 일종의\n의식과도 같은 것이였다.\n\n'
 '다만 몇해 전부터 심상정 대통령이 매년 추모식에 참여하기 시작한 뒤론, 조용하던 추모식이 점점 규모를 키워 수시간 그 일대가 마비되곤 한다. \n\n'
 '지현은 오늘도 뒷편에 서서 그 십년새 달라진 세상을 바라보며 생각에 잠긴다.\n\n'
 '가부장제의 지난 수천년을 생각하면\n대한민국의 페미니즘은 아직 갈길이 멀지만\n그래도 지금의 대한민국 여성들은 더이상 성범죄의 침묵할 필요도, 구조적 불평등에 신음할 필요도 없다. \n\n'
 '우리의 불편한 목소리가 세상을 바꿨다.')
EV2_A = '당신의 잘못이 아닙니다'

# ---------- 그림 ----------
def pics():
    a = Image.open(R + 'tools/sim_fem/src_pledge.png').convert('RGB')
    a.crop((205, 92, 1165, 572)).resize((500, 250), Image.LANCZOS).save(R + 'gfx/event_pictures/TFRKPHN_sim_fem_pledge.png')
    b = Image.open(R + 'tools/sim_fem/src_gangnam.jpg').convert('RGB')
    b.crop((0, 70, 800, 470)).resize((500, 250), Image.LANCZOS).save(R + 'gfx/event_pictures/TFRKPHN_sim_fem_gangnam.png')
    subprocess.run(['python3', R + 'tools/event_filter.py', '--force', R + 'gfx/event_pictures/TFRKPHN_sim_fem_pledge.png', R + 'gfx/event_pictures/TFRKPHN_sim_fem_gangnam.png'], check=True)
    wr('interface/TFRKPHN_sim_fem.gfx', HDR + 'spriteTypes = {\n'
       '\tspriteType = { name = "GFX_TFRKPHN_sim_fem_pledge" texturefile = "gfx/event_pictures/TFRKPHN_sim_fem_pledge.png" }\n'
       '\tspriteType = { name = "GFX_TFRKPHN_sim_fem_gangnam" texturefile = "gfx/event_pictures/TFRKPHN_sim_fem_gangnam.png" }\n}\n')

# ---------- 결정 ----------
def decisions():
    out = HDR + 'TFRKPHN_sim_fem_category = {\n'
    for k, nm, pp, cond, eff, tt, desc in T:
        out += (f'\tTFRKPHN_sim_{k} = {{\n\t\ticon = GFX_decision_generic_political_discourse\n\t\tcost = {pp}\n\t\tfire_only_once = yes\n\t\tvisible = {{ always = yes }}\n'
                f'\t\tavailable = {{ {cond} }}\n'
                f'\t\tcomplete_effect = {{\n\t\t\tcustom_effect_tooltip = TFRKPHN_sim_{k}_tt\n\t\t\thidden_effect = {{ {eff} set_country_flag = TFRKPHN_sim_{k}_done TFRKPHN_sim_fem_step = yes }}\n\t\t}}\n'
                '\t\tai_will_do = { factor = 0 }\n\t}\n')
    k, nm, pp, tt, desc = LAST
    need = ' '.join(f'has_country_flag = TFRKPHN_sim_{t[0]}_done' for t in T)
    out += (f'\tTFRKPHN_sim_{k} = {{\n\t\ticon = GFX_decision_generic_political_discourse\n\t\tcost = {pp}\n\t\tfire_only_once = yes\n\t\tvisible = {{ always = yes }}\n'
            f'\t\tavailable = {{ custom_trigger_tooltip = {{ tooltip = TFRKPHN_sim_fem_need_all_tt {need} }} }}\n'
            f'\t\tcomplete_effect = {{\n\t\t\tcustom_effect_tooltip = TFRKPHN_sim_{k}_tt\n\t\t\thidden_effect = {{ set_country_flag = TFRKPHN_sim_{k}_done TFRKPHN_sim_fem_step = yes country_event = {{ id = tfrkphn.7582 days = 1 }} }}\n\t\t}}\n'
            '\t\tai_will_do = { factor = 0 }\n\t}\n')
    wr('common/decisions/TFRKPHN_sim_fem_decisions.txt', out + '}\n')
    wr('common/decisions/categories/TFRKPHN_sim_fem_category.txt', HDR +
       'TFRKPHN_sim_fem_category = {\n\ticon = generic_political_actions\n\tpriority = 222\n\tallowed = { original_tag = KOR }\n'
       '\tvisible = { has_country_flag = TFRKPHN_sim_fem_open NOT = { has_country_flag = TFRKPHN_sim_fem_passed } }\n}\n')
    wr('common/scripted_effects/TFRKPHN_sim_fem_scripted_effects.txt', HDR +
       'TFRKPHN_sim_fem_step = {\n\tadd_to_variable = { TFRKPHN_sim_fem_n = 1 }\n'
       '\tclamp_variable = { var = TFRKPHN_sim_people min = 0 max = 100 }\n\tclamp_variable = { var = TFRKPHN_sim_dem min = 0 max = 100 }\n\tTFRKPHN_sim_seats_calc = yes\n'
       '\tif = { limit = { has_country_flag = TFRKPHN_sim_fem_8_done }\n'
       '\t\tcustom_effect_tooltip = TFRKPHN_sim_rock_half_tt\n\t\tTFRKPHN_sim_rf_pace = yes\n\t\tset_country_flag = TFRKPHN_sim_fem_passed\n'
       '\t\tclr_country_flag = TFRKPHN_sim_rf_running\n\t\tadd_to_variable = { TFRKPHN_sim_rock = 0.5 }\t# 반 칸 (사용자 2026-12-08 19시 51분, 학벌사회 철폐와 둘이 합쳐 한 칸)\n\t\tclamp_variable = { var = TFRKPHN_sim_rock min = 0 max = 10 }\n'
       '\t\tTFRKPHN_sim_rock_frame = yes\n\t}\n}\n'
       '# 바위 그림 칸: 반 칸은 아래 칸으로 보인다 (rock 3.5 -> 4번째 그림 = rock 3). 매일 TFRKPHN_sim_seats_calc 에서도 다시 맞춘다.\n'
       'TFRKPHN_sim_rock_frame = {\n\tset_variable = { TFRKPHN_sim_rock_f = TFRKPHN_sim_rock }\n\tadd_to_variable = { TFRKPHN_sim_rock_f = 0.6 }\n\tround_variable = TFRKPHN_sim_rock_f\n}\n')

# ---------- 사건 ----------
def events():
    wr('events/TFRKPHN_sim_fem_events.txt', HDR + 'add_namespace = tfrkphn\n'
       'country_event = {\n\tid = tfrkphn.7581\n\ttitle = tfrkphn.7581.t\n\tdesc = tfrkphn.7581.d\n\tpicture = GFX_TFRKPHN_sim_fem_pledge\n'
       '\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {\n\t\tname = tfrkphn.7581.a\n\t}\n}\n'
       'country_event = {\n\tid = tfrkphn.7582\n\ttitle = tfrkphn.7582.t\n\tdesc = tfrkphn.7582.d\n\tpicture = GFX_TFRKPHN_sim_fem_gangnam\n'
       '\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {\n\t\tname = tfrkphn.7582.a\n\t}\n}\n')

# ---------- 중점 ----------
def focus():
    fp = R + 'common/national_focus/TFRKPHN_sim_focus.txt'
    s = open(fp, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
    s = re.sub(r'\tfocus = \{\n\t\tid = TFRKPHN_sim_11\t.*?\n\t\}\n', '', s, flags=re.S)
    fx = ('\tfocus = {\n\t\tid = TFRKPHN_sim_11\t# 페미니즘 정부 (사용자 2026-12-08 19시 39분, tools/sim_fem/build.py). 10대 개혁의 하나: 진행 중인 개혁이 없어야 고를 수 있다\n'
          '\t\ticon = GFX_goal_generic_political_reform\n\t\tx = 5\n\t\ty = 6\n\t\tcost = 3.75\n\t\tprerequisite = { focus = TFRKPHN_sim_06 }\n'
          '\t\tavailable = {\n\t\t\tcustom_trigger_tooltip = { tooltip = TFRKPHN_sim_one_at_a_time_tt NOT = { has_country_flag = TFRKPHN_sim_rf_running } }\n\t\t}\n'
          '\t\tai_will_do = { factor = 1 }\n\t\tcompletion_reward = {\n'
          '\t\t\tadd_political_power = 70\n\t\t\tadd_stability = -0.025\n'
          '\t\t\tcustom_effect_tooltip = TFRKPHN_sim_11_tt\n'
          '\t\t\thidden_effect = {\n\t\t\t\tadd_to_variable = { TFRKPHN_sim_people = -2.5 }\n\t\t\t\tclamp_variable = { var = TFRKPHN_sim_people min = 0 max = 100 }\n'
          '\t\t\t\tset_country_flag = TFRKPHN_sim_fem_open\n\t\t\t\tset_country_flag = TFRKPHN_sim_rf_running\n\t\t\t\tset_variable = { TFRKPHN_sim_fem_n = 0 }\n'
          '\t\t\t\tcountry_event = { id = tfrkphn.7581 days = 1 }\n\t\t\t}\n\t\t}\n\t}\n')
    i = s.index('\tfocus = {\n\t\tid = TFRKPHN_sim_m1')
    s = s[:i] + fx + s[i:]
    open(fp, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))

# ---------- 개혁 탭의 자리표시 rf11 ----------
def reform_slot():
    dp = R + 'common/decisions/TFRKPHN_sim_decisions.txt'
    s = open(dp, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
    s = re.sub(r'\tTFRKPHN_sim_rf11 = \{.*?\n\t\}\n', '', s, flags=re.S)
    new = ('\tTFRKPHN_sim_rf11 = {\t# 페미니즘 정부: 중점 페미니즘 정부로 열고, 탭의 과제를 모두 마치면 통과 (tools/sim_fem/build.py)\n'
           '\t\ticon = GFX_decision_generic_political_discourse\n'
           '\t\tvisible = { has_completed_focus = TFRKPHN_sim_11 NOT = { has_country_flag = TFRKPHN_sim_fem_passed } }\n'
           '\t\tavailable = { custom_trigger_tooltip = { tooltip = TFRKPHN_sim_fem_wait_tt always = no } }\n'
           '\t\tcomplete_effect = { }\n\t\tai_will_do = { factor = 0 }\n\t}\n')
    i = s.index('TFRKPHN_sim_reform_category = {'); d = 0; j = s.index('{', i)
    while True:
        if s[j] == '{': d += 1
        elif s[j] == '}':
            d -= 1
            if d == 0: break
        j += 1
    s = s[:j] + new + s[j:]
    open(dp, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))

# ---------- 글 ----------
def loc():
    L = ['l_korean:', ' # [안내] tools/sim_fem/build.py 가 만든다. 중점, 결정 이름과 효과, 사건 7582 는 사용자 원안 [사람이 씀].',
         f' TFRKPHN_sim_11:0 "{FOCUS_NAME}"', f' TFRKPHN_sim_11_desc:0 "{esc(FOCUS_DESC)}"',
         ' TFRKPHN_sim_11_tt:0 "민중 지지도 §R-2.5§!\\n§Y10대 개혁§!의 하나인 §Y페미니즘 정부§!가 국회에 올라갑니다.\\n결정 탭 §Y페미니즘 정부§!가 열립니다. 과제를 모두 마치고 §Y여성이 당당한 나라§!를 고르면 개혁이 통과합니다.\\n사건 §Y페미니즘 대통령이 되겠습니다§!가 일어납니다."',
         ' TFRKPHN_sim_rf11:0 "페미니즘 정부"',
         ' TFRKPHN_sim_rf11_desc:0 "여성에 대한 차별을 법과 제도에서 하나씩 지웁니다. 중점 §Y페미니즘 정부§!로 엽니다."',
         f' TFRKPHN_sim_fem_wait_tt:0 "결정 탭 §Y페미니즘 정부§!의 과제를 모두 마치면 통과합니다. (지금 §Y[?TFRKPHN_sim_fem_n|0]§! / {N_ALL})"',
         ' TFRKPHN_sim_rock_half_tt:0 "법안이 국회를 통과합니다. §Y시지프스의 바위§!가 반 칸 굴러 올라갑니다. (§Y학벌사회 철폐§!와 §Y페미니즘 정부§!는 둘이 합쳐 한 칸)"',
         ' TFRKPHN_sim_fem_need_all_tt:0 "앞의 일곱 과제를 모두 마쳤습니다."',
         ' TFRKPHN_sim_fem_category:0 "페미니즘 정부"',
         f' TFRKPHN_sim_fem_category_desc:0 "차별은 빼고 평등은 더합니다. 일곱 과제를 마친 뒤 §Y여성이 당당한 나라§!를 고르면 개혁 §Y페미니즘 정부§!가 통과합니다. (지금 §Y[?TFRKPHN_sim_fem_n|0]§! / {N_ALL})\\n민중 지지도 §Y[?TFRKPHN_sim_people|0]§!   확보 의석 §Y[?TFRKPHN_sim_seats|0]§!"',
         f' tfrkphn.7581.t:0 "{esc(EV1_T)}"', f' tfrkphn.7581.d:0 "{esc(EV1_D)}"', f' tfrkphn.7581.a:0 "{esc(EV1_A)}"',
         f' tfrkphn.7582.t:0 "{esc(EV2_T)}"', f' tfrkphn.7582.d:0 "{esc(EV2_D)}"', f' tfrkphn.7582.a:0 "{esc(EV2_A)}"']
    for k, nm, pp, cond, eff, tt, desc in T + [(LAST[0], LAST[1], LAST[2], '', '', LAST[3], LAST[4])]:
        L += [f' TFRKPHN_sim_{k}:0 "{nm}"', f' TFRKPHN_sim_{k}_desc:0 "{esc(desc)}"', f' TFRKPHN_sim_{k}_tt:0 "{esc(tt)}"']
    txt = '\n'.join(L) + '\n'
    bad = {c for c in txt if not (('\uac00' <= c <= '\ud7a3') or ord(c) < 128 or c in '§£')}
    assert not bad, bad
    wr('localisation/korean/replace/zzzzzzzzzzzzzzz_TFRKPHN_sim_fem_l_korean.yml', txt, bom=True)

if __name__ == '__main__':
    pics(); decisions(); events(); focus(); reform_slot(); loc(); print('ok')
