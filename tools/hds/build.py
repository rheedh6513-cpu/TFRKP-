# -*- coding: utf-8 -*-
# 한덕수 (사용자 2026-12-10 14시 52~54분 "한덕수는 넣을만한듯", "윤석열은 경선 때 높은 표 받았다 쳐도 한덕수는 다르니").
#  이 모드에서는 2022년에 홍준표가 이겼으므로 윤석열 정부와 그 총리 경력은 없는 세계다. 12·3 과 겹치는 자리에는 넣지 않는다 (현실 재판이 파기환송심 진행 중).
#  실제 경력에서 나온 역할만: 노무현 정부 국무총리, 한미 FTA 체결지원위원장, 주미대사, 한국무역협회장. 양쪽 정부를 거친 관료.
#  우원식 정부(헌정회복연대, 여러 당의 연정)의 전쟁 국채 특사로 한 번 나온다: 7783 「채권단의 방」 (우원식 취임 약 100일 뒤, 패전의 계산서 40일 뒤).
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
N = 7783
T = '채권단의 방'
D = ('패전의 계산서가 신문에 실린 지 한 달 남짓 지나, 우원식 대통령은 은퇴한 지 오래인 관료 한 사람을 청사로 불렀다. 한덕수였다. 그는 노무현 정부에서 국무총리를 지냈고, 한미 자유무역협정을 매듭짓는 일을 맡았고, 그 뒤에는 주미대사와 무역협회장을 거쳤다. 어느 한 당의 사람이라고 부르기 어려운 이력이었다. 헌정회복연대의 장관들 가운데 그를 반대한 사람은 없었고, 크게 반긴 사람도 없었다.\n\n'
     '대통령이 맡긴 일은 하나였다. 전쟁 동안 찍은 국채의 만기를 늦추고 이자를 낮추는 협상이었다. 채권단의 맨 앞에는 태평양방위조약기구 회원국의 은행들이 있었다. 그들은 한국이 패전한 나라이고, 정부가 여러 당의 연정이라 언제 무너질지 모른다는 이유로 높은 이자를 요구했다.\n\n'
     '그는 도쿄에서 삼 주를 보냈다. 밤마다 서울로 보낸 보고서는 짧았다. 오늘 상대가 무엇을 원했고, 우리가 무엇을 내주지 않았는지만 적혀 있었다. 셋째 주 금요일, 그는 마지막 안을 들고 돌아왔다. 만기는 십 년 늦춰지지만 그 대가로 공기업 지분 일부를 담보로 내놓아야 했다. 국무회의에서 그는 이 안이 지금 받을 수 있는 가장 나은 안이라고 말했다. 더 버티면 더 나은 안이 올 수도 있지만, 그사이 정부가 버틸 수 있을지는 자기가 답할 수 있는 문제가 아니라고 했다.')
OPT = [('지금 서명한다', '안정도 §G+3%§!\n정치력 §R-50§!', 'add_stability = 0.03 add_political_power = -50'),
       ('한 번 더 돌려보낸다', '정치력 §G+30§!\n안정도 §R-2%§!', 'add_political_power = 30 add_stability = -0.02')]

def build():
    assert len(D.replace('\n', '')) >= 450
    ev = (f'add_namespace = tfrkphn\n# [안내] tools/hds/build.py 가 만든다.\ncountry_event = {{\n\tid = tfrkphn.{N}\n\ttitle = tfrkphn.{N}.t\n\tdesc = tfrkphn.{N}.d\n'
          f'\tpicture = GFX_TFRKPHN_ph_7057\n\tis_triggered_only = yes\n\tfire_only_once = yes\n')
    for i, (nm, tt, eff) in enumerate(OPT):
        k = 'ab'[i]; ev += f'\toption = {{\n\t\tname = tfrkphn.{N}.{k}\n\t\tcustom_effect_tooltip = tfrkphn.{N}.{k}_tt\n\t\thidden_effect = {{ {eff} }}\n\t}}\n'
    open(R + 'events/TFRKPHN_hds_events.txt', 'w', encoding='utf-8', newline='\n').write(ev + '}\n')
    oa = ('# [안내] tools/hds/build.py 가 만든다.\non_actions = {\n\ton_weekly_KOR = {\n\t\teffect = {\n'
          f'\t\t\tif = {{ limit = {{ has_country_flag = TFRKPHN_woo_pres NOT = {{ has_country_flag = TFRKPHN_hds_{N} }} NOT = {{ has_country_flag = TFRKPHN_woo_ended }} }} set_country_flag = TFRKPHN_hds_{N} country_event = {{ id = tfrkphn.{N} days = 100 }} }}\n'
          '\t\t}\n\t}\n}\n')
    open(R + 'common/on_actions/TFRKPHN_hds_on_actions.txt', 'w', encoding='utf-8', newline='\n').write(oa)
    L = ['l_korean:', ' # [안내] tools/hds/build.py 가 만든다. 한덕수는 실제 경력(노무현 정부 총리, 한미 FTA, 주미대사, 무역협회장)으로만.',
         f' tfrkphn.{N}.t:0 "{T}"', f' tfrkphn.{N}.d:0 "{esc(D)}"']
    for i, (nm, tt, eff) in enumerate(OPT):
        k = 'ab'[i]; L += [f' tfrkphn.{N}.{k}:0 "{nm}"', f' tfrkphn.{N}.{k}_tt:0 "{esc(tt)}"']
    txt = '\n'.join(L) + '\n'
    bad = {c for c in txt if not (('\uac00' <= c <= '\ud7a3') or ord(c) < 128 or c in '§£')}
    assert not bad, bad
    open(R + 'localisation/korean/TFRKPHN_hds_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(txt)

if __name__ == '__main__':
    build(); print('ok')
