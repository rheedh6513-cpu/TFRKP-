# 심상정 루트: 안철수(국민의당)는 깨질 수 있는 연합 상대 (사용자 2026-12-08 21시 9분 "깨질수있는 변수로").
#  변수 TFRKPHN_sim_ahn = 국민의당과의 연합 유지도 (0~100, 개혁 탭이 열릴 때 60).
#  확보 의석에 국민의당 의석 x 유지도/100 이 더해진다 (민주당 협력도와 같은 셈법).
#  매주 -0.25. 개혁이 하나 통과할 때마다 -5 (선거제도 개혁 탭의 과제 셋이 +5씩).
#  「바보야! 문제는 양당이야」 +10, 「반 국힘 연대」 -10.
#  30 아래로 처음 내려가면 7583 「흔들리는 연합」, 0 이 되면 7584 「제3지대의 끝」: 연합이 깨지고 국민의당 의석은 더 이상 세지 않는다.
#  값은 모두 임시. 다시 돌려도 된다 (# sim_ahn 표시 줄을 지우고 다시 쓴다).
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
MARK = '# sim_ahn'
HDR = '# [안내] 심상정 루트 국민의당과의 연합. tools/sim_ahn/build.py 가 만든다.\n'
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
def patch(p, fn):
    s = open(R + p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
    s = '\n'.join(l for l in s.split('\n') if MARK not in l)
    s = fn(s)
    open(R + p, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))

A = 'TFRKPHN_sim_ahn'
CL = f'clamp_variable = {{ var = {A} min = 0 max = 100 }}'
LIVE = f'has_variable = {A} NOT = {{ has_country_flag = TFRKPHN_sim_ahn_broken }}'

# ---------- 기존 파일에 끼워 넣기 ----------
def hooks():
    # 1) 확보 의석: 국민의당 의석 x 유지도/100
    def f1(s):
        a = '\tround_variable = TFRKPHN_sim_seats\n'
        i = s.index('TFRKPHN_sim_seats_calc = {'); j = s.index(a, i)
        add = (f'\tif = {{ limit = {{ {LIVE} has_variable = KOR_NatAsm_PP_seats }}\t{MARK}\n'
               f'\t\tset_temp_variable = {{ TFRKPHN_sim_t = KOR_NatAsm_PP_seats }}\t{MARK}\n'
               f'\t\tmultiply_temp_variable = {{ TFRKPHN_sim_t = {A} }}\t{MARK}\n'
               f'\t\tdivide_temp_variable = {{ TFRKPHN_sim_t = 100 }}\t{MARK}\n'
               f'\t\tadd_to_variable = {{ TFRKPHN_sim_seats = TFRKPHN_sim_t }}\t{MARK}\n\t}}\t{MARK}\n')
        return s[:j] + add + s[j:]
    # 2) 개혁 통과마다 -5
    def f2(s):
        a = '\t\tclr_country_flag = TFRKPHN_sim_too_slow\n'
        i = s.index('TFRKPHN_sim_rf_pace = {'); j = s.index(a, i) + len(a)
        return s[:j] + f'\t\tif = {{ limit = {{ {LIVE} }} add_to_variable = {{ {A} = -5 }} {CL} }}\t{MARK} 개혁이 통과할 때마다 국민의당과의 연합 유지도 -5\n' + s[j:]
    patch('common/scripted_effects/TFRKPHN_sim_tabs_scripted_effects.txt', lambda s: f2(f1(s)))
    # 3) 선거제도 개혁(rf02)은 +15 (통과 -5 와 합쳐 +10)
    def f3(s):
        i = s.index('\tTFRKPHN_sim_rf02 = {'); j = s.index('\t\tremove_effect = {\n', i) + len('\t\tremove_effect = {\n')
        return s[:j] + (f'\t\t\tif = {{ limit = {{ {LIVE} }} add_to_variable = {{ {A} = 15 }} {CL} }}\t{MARK} 정치개혁은 국민의당도 바라는 일\n'
                        f'\t\t\tcustom_effect_tooltip = TFRKPHN_sim_ahn_rf02_tt\t{MARK}\n') + s[j:]
    # f3 (rf02 에 +15) 는 쓰지 않는다: 선거제도 개혁은 tools/sim_rf5 의 과제(결선투표제, 교섭단체 5석 등)가 연합 유지도를 올린다.
    patch('common/decisions/TFRKPHN_sim_decisions.txt', lambda s: s)
    # 4) 중점 m2 +10, m3 -10
    def f4(s):
        for fid, v, tt in (('m2', 10, 'TFRKPHN_sim_ahn_m2_tt'), ('m3', -10, 'TFRKPHN_sim_ahn_m3_tt')):
            i = s.index(f'id = TFRKPHN_sim_{fid}\n') if f'id = TFRKPHN_sim_{fid}\n' in s else s.index(f'id = TFRKPHN_sim_{fid}')
            j = s.index('completion_reward = {\n', i) + len('completion_reward = {\n')
            s = s[:j] + (f'\t\t\tcustom_effect_tooltip = {tt}\t{MARK}\n'
                         f'\t\t\tif = {{ limit = {{ {LIVE} }} add_to_variable = {{ {A} = {v} }} {CL} }}\t{MARK}\n') + s[j:]
        return s
    patch('common/national_focus/TFRKPHN_sim_focus.txt', f4)

