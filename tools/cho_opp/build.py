# -*- coding: utf-8 -*-
# [안내] 우공(조원진 계열) 줄기 보강 (사용자 2026-12-09 19시 36분 "2,3,4").
#  2) 우공 2026 지선 성적이 김진태 정부 「실제 민심」(TFRKPHN_kp_real)의 출발 값에 들어간다:
#     48 + (우공이 이긴 광역 수 TFRKPHN_jl_wg - 8) x 1.5 (30~60). 광장 열기(±10)는 원래대로 지선 결과 사건 7405 가 준다.
#     -> 「백사십 퍼센트」의 버팀/무너짐(실제 민심 35 이상, 또는 28 이상 + 광장 60 이상)까지 닿는다.
#  3) 정권 밖의 보수·청년·검찰 쪽 얼굴 셋 (실존 인물, 정권을 비판하는 발언만. 정권의 조치는 방송 출연 막기, 행사장 대관 취소 정도로):
#     7675 「배신자」 유승민 (조원진 정부, 새 헌법 30일 뒤) / 7676 「두 청년」 이준석 (새 헌법 200일 뒤)
#     7677 「증거」 한동훈 (김진태 또는 김문수 정부 90일 뒤)
#     선택이 실제 민심, 광장 열기, 안정도를 움직여 「백사십 퍼센트」와 김문수 국민투표(안정도)로 이어진다.
#  글은 Claude가 쓴 해라체. 국회 포격 장면은 건드리지 않는다.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('「', '"').replace('」', '"').replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 우공 줄기의 지선 연결과 정권 밖의 얼굴. tools/cho_opp/build.py 가 만든다.\n'
def cr(n): return f'if = {{ limit = {{ has_variable = TFRKPHN_cr }} add_to_variable = {{ TFRKPHN_cr = {n} }} clamp_variable = {{ var = TFRKPHN_cr min = 0 max = 100 }} }}'
def kp(n): return f'if = {{ limit = {{ has_variable = TFRKPHN_kp_real }} add_to_variable = {{ TFRKPHN_kp_real = {n} }} clamp_variable = {{ var = TFRKPHN_kp_real min = 0 max = 100 }} }}'

