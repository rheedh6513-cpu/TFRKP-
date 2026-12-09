# 심상정 루트: 중점 갈래 「변화의 시간」과 「진보의 역할」 (사용자 2026-12-09 12시 28분 "1,2").
#  중점 이름은 사용자 계통도 그림 그대로. 설명과 효과는 정의당 제20대 대선 공약집 「주4일제 복지국가」를 바탕으로 한 Claude 초안.
#  개혁과 이름이 같은 중점은 그 개혁과 이어진다: 아직 통과하지 않았으면 개혁 동력(민중 지지도, 민주당 협력도 등)을 주고,
#  이미 통과했으면 개혁을 굳히는 보상(안정도, 정치력)을 준다.
#  다시 돌려도 된다 (TFRKPHN_sim_t*, TFRKPHN_sim_p* 중점을 지우고 다시 넣는다).
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)

PEO = 'add_to_variable = {{ TFRKPHN_sim_people = {v} }}'
DEM = 'add_to_variable = {{ TFRKPHN_sim_dem = {v} }}'
AHN = 'if = {{ limit = {{ has_variable = TFRKPHN_sim_ahn NOT = {{ has_country_flag = TFRKPHN_sim_ahn_broken }} }} add_to_variable = {{ TFRKPHN_sim_ahn = {v} }} }}'
INC = 'set_temp_variable = {{ income_var_temp = {v} }} add_income_with_inflation = yes'
CLAMP = ('clamp_variable = { var = TFRKPHN_sim_people min = 0 max = 100 } clamp_variable = { var = TFRKPHN_sim_dem min = 0 max = 100 } '
         'if = { limit = { has_variable = TFRKPHN_sim_ahn } clamp_variable = { var = TFRKPHN_sim_ahn min = 0 max = 100 } } TFRKPHN_sim_seats_calc = yes')
RF = {'ec': '선거제도 개혁', 'fd': '주4일제 도입', 'br': '기본권 보장법', 'hb': '학벌사회 철폐', 'lb': '노동 존중 사회', 'bi': '전국민 기본소득', 'jb': '재벌개혁'}

