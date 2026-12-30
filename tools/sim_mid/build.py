# 심상정 트리 가운데: 「개혁의 원동력」 두 갈래의 아래 줄과 세 갈래를 모으는 「찾아온 평등세상」 (사용자 2026-12-10 10시 54분 "1,3,4").
#  중점 이름은 사용자 계통도 그림 그대로. 설명, 효과, 사건 글은 Claude 초안.
#   양당 쪽 (바보야! 문제는 양당이야 아래): 국민 여러분.. → 살림살이 좀 나아지셨습니까? → 노회찬의 말하기
#   연대 쪽 (반 국힘 연대 아래): 정의당 2중대 → 민주당과의 연대 강화 → 민주당 내 진보파
#   모으기: 찾아온 평등세상 (변화의 시간, 진보의 역할, 새로운 바람, 원동력 네 갈래의 끝)
#  실존 인물: 권영길(2002 대선 TV 토론의 첫 인사)과 노회찬(2004 총선 토론의 "삼겹살 판갈이")은 실제로 한 말만 적는다.
#  덤: e6d04d6(sim_le26)에서 지워진 중점 m1~m3 이름과 설명을 되살린다 (글은 그때 것 그대로).
#  다시 돌려도 된다 (# tools/sim_mid 중점을 지우고 다시 넣는다).
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')

PEO = 'add_to_variable = {{ TFRKPHN_sim_people = {v} }}'
DEM = 'add_to_variable = {{ TFRKPHN_sim_dem = {v} }}'
AHN = 'if = {{ limit = {{ has_variable = TFRKPHN_sim_ahn NOT = {{ has_country_flag = TFRKPHN_sim_ahn_broken }} }} add_to_variable = {{ TFRKPHN_sim_ahn = {v} }} }}'
SEAT = 'add_to_variable = {{ TFRKPHN_sim_seat_bonus = {v} }}'
CLAMP = ('clamp_variable = { var = TFRKPHN_sim_people min = 0 max = 100 } clamp_variable = { var = TFRKPHN_sim_dem min = 0 max = 100 } '
         'if = { limit = { has_variable = TFRKPHN_sim_ahn } clamp_variable = { var = TFRKPHN_sim_ahn min = 0 max = 100 } } TFRKPHN_sim_seats_calc = yes')