EV = {
 7675: ('배신자', 'GFX_TFRKPHN_ph_7105',
  '새 헌법이 공포되고 한 달이 지난 아침, 유승민이 국회 앞이 아니라 대구의 한 대학 강당에서 기자회견을 열었다. 국회 정문은 아직 바리케이드로 막혀 있었다. 그는 원고 없이 말했다.\n\n'
  '「저는 보수입니다. 보수는 헌법을 지키는 사람입니다. 국회에 전차를 보낸 정부를 보수라고 부를 수는 없습니다.」\n\n'
  '강당 밖에서는 태극기를 든 사람들이 한 단어를 되풀이해 외쳤다. 배신자. 십여 년 전 그 말이 처음 그에게 붙었을 때도 같은 도시였다. 그때는 원내대표 연설 하나로 그 말을 들었고, 이번에는 기자회견 하나로 들었다.\n\n'
  '청와대 홍보수석실에는 그날 오후 두 가지 안이 올라왔다. 방송사들에 유승민의 출연을 당분간 잡지 말라고 연락하는 안, 그리고 아무 연락도 하지 않는 안이었다. 앞의 안은 광장을 기쁘게 할 것이었다. 뒤의 안은 대구에서 보수의 목소리가 하나 더 커지는 것을 그냥 지켜보는 일이었다. 어느 쪽이든 그 도시의 저녁 뉴스는 그의 얼굴로 시작할 것이었다.',
  [('a', '방송 출연을 막는다', '', '광장 열기 §G+5§!\\n실제 민심 §R-2§! (숫자판이 있을 때)\\n후계 저울 김진태 쪽 §Y+2§!', f'{cr(5)} {kp(-2)} add_to_variable = {{ TFRKPHN_heir_adj = 2 }}'),
   ('b', '내버려 둔다', 'add_stability = -0.01', '보수 안의 반대 목소리가 커집니다\\n실제 민심 §G+1§! (숫자판이 있을 때)\\n후계 저울 김문수 쪽 §Y+2§!', f'{kp(1)} add_to_variable = {{ TFRKPHN_heir_adj = -2 }}')]),
 7676: ('두 청년', 'GFX_TFRKPHN_hp_7676',
  '서울의 한 대학 학생회가 토론회를 열었다. 제목은 청년은 무엇에 화가 났는가. 한쪽 자리에는 이준석이 앉았다. 다른 쪽 자리에는 해협에서 돌아온 스물여섯 살 전역병이 앉았다. 정착금을 받고 공공 주택에 들어간, 광장의 첫 줄에 서던 청년이었다.\n\n'
  '전역병은 전우의 이름 세 개를 불렀다. 「저는 이 사람들 대신 여기 있습니다. 잊지 않겠다고 했고, 갚겠다고 했습니다.」 이준석은 화면에 표를 띄웠다. 정착금 예산이 어디서 깎여 나왔는지 적은 표였다. 「갚는 건 좋습니다. 그런데 그 돈을 누구한테서 가져오는지는 말해야 공정하죠.」\n\n'
  '토론회는 인터넷으로 생중계될 예정이었다. 행사 이틀 전, 학교 측에 강당 대관을 다시 생각해 보라는 연락이 갔다는 소문이 돌았다. 정무수석실은 소문을 사실로 만들지 말지를 정해야 했다. 중계를 그대로 두면 청년 표가 둘로 갈리는 장면이 전국에 나간다. 막으면 갈리는 장면은 사라지고, 막았다는 사실만 남는다.',
  [('a', '중계를 그대로 둔다', '', '광장 열기 §R-3§!\\n실제 민심 §G+2§! (숫자판이 있을 때)\\n후계 저울 김문수 쪽 §Y+2§!', f'{cr(-3)} {kp(2)} add_to_variable = {{ TFRKPHN_heir_adj = -2 }}'),
   ('b', '강당 대관을 취소시킨다', '', '광장 열기 §G+3§!\\n실제 민심 §R-3§! (숫자판이 있을 때)\\n후계 저울 김진태 쪽 §Y+2§!', f'{cr(3)} {kp(-3)} add_to_variable = {{ TFRKPHN_heir_adj = 2 }}')]),
 7677: ('증거', 'GFX_TFRKPHN_hp_7677',
  '한동훈은 검사를 그만둔 뒤 법학전문대학원에서 형사소송법을 가르치고 있었다. 그날 강의 제목은 증거재판주의였다. 강의실에는 학생보다 기자가 더 많았다. 정부가 외국과 연결됐다는 단체들을 증거가 모이기 전에 명단에 올리고 있다는 보도가 나온 다음 주였다.\n\n'
  '그는 칠판에 형사소송법 조문 하나를 적었다. 사실의 인정은 증거에 의하여야 한다. 그리고 돌아서서 말했다. 「간첩은 잡아야 합니다. 그런데 증거 없이 잡으면, 다음엔 누구를 잡아도 증거가 필요 없어집니다.」 강의는 그 말 뒤로도 사십 분 더 이어졌지만 뉴스에 나간 것은 그 한 문장이었다.\n\n'
  '대통령실에서는 의견이 갈렸다. 같은 검찰 출신의 말이라 더 아프다는 쪽은 그의 공개 강연을 더 열지 못하게 하자고 했다. 같은 검찰 출신의 말이라 받아들이는 모습을 보이면 명단의 신뢰가 올라간다는 쪽은 명단 일부를 다시 심사하자고 했다. 두 안은 같은 날 오후 대통령 책상 위에 나란히 놓였다.',
  [('a', '명단 일부를 다시 심사한다', 'add_political_power = -50', '실제 민심 §G+3§! (숫자판이 있을 때)\\n안정도 §G+2%§!', f'{kp(3)}'),
   ('b', '공개 강연을 막는다', 'add_political_power = 25', '실제 민심 §R-2§! (숫자판이 있을 때)\\n안정도 §R-1%§!', f'{kp(-2)}')]),
}
STAB = {(7677, 'a'): 'add_stability = 0.02', (7677, 'b'): 'add_stability = -0.01'}