# ---------- 매주 ----------
def on_actions():
    wr('common/on_actions/TFRKPHN_sim_ahn_on_actions.txt', HDR +
       'on_actions = {\n\ton_weekly_KOR = {\n\t\teffect = {\n'
       '\t\t\tif = {\n\t\t\t\tlimit = { has_country_flag = TFRKPHN_sim_reform_open NOT = { has_country_flag = TFRKPHN_sim_ahn_broken } }\n'
       f'\t\t\t\tif = {{ limit = {{ NOT = {{ has_variable = {A} }} }} set_variable = {{ {A} = 60 }} }}\n'
       f'\t\t\t\tadd_to_variable = {{ {A} = -0.25 }}\n\t\t\t\t{CL}\n'
       f'\t\t\t\tif = {{ limit = {{ check_variable = {{ {A} < 30 }} NOT = {{ has_country_flag = TFRKPHN_sim_ahn_warned }} }} set_country_flag = TFRKPHN_sim_ahn_warned country_event = {{ id = tfrkphn.7583 }} }}\n'
       f'\t\t\t\tif = {{ limit = {{ check_variable = {{ {A} < 0.5 }} }} set_country_flag = TFRKPHN_sim_ahn_broken country_event = {{ id = tfrkphn.7584 }} }}\n'
       '\t\t\t}\n\t\t}\n\t}\n}\n')

# ---------- 결정 탭 ----------
D = [
 ('ahn_d1', '안철수 대표와 만난다', 40, 'days_re_enable = 60', '', f'add_to_variable = {{ {A} = 10 }}',
  '국민의당과의 연합 유지도 §G+10§!',
  '청와대 상춘재에서 국민의당 대표와 점심을 함께합니다. 사진은 찍지만 합의문은 없습니다.'),
 ('ahn_d2', '과학기술 예산을 양보한다', 25, 'days_re_enable = 120', '',
  f'add_to_variable = {{ {A} = 15 }} add_to_variable = {{ TFRKPHN_sim_people = -5 }} clamp_variable = {{ var = TFRKPHN_sim_people min = 0 max = 100 }}',
  '국민의당과의 연합 유지도 §G+15§!\n민중 지지도 §R-5§!',
  '복지 예산 일부를 국민의당이 요구한 과학기술 연구 예산으로 돌립니다. 노동계는 등을 돌립니다.'),
 ('ahn_d3', '공동 정책 협의회', 80, 'fire_only_once = yes', '', f'add_to_variable = {{ {A} = 20 }}',
  '국민의당과의 연합 유지도 §G+20§!',
  '두 당의 정책위원회가 정기적으로 만나는 자리를 만듭니다. 한 번만 할 수 있습니다.'),
]
def decisions():
    out = HDR + 'TFRKPHN_sim_ahn_category = {\n'
    for k, nm, pp, extra, cond, eff, tt, desc in D:
        out += (f'\tTFRKPHN_sim_{k} = {{\n\t\ticon = GFX_decision_generic_political_discourse\n\t\tcost = {pp}\n\t\t{extra}\n'
                f'\t\tvisible = {{ always = yes }}\n\t\tavailable = {{ {cond} }}\n'
                f'\t\tcomplete_effect = {{\n\t\t\tcustom_effect_tooltip = TFRKPHN_sim_{k}_tt\n\t\t\thidden_effect = {{ {eff} {CL} TFRKPHN_sim_seats_calc = yes }}\n\t\t}}\n'
                '\t\tai_will_do = { factor = 0 }\n\t}\n')
    wr('common/decisions/TFRKPHN_sim_ahn_decisions.txt', out + '}\n')
    wr('common/decisions/categories/TFRKPHN_sim_ahn_category.txt', HDR +
       'TFRKPHN_sim_ahn_category = {\n\ticon = generic_political_actions\n\tpriority = 221\n\tallowed = { original_tag = KOR }\n'
       '\tvisible = { has_country_flag = TFRKPHN_sim_reform_open NOT = { has_country_flag = TFRKPHN_sim_ahn_broken } }\n}\n')