# (아이디, x, y, 앞 중점, 아이콘, 이름, 설명, 이어지는 개혁 키 또는 None,
#  [통과 전 효과(코드, 툴팁)], [통과 뒤 또는 늘 받는 효과(코드, 툴팁)])
F = [
 ('t0', 2, 2, 'TFRKPHN_sim_02', 'GFX_goal_generic_political_reform', '변화의 시간',
  # 설명과 효과는 사용자 글 (2026-12-09 13시 30분) [사람이 씀]. 사건 7591 은 tools/sim_same/build.py.
  '"동북아 민주주의의 수호자" 대한민국의 빛나는 뒷편에는 불평등과 양극화, 기득권 양당 그리고 "누가 되어도 똑같을 것"이라는 뿌리깊은 정치 혐오가 자리잡고 있습니다.\n진보집권이라는 열망 속에서 심상정 정부는 \n우리 사회 시스템과 정치 제도에 급격한 변화와 개혁을 시도할 것입니다.',
  None, [], [('add_political_power = 70 ' + PEO.format(v=10) + ' add_to_variable = { TFRKPHN_sim_seat_bonus = 10 } country_event = { id = tfrkphn.7591 }',
              '정치력 §G+70§!\n민중 지지도 §G+10§!\n확보 의석 §G+10§!\n사건 §Y같은 내일§!')]),
 ('t1', 2, 3, 'TFRKPHN_sim_t0', 'GFX_goal_generic_political_pressure', '70년 불판 갈기',
  '준연동형으로 반쪽이 된 비례대표제를 100% 연동형으로 바꾸고, 대통령선거에 결선투표를 들입니다. 거대 양당이 나눠 먹던 70년 정치판을 갈아엎습니다.',
  'ec', [(PEO.format(v=5) + ' ' + AHN.format(v=5), '민중 지지도 §G+5§!\n국민의당과의 연합 유지도 §G+5§!')],
  [('add_stability = 0.03', '안정도 §G+3%§!')]),
 ('t2', 2, 4, 'TFRKPHN_sim_t1', 'GFX_goal_generic_consumer_goods', '주4일제 복지국가',
  '더 오래 일하는 나라에서 더 잘 사는 나라로. 주4일제는 일자리를 나누고, 돌봄과 쉼의 시간을 시민에게 돌려줍니다.',
  'fd', [(PEO.format(v=5) + ' ' + DEM.format(v=5), '민중 지지도 §G+5§!\n민주당 협력도 §G+5§!')],
  [('add_political_power = 50', '정치력 §G+50§!')]),
 ('t3', 2, 5, 'TFRKPHN_sim_t2', 'GFX_goal_generic_national_unity', '기본권 보장 사회',
  '살 집과 아플 때의 치료와 돌봄은 시장에서 사는 물건이 아니라 시민의 기본권입니다.',
  'br', [(PEO.format(v=5), '민중 지지도 §G+5§!')],
  [('add_stability = 0.03', '안정도 §G+3%§!')]),
 ('t4', 2, 6, 'TFRKPHN_sim_t3', 'GFX_goal_generic_scientific_exchange', '학벌사회 철폐',
  '어느 대학을 나왔는지가 평생을 정하는 사회를 끝냅니다. 입시 경쟁과 학벌 차별을 함께 끊습니다.',
  'hb', [(PEO.format(v=3) + ' ' + DEM.format(v=3), '민중 지지도 §G+3§!\n민주당 협력도 §G+3§!')],
  [('add_stability = 0.02 add_political_power = 50', '안정도 §G+2%§!\n정치력 §G+50§!')]),
 ('p0', 19, 2, 'TFRKPHN_sim_02', 'GFX_goal_generic_production', '진보의 역할',
  '노동을 존중하고, 산업을 지키고, 불평등을 줄이는 것. 진보 정당이 집권해서 해야 할 일입니다.',
  None, [], [('add_political_power = 50 ' + PEO.format(v=3), '정치력 §G+50§!\n민중 지지도 §G+3§!')]),
 ('p1', 18, 3, 'TFRKPHN_sim_p0', 'GFX_goal_generic_trade', '노동 존중 사회',
  '고용 형태와 사업장 크기와 상관없이 일하는 모든 사람에게 일할 권리, 쉴 권리, 단결할 권리를 보장합니다.',
  'lb', [(PEO.format(v=5), '민중 지지도 §G+5§!')],
  [('add_stability = 0.02 add_political_power = 25', '안정도 §G+2%§!\n정치력 §G+25§!')]),
 ('p2', 18, 4, 'TFRKPHN_sim_p1', 'GFX_goal_generic_construct_civ_factory', '국내 산업 보호',
  '산업은행을 녹색투자은행으로 바꾸고, 탈탄소 녹색산업혁명으로 지역마다 일자리를 만듭니다. 공장이 바다 건너로 떠나지 않게 산업의 뿌리를 지킵니다.',
  None, [], [('add_offsite_building = { type = industrial_complex level = 2 } ' + DEM.format(v=3), '민간 공장 §G+2§!\n민주당 협력도 §G+3§!')]),
 ('p3', 18, 5, 'TFRKPHN_sim_p2', 'GFX_goal_generic_consumer_goods', '농어촌 기본소득',
  '모든 농어민에게 달마다 30만원을 줍니다. 식량자급률 목표를 법에 적고, 농어촌을 떠나지 않아도 살 수 있게 합니다.',
  None, [], [(PEO.format(v=5) + ' ' + INC.format(v=-5), '민중 지지도 §G+5§!\n유동성 §R-5§!')]),
 ('p4', 18, 6, 'TFRKPHN_sim_p3', 'GFX_goal_generic_consumer_goods', '전국민 기본소득',
  '농어촌에서 시작한 기본소득을 시민평생소득으로 넓힙니다. 태어나서 노후까지 누구도 소득을 잃어 삶이 무너지지 않게 합니다.',
  'bi', [(PEO.format(v=5) + ' ' + DEM.format(v=3), '민중 지지도 §G+5§!\n민주당 협력도 §G+3§!')],
  [('add_stability = 0.03', '안정도 §G+3%§!')]),
 ('p5', 20, 3, 'TFRKPHN_sim_p0', 'GFX_goal_generic_scales', '재벌개혁',
  '경제력 집중을 풀고, 총수 일가의 특혜를 끊습니다. 법 앞에 재벌도 시민과 같습니다.',
  'jb', [(PEO.format(v=5), '민중 지지도 §G+5§!')],
  [('add_political_power = 50', '정치력 §G+50§!')]),
 ('p6', 20, 4, 'TFRKPHN_sim_p5', 'GFX_goal_generic_trade', '경제 민주화',
  '시장과 공동체와 국가가 함께하는 이해관계자 경제로 갑니다. 노동자가 이사회에 들어가고, 대기업과 중소기업이 이익을 나눕니다.',
  None, [], [(PEO.format(v=3) + ' add_stability = 0.02 ' + AHN.format(v=-3), '민중 지지도 §G+3§!\n안정도 §G+2%§!\n국민의당과의 연합 유지도 §R-3§!')]),
 ('p7', 20, 5, 'TFRKPHN_sim_p6', 'GFX_goal_generic_construct_infrastructure', '공공 임대 주택 확충',
  '공공택지에는 100% 공공주택을 짓고, 전체 주택의 20%를 공공주택으로 채웁니다. 세입자가 원하면 계속 살 수 있게 합니다.',
  None, [], [(INC.format(v=-10) + ' add_stability = 0.03 ' + PEO.format(v=3), '유동성 §R-10§!\n안정도 §G+3%§!\n민중 지지도 §G+3§!')]),
 ('p8', 20, 6, 'TFRKPHN_sim_p7', 'GFX_goal_generic_national_unity', '보편적 복지',
  '복지 재정을 위해 사회복지세를 새로 걷습니다. 소득과 재산이 많을수록 더 내고, 모두가 함께 누립니다. 21세기 신복지국가입니다.',
  None, [], [(INC.format(v=10) + ' add_stability = 0.03 ' + PEO.format(v=5) + ' ' + AHN.format(v=-3),
              '사회복지세: 유동성 §G+10§!\n안정도 §G+3%§!\n민중 지지도 §G+5§!\n국민의당과의 연합 유지도 §R-3§!')]),
]