def build():
    ev = HDR + 'add_namespace = tfrkphn\n'
    L = ['l_korean:', ' # [안내] tools/cho_opp/build.py 가 만든다. Claude가 쓴 글.',
         ' TFRKPHN_jl_real_tt:0 "이 지방선거 성적은 뒤에 §Y김진태 정부의 실제 민심§! 출발 값이 됩니다 (8곳보다 많으면 오르고 적으면 내립니다)."']
    for eid, (t, pic, d, opts) in EV.items():
        assert len(d) >= 450, (eid, len(d))
        ev += f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
        for k, nm, eff, tt, hid in opts:
            e2 = ' '.join(x for x in [eff, STAB.get((eid, k), '')] if x)
            ev += (f'\toption = {{\n\t\tname = tfrkphn.{eid}.{k}\n' + (f'\t\t{e2}\n' if e2 else '') + f'\t\tcustom_effect_tooltip = tfrkphn.{eid}.{k}_tt\n'
                   f'\t\thidden_effect = {{ {hid} if = {{ limit = {{ has_variable = TFRKPHN_cr }} TFRKPHN_cr_refresh = yes }} if = {{ limit = {{ has_variable = TFRKPHN_kp_real }} TFRKPHN_kp_refresh = yes }} }}\n\t}}\n')
            L += [f' tfrkphn.{eid}.{k}:0 "{esc(nm)}"', f' tfrkphn.{eid}.{k}_tt:0 "{tt}"']
        ev += '}\n'
        L += [f' tfrkphn.{eid}.t:0 "{esc(t)}"', f' tfrkphn.{eid}.d:0 "{esc(d)}"']
    wr('events/TFRKPHN_cho_opp_events.txt', ev)
    wr('localisation/korean/TFRKPHN_cho_opp_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    wr('common/on_actions/TFRKPHN_cho_opp_on_actions.txt', HDR + '''on_actions = {
	on_weekly_KOR = {
		effect = {
			if = { limit = { has_country_flag = TFRKPHN_e21_cho has_country_flag = TFRKPHN_cho_new_const NOT = { has_country_flag = TFRKPHN_cho_removed } NOT = { has_country_flag = TFRKPHN_co_7675 } }
				set_country_flag = TFRKPHN_co_7675
				country_event = { id = tfrkphn.7675 days = 30 }
				country_event = { id = tfrkphn.7676 days = 200 }
			}
			if = { limit = { OR = { has_country_flag = TFRKPHN_kjt_pres has_country_flag = TFRKPHN_kmu_pres } NOT = { has_country_flag = TFRKPHN_cho2_end } NOT = { has_country_flag = TFRKPHN_co_7677 } }
				set_country_flag = TFRKPHN_co_7677
				country_event = { id = tfrkphn.7677 days = 90 }
			}
		}
	}
}
''')

def patch():
    # 2) 김진태 정부 실제 민심의 출발 값에 지선 성적
    p = R + 'common/on_actions/TFRKPHN_kjt_poll_on_actions.txt'; s = open(p, encoding='utf-8').read()
    a = '\t\t\t\tset_variable = { TFRKPHN_kp_show = 62 } set_variable = { TFRKPHN_kp_real = 48 }\n'
    if 'cho_opp 지선' not in s:
        assert s.count(a) == 1
        s = s.replace(a, a + '\t\t\t\tif = { limit = { has_variable = TFRKPHN_jl_wg } set_temp_variable = { kp_t = TFRKPHN_jl_wg } subtract_from_temp_variable = { kp_t = 8 } multiply_temp_variable = { kp_t = 1.5 } add_to_variable = { TFRKPHN_kp_real = kp_t } clamp_variable = { var = TFRKPHN_kp_real min = 30 max = 60 } round_variable = TFRKPHN_kp_real }\t# cho_opp 지선 성적 (tools/cho_opp/build.py)\n')
    open(p, 'w', encoding='utf-8', newline='\n').write(s)
    p = R + 'events/TFRKPHN_jo_local_events.txt'; s = open(p, encoding='utf-8').read()
    a = '\t\tcustom_effect_tooltip = TFRKPHN_ally_tt\n\t\thidden_effect = { TFRKPHN_ally_apply = yes }\n'
    if 'TFRKPHN_jl_real_tt' not in s:
        i = s.index('id = tfrkphn.7405'); j = s.index(a, i)
        s = s[:j] + '\t\tcustom_effect_tooltip = TFRKPHN_jl_real_tt\t# cho_opp\n' + s[j:]
    open(p, 'w', encoding='utf-8', newline='\n').write(s)

if __name__ == '__main__':
    build(); patch(); print('ok')