# (아이디, x, y, 선행(문자열: 한 중점 / 리스트: 블록마다 OR 묶음), 아이콘, 일수 cost, 이름, 설명, 숨은 효과, 툴팁)
F = [
 ('m4', 13, 4, 'TFRKPHN_sim_m2', 'GFX_goal_generic_propaganda', 3.75, '국민 여러분..',
  '2002년 대선 텔레비전 토론에서 민주노동당 권영길 후보는 첫마디로 시청자에게 살림살이가 나아졌는지를 물었습니다. 진보 정당은 그날 처음으로 안방에 직접 말을 걸었습니다. 심상정 정부도 양당의 국회를 건너뛰고 시민에게 곧장 말합니다.',
  'add_political_power = 30 ' + PEO.format(v=8) + ' ' + AHN.format(v=5),
  '정치력 §G+30§!\n민중 지지도 §G+8§!\n국민의당과의 연합 유지도 §G+5§!'),
 ('m5', 13, 5, 'TFRKPHN_sim_m4', 'GFX_goal_generic_consumer_goods', 3.75, '살림살이 좀 나아지셨습니까?',
  '개혁의 성적표는 법안 숫자가 아니라 시민의 장바구니입니다. 달마다 생활 물가와 임금과 집세를 공개하고, 대통령이 직접 그 숫자를 설명합니다.',
  'add_stability = 0.02 ' + PEO.format(v=5),
  '안정도 §G+2%§!\n민중 지지도 §G+5§!'),
 ('m6', 13, 6, 'TFRKPHN_sim_m5', 'GFX_goal_generic_political_pressure', 3.75, '노회찬의 말하기',
  '2004년 총선 토론에서 노회찬은 오십 년 같은 판에 구운 삼겹살은 시커메진다며 판을 갈자고 말했습니다. 어려운 제도를 쉬운 말로 바꾸는 것, 그것이 작은 당이 큰 당을 이기는 방법이었습니다.',
  PEO.format(v=5) + ' ' + AHN.format(v=5) + ' ' + SEAT.format(v=5) + ' country_event = { id = tfrkphn.7740 days = 1 }',
  '민중 지지도 §G+5§!\n국민의당과의 연합 유지도 §G+5§!\n확보 의석 §G+5§!\n사건 §Y반찬가게§!'),
 ('m7', 15, 4, 'TFRKPHN_sim_m3', 'GFX_goal_generic_trade', 3.75, '정의당 2중대',
  '민주당 2중대라는 비웃음은 오래된 꼬리표입니다. 이번에는 거꾸로입니다. 법안을 먼저 쓰는 쪽은 정의당이고, 민주당이 그 뒤에 이름을 올립니다.',
  'add_political_power = 30 ' + DEM.format(v=10) + ' ' + PEO.format(v=-3),
  '정치력 §G+30§!\n민주당 협력도 §G+10§!\n민중 지지도 §R-3§!'),
 ('m8', 15, 5, 'TFRKPHN_sim_m7', 'GFX_goal_generic_major_alliance', 3.75, '민주당과의 연대 강화',
  '두 당의 정책위원회가 주마다 만나 법안 일정을 맞춥니다. 국무회의에 민주당 정책위의장이 자리를 얻습니다.',
  'add_stability = 0.01 ' + DEM.format(v=10) + ' ' + AHN.format(v=-5),
  '안정도 §G+1%§!\n민주당 협력도 §G+10§!\n국민의당과의 연합 유지도 §R-5§!'),
 ('m9', 15, 6, 'TFRKPHN_sim_m8', 'GFX_goal_generic_national_unity', 3.75, '민주당 내 진보파',
  '민주당 안에도 양당 체제가 답답한 의원들이 있습니다. 당론이 흔들릴 때 표결에서 정부 쪽에 서는 사람들이 생깁니다.',
  DEM.format(v=10) + ' ' + SEAT.format(v=5) + ' country_event = { id = tfrkphn.7741 days = 1 }',
  '민주당 협력도 §G+10§!\n확보 의석 §G+5§!\n사건 §Y열한 명§!'),
 ('eq', 10, 9, [['TFRKPHN_sim_t4'], ['TFRKPHN_sim_p4', 'TFRKPHN_sim_p8'], ['TFRKPHN_sim_09', 'TFRKPHN_sim_11'], ['TFRKPHN_sim_m6', 'TFRKPHN_sim_m9']],
  'GFX_goal_generic_construct_civ_factory', 5, '찾아온 평등세상',
  '주4일제 시범 사업을 확대해 달라는 신청이 잇따르고 있습니다. 국방부는 군납 업체들의 참여를 당분간 미뤄 달라고 요청했습니다. 지난번에도 석 달만 기다려 달라고 했습니다.',
  'add_political_power = 100 add_stability = 0.05 set_country_flag = TFRKPHN_sim_equal ' + PEO.format(v=10) + ' ' + DEM.format(v=10) + ' ' + SEAT.format(v=10)
  + ' country_event = { id = tfrkphn.7742 days = 1 }',
  '정치력 §G+100§!\n안정도 §G+5%§!\n민중 지지도 §G+10§!\n민주당 협력도 §G+10§!\n확보 의석 §G+10§!\n사건 §Y찾아온 평등세상§!'),
]