# ---------- 사건 ----------
EV = {
 7583: ('흔들리는 연합',
  '국민의당 최고위원회 회의가 끝나자 기자들이 대표를 둘러쌌다. 그는 준비해 온 종이를 꺼내지 않고 말했다. 제3지대 연합은 극단만은 막자는 약속이었지, 한쪽의 개혁 목록에 도장을 찍어 주겠다는 약속이 아니었다고.\n\n'
  '그날 저녁 국민의당 의원 몇이 따로 모였다는 소문이 여의도에 돌았다. 청와대 정무수석실은 밤늦게까지 의원 명단을 하나씩 짚어 가며 전화를 돌렸다. 받지 않는 번호가 몇 있었다.\n\n'
  '연합을 붙잡을지, 갈 사람은 보낼지 정해야 할 때가 다가오고 있었다.',
  '연합 유지도가 바닥나면 §R연합이 깨집니다§!. 결정 탭 §Y국민의당과의 연합§!에서 붙잡을 수 있습니다.',
  '아직은 함께 간다.'),
 7584: ('제3지대의 끝',
  '국민의당 대표는 국회 소통관에서 연합 탈퇴를 발표했다. 회견은 오 분이 걸리지 않았다. 그는 대통령의 이름을 한 번도 부르지 않았고, 질문은 받지 않았다.\n\n'
  '극우만은 안 된다는 말로 묶였던 두 당은 결국 그 말 하나밖에 함께 가진 것이 없었다. 국민의당 의원들은 그날 오후 본회의장에서 자리를 옮겼다.\n\n'
  '청와대 회의실의 국회 의석표에서 노란 칸이 지워졌다. 대통령은 한참 그 빈자리를 보다가, 남은 칸으로 다시 셈을 하자고 했다.',
  '국민의당 의석이 더 이상 §Y확보 의석§!에 들어가지 않습니다.\n안정도 §R-5%§!\n민중 지지도 §G+5§!',
  '남은 사람들과 다시 셈한다.'),
}
def events():
    out = HDR + 'add_namespace = tfrkphn\n'
    for eid, (t, d, tt, a) in EV.items():
        eff = '' if eid == 7583 else ('add_stability = -0.05\n\t\thidden_effect = { add_to_variable = { TFRKPHN_sim_people = 5 } clamp_variable = { var = TFRKPHN_sim_people min = 0 max = 100 } '
                                      f'set_variable = {{ {A} = 0 }} TFRKPHN_sim_seats_calc = yes }}\n\t\t')
        out += (f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = GFX_TFRKPHN_ph_7030\n'
                f'\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {{\n\t\tname = tfrkphn.{eid}.a\n\t\t{eff}custom_effect_tooltip = tfrkphn.{eid}.a_tt\n\t}}\n}}\n')
    wr('events/TFRKPHN_sim_ahn_events.txt', out)

def loc():
    L = ['l_korean:', ' # [안내] tools/sim_ahn/build.py 가 만든다. Claude가 쓴 글 (사용자 설계: 안철수는 깨질 수 있는 연합 상대).',
         ' TFRKPHN_sim_ahn_category:0 "국민의당과의 연합"',
         f' TFRKPHN_sim_ahn_category_desc:0 "§R제3지대 연합은 극우만은 안 된다는 임시 타협입니다.§!\\n국민의당 의석은 연합 유지도만큼 §Y확보 의석§!에 더해집니다. 개혁이 통과할 때마다 유지도가 깎이고(선거제도 개혁의 과제 일부는 올림), 바닥나면 연합이 깨집니다. 60 이상 안정, 30 이상 흔들림, 그 아래는 위험입니다.\\n\\n연합 유지도 §Y[?{A}|0]§! / 100  [TFRKPHN_sim_ahn_state]   확보 의석 §Y[?TFRKPHN_sim_seats|0]§!"',
         ' TFRKPHN_sim_ahn_m2_tt:0 "국민의당과의 연합 유지도 §G+10§!"',
         ' TFRKPHN_sim_ahn_m3_tt:0 "국민의당과의 연합 유지도 §R-10§!"']
    for k, nm, pp, extra, cond, eff, tt, desc in D:
        L += [f' TFRKPHN_sim_{k}:0 "{nm}"', f' TFRKPHN_sim_{k}_desc:0 "{esc(desc)}"', f' TFRKPHN_sim_{k}_tt:0 "{esc(tt)}"']
    for eid, (t, d, tt, a) in EV.items():
        L += [f' tfrkphn.{eid}.t:0 "{t}"', f' tfrkphn.{eid}.d:0 "{esc(d)}"', f' tfrkphn.{eid}.a:0 "{a}"', f' tfrkphn.{eid}.a_tt:0 "{esc(tt)}"']
    txt = '\n'.join(L) + '\n'
    bad = {c for c in txt if not (('\uac00' <= c <= '\ud7a3') or ord(c) < 128 or c in '§£')}
    assert not bad, bad
    wr('localisation/korean/TFRKPHN_sim_ahn_l_korean.yml', txt, bom=True)

if __name__ == '__main__':
    hooks(); on_actions(); decisions(); events(); loc(); print('ok')