def focus_block(f):
    fid, x, y, pre, icon, nm, desc, rf, before, always = f
    s = (f'\tfocus = {{\n\t\tid = TFRKPHN_sim_{fid}\t# tools/sim_br2/build.py\n\t\ticon = {icon}\n\t\tx = {x}\n\t\ty = {y}\n\t\tcost = 3.75\n'
         f'\t\tprerequisite = {{ focus = {pre} }}\n\t\tai_will_do = {{ factor = 1 }}\n\t\tcompletion_reward = {{\n')
    if rf:
        s += (f'\t\t\tif = {{ limit = {{ NOT = {{ has_country_flag = TFRKPHN_sim_{rf}_passed }} }}\n'
              f'\t\t\t\tcustom_effect_tooltip = TFRKPHN_sim_{fid}_before_tt\n\t\t\t\thidden_effect = {{ {before[0][0]} {CLAMP} }}\n\t\t\t}}\n'
              f'\t\t\telse = {{\n\t\t\t\tcustom_effect_tooltip = TFRKPHN_sim_{fid}_after_tt\n\t\t\t\thidden_effect = {{ {always[0][0]} }}\n\t\t\t}}\n')
    else:
        s += f'\t\t\tcustom_effect_tooltip = TFRKPHN_sim_{fid}_tt\n\t\t\thidden_effect = {{ {always[0][0]} {CLAMP} }}\n'
    return s + '\t\t}\n\t}\n'

def focus():
    fp = R + 'common/national_focus/TFRKPHN_sim_focus.txt'
    s = open(fp, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
    s = re.sub(r'\tfocus = \{\n\t\tid = TFRKPHN_sim_[tp]\d+\t# tools/sim_br2/build\.py\n.*?\n\t\}\n', '', s, flags=re.S)
    i = s.index('\tfocus = {\n\t\tid = TFRKPHN_sim_m1')
    s = s[:i] + ''.join(focus_block(f) for f in F) + s[i:]
    open(fp, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))

def loc():
    L = ['l_korean:', ' # [안내] tools/sim_br2/build.py 가 만든다. 이름은 사용자 계통도 그림, 설명과 효과는 정의당 20대 대선 공약집을 바탕으로 한 Claude 초안.']
    for fid, x, y, pre, icon, nm, desc, rf, before, always in F:
        L += [f' TFRKPHN_sim_{fid}:0 "{nm}"', f' TFRKPHN_sim_{fid}_desc:0 "{esc(desc)}"']
        if rf:
            L += [f' TFRKPHN_sim_{fid}_before_tt:0 "§Y{RF[rf]}§!이 아직 국회를 통과하지 않았습니다: 개혁 동력을 모읍니다.\\n{esc(before[0][1])}"',
                  f' TFRKPHN_sim_{fid}_after_tt:0 "§Y{RF[rf]}§!이 이미 통과했습니다: 개혁을 굳힙니다.\\n{esc(always[0][1])}"']
        else:
            L += [f' TFRKPHN_sim_{fid}_tt:0 "{esc(always[0][1])}"']
    txt = '\n'.join(L) + '\n'
    txt = txt.replace('기본권 보장법§!이', '기본권 보장법§!이').replace('학벌사회 철폐§!이', '학벌사회 철폐§!가').replace('노동 존중 사회§!이', '노동 존중 사회§!가')
    bad = {c for c in txt if not (('\uac00' <= c <= '\ud7a3') or ord(c) < 128 or c in '§£')}
    assert not bad, bad
    wr('localisation/korean/TFRKPHN_sim_br2_l_korean.yml', txt, bom=True)

if __name__ == '__main__':
    focus(); loc(); print('ok')