EV = [
 (7740, '반찬가게', 'GFX_TFRKPHN_hp_7740', '쉬운 말로 이긴다',
  '방송국 대기실에서 대변인이 내민 원고는 열두 쪽이었다. 심상정은 그것을 반으로 접어 가방에 넣었다. 스무 해 남짓 전, 민주노동당 선대본부장 노회찬은 텔레비전 토론에서 오십 년 같은 판에 구운 삼겹살은 시커메진다는 한마디로 당 지지율을 끌어올렸다. 그 토론을 기억하는 사람은 아직 많았다.\n\n'
  '그날 밤 대담에서 대통령은 연동형 비례대표제라는 말을 한 번도 쓰지 않았다. 대신 동네 반찬가게 이야기를 했다. 가게가 둘뿐인 동네에서는 반찬이 아무리 짜도 둘 중 한 곳에서 사야 하고, 셋째 가게가 문을 열려 하면 두 집이 함께 건물주를 찾아간다고 했다. 사회자가 그게 선거법과 무슨 상관이냐고 묻자, 대통령은 웃으며 지금 국회가 그 동네라고 답했다.\n\n'
  '다음 날 아침 포털 검색어 첫 줄에 반찬가게가 올라왔다. 국민의당 대표는 기자들에게 셋째 가게가 바로 자기들이라고 말했고, 여론조사 회사들은 선거제도 개혁 찬성이 하룻밤 사이 여섯 점 올랐다고 발표했다. 원고를 쓴 대변인만 그 대담을 끝까지 보지 못했다. 자기 원고가 반으로 접히는 장면에서 텔레비전을 껐다고 했다.'),
 (7741, '열한 명', 'GFX_TFRKPHN_hp_7741', '정부 쪽에 선 사람들',
  '민주당 의원 열한 명이 연판장에 이름을 적은 곳은 의원회관 지하 식당이었다. 점심시간이 끝나 가는 때라 식당에는 그들과 설거지하는 직원 둘뿐이었다. 연판장은 한 장짜리였다. 당 지도부가 반대 당론을 정한 정부의 개혁 법안에, 표결 날 찬성표를 던지겠다는 내용이었다.\n\n'
  '열한 명 가운데 일곱은 초선이었다. 그들은 지난 지방선거에서 정의당 후보가 물러나 준 덕에 구청장과 시의원을 얻은 지역의 의원들이었다. 한 사람은 기자에게, 자기 지역 사람들이 이제 민주당과 정의당을 따로 생각하지 않는다고 말했다. 다른 한 사람은 끝내 이름을 밝히지 말아 달라고 했다.\n\n'
  '지도부는 징계를 말했다가 사흘 만에 거둬들였다. 열한 명을 다 징계하면 국회 과반이 무너지고, 그 책임이 고스란히 민주당에 돌아온다는 계산이었다. 그 주 금요일 법안은 백오십육 표로 통과했다. 대통령의 정무수석은 그날 저녁 열한 명에게 각각 전화를 걸었고, 열한 번 모두 같은 말로 시작했다.'),
 (7742, '찾아온 평등세상', 'GFX_TFRKPHN_hp_7742', '아니야, 엄마. 누나는 오늘 하루만 쉬어.',
  '"어머니, 오늘은 아드님이랑 오셨네요?"\n\n'
  '"얘가 공장에서 잘렸어요."\n\n'
  '"아이고, 엄마. 잘리긴 누가 잘려. 금요일에 쉰다니까."\n\n'
  '처음 어머니를 모시고 병원에 간 날, 영수는 수납 창구에서 졸지에 실업자가 됐다. 집에 가서 월급이 찍힌 통장까지 보여 드렸는데도 소용이 없었다. 세상에 어느 사장이 하루를 더 놀려 가며 월급을 똑같이 주느냐는 거였다.\n\n'
  '사실 영수도 그게 궁금했다. 그가 다니는 구로의 인쇄소에선 주4일제 시범 사업에 뽑혔다는 연락이 오자마자 사장이 못 하겠다고 나자빠졌다. 신청서에 도장을 찍은 것도 그 양반이었다. 그러던 양반이 요즘은 목요일만 되면 퇴근을 재촉한다. 금요일 새벽에 낚싯배를 타려면 저녁에 여수까지 내려가야 한단다.\n\n'
  '덕분에 영수도 누나한테 모처럼 큰소리를 쳤다. 그동안 고생 많았으니 이제부터 금요일엔 내가 엄마 모시고 다니겠다고.\n\n'
  '"그래 봐야 두 달이야. 우리도 다다음 달부터 금요일에 쉬어. 그때 가서 반반씩 하자."\n\n'
  '그게 벌써 일곱 달 전이었다.\n\n'
  '대만에서 돌아온 부대들에 새로 보급할 방탄복이 급하다고 했다. 누나는 군납 업체에서 방탄복에 어깨끈을 달았다. 처음엔 밀린 물량만 빼고 나면 된다더니 국방부에서 석 달 뒤에 받을 물량까지 이달 안에 달라고 하는 통에 요새는 토요일에도 출근했다.\n\n'
  '오늘은 웬일로 누나가 병원에 다 왔다. 연차를 하루 냈단다. 이왕 왔으니 엄마 좋아하는 데 가서 셋이 갈비나 뜯자고 했더니, 누나는 영수더러 잠바나 좀 벗어 보라고 했다. 그러고는 그걸 둘둘 말아 베고 대기실 긴 의자에 누워 버렸다.\n\n'
  '"너 지난주에 술 먹고 니 매형한테 전화했다며."\n\n'
  '"내가?"\n\n'
  '"나도 엄마 딸인데 가끔은 좀 들여다보라고 그랬다며."\n\n'
  '영수는 슬그머니 입을 다물었다. 누나가 이 병원에 어머니를 모시고 다닌 게 몇 년이더라. 그동안 누나한테서도 매형한테서도 그런 전화를 받은 적은 없었다.\n\n'
  '치료를 마치고 나온 어머니가 곤히 잠든 딸을 보더니 영수의 소매를 잡아당겼다.\n\n'
  '"쟤도 잘렸니?"'),
]

def fblock(f):
    fid, x, y, pre, icon, cost, nm, desc, eff, tt = f
    if isinstance(pre, str): pre = [[pre]]
    ps = ''.join('\t\tprerequisite = { ' + ' '.join(f'focus = {p}' for p in grp) + ' }\n' for grp in pre)
    return (f'\tfocus = {{\n\t\tid = TFRKPHN_sim_{fid}\t# tools/sim_mid\n\t\ticon = {icon}\n\t\tx = {x}\n\t\ty = {y}\n\t\tcost = {cost}\n{ps}'
            f'\t\tai_will_do = {{ factor = 1 }}\n\t\tcompletion_reward = {{\n\t\t\tcustom_effect_tooltip = TFRKPHN_sim_{fid}_tt\n'
            f'\t\t\thidden_effect = {{ {eff} {CLAMP} }}\n\t\t}}\n\t}}\n')

def focus():
    fp = R + 'common/national_focus/TFRKPHN_sim_focus.txt'
    s = open(fp, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in s else '\n'; s = s.replace('\r\n', '\n')
    s = re.sub(r'\tfocus = \{\n\t\tid = TFRKPHN_sim_\w+\t# tools/sim_mid\n.*?\n\t\}\n', '', s, flags=re.S)
    i = s.rindex('\n}')
    s = s[:i + 1] + ''.join(fblock(f) for f in F) + s[i + 1:]
    open(fp, 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))

def events():
    out = ['add_namespace = tfrkphn', '# [안내] tools/sim_mid/build.py 가 만든다. 심상정 트리 가운데 사건.']
    for n, t, pic, a, d in EV:
        assert len(d.replace('\n', '')) >= 450, (n, len(d))
        out.append(f'country_event = {{\n\tid = tfrkphn.{n}\n\ttitle = tfrkphn.{n}.t\n\tdesc = tfrkphn.{n}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n'
                   f'\toption = {{\n\t\tname = tfrkphn.{n}.a\n\t}}\n}}')
    open(R + 'events/TFRKPHN_sim_mid_events.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')

def loc():
    L = ['l_korean:', ' # [안내] tools/sim_mid/build.py 가 만든다. 이름은 사용자 계통도 그림, 설명과 사건 글은 Claude 초안.']
    L += [l.rstrip('\n') for l in open('/dev/stdin' if False else R + 'tools/sim_mid/m_restore.txt', encoding='utf-8')]
    for fid, x, y, pre, icon, cost, nm, desc, eff, tt in F:
        L += [f' TFRKPHN_sim_{fid}:0 "{esc(nm)}"', f' TFRKPHN_sim_{fid}_desc:0 "{esc(desc)}"', f' TFRKPHN_sim_{fid}_tt:0 "{esc(tt)}"']
    for n, t, pic, a, d in EV:
        L += [f' tfrkphn.{n}.t:0 "{esc(t)}"', f' tfrkphn.{n}.d:0 "{esc(d)}"', f' tfrkphn.{n}.a:0 "{esc(a)}"']
    txt = '\n'.join(L) + '\n'
    bad = {c for c in txt if not (('\uac00' <= c <= '\ud7a3') or ord(c) < 128 or c in '§£')}
    assert not bad, bad
    open(R + 'localisation/korean/TFRKPHN_sim_mid_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(txt)

if __name__ == '__main__':
    focus(); events(); loc(); print('ok')
