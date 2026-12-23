# -*- coding: utf-8 -*-
# [안내] 홍준표 정부 계열(홍준표 -> 이인제 / 오세훈): 2026 지선과 2028 총선을 심상정·안철수 루트처럼 (사용자 2026-12-09 16시 35분 "2번으로").
#  1) 2026 지선(홍준표 정부 연동, TFRKPHN_l6_hong_link)이 끝나면 7655 「중간평가」: 여당이 이긴 광역 수(TFRKPHN_l6_wins / 16)로 성적.
#     압승 10곳 이상 / 선전 7~9 / 패배 4~6 / 참패 3 이하.
#     재보궐 5석 국민의힘 4/3/1/0, 국민의힘 당내 불만(수도권 소장파, TFRKPHN_hg_rift, 처음 20) -15/-5/+15/+35, 안정도 +5/+2/-2/-5%,
#     총선 기반 TFRKPHN_hg_base = 이긴 광역 수.
#  2) 당내 불만: 매주 -0.25. 60 넘으면 7656 「수도권의 의원총회」, 85 넘으면 7657 「세 장의 탈당계」(김재섭, 구자룡, 박정훈. 천하람은 korea.353에서 먼저 나가 개혁신당 원내대표가 됐다. 비례는 탈당하면 의원직을 잃으므로 지역구 의원만. 2028 총선 -8석).
#  3) 2028 총선(이인제 TFRKPHN_lge28_run / 오세훈 TFRKPHN_ge28_run)에 TFRKPHN_hg_ge 를 더한다:
#     (지선 기반 - 8) x 1.5 - (불만 40 초과분) x 0.3 - (탈당이면 8). 이인제 쪽은 최소 160석 규칙이 그대로 남는다 (2026-12-09).
#  4) 「대한민국의 민심」 탭 설명 끝에 당내 불만 줄.
#  글은 Claude가 쓴 해라체. 다시 돌려도 된다.
import os, re, glob
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('「', '"').replace('」', '"').replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 홍준표 정부 계열 2026 지선과 2028 총선. tools/hong_le26/build.py 가 만든다.\n'
V = 'TFRKPHN_hg_'
CL = f'clamp_variable = {{ var = {V}rift min = 0 max = 100 }}'
# (번호, 하한, 이름, 재보궐 국민의힘 몫, 불만, 안정도)
GR = [(4, 9.5, '압승', 4, -15, 0.05), (3, 6.5, '선전', 3, -5, 0.02), (2, 3.5, '패배', 1, 15, -0.02), (1, -1, '참패', 0, 35, -0.05)]

def effects():
    s = HDR + 'TFRKPHN_hg_le26_grade = {\n'
    for i, (n, lo, *_) in enumerate(GR):
        kw = 'if' if i == 0 else 'else_if'
        s += f'\t{kw} = {{ limit = {{ check_variable = {{ TFRKPHN_l6_wins > {lo} }} }} set_variable = {{ {V}g = {n} }} }}\n' if lo >= 0 else f'\telse = {{ set_variable = {{ {V}g = {n} }} }}\n'
    s += f'\tset_variable = {{ {V}base = TFRKPHN_l6_wins }}\n}}\n'
    s += f'TFRKPHN_hg_le26_apply = {{\n\tif = {{ limit = {{ NOT = {{ has_variable = {V}rift }} }} set_variable = {{ {V}rift = 20 }} }}\n'
    for n, lo, nm, ppp, rift, st in GR:
        s += (f'\tif = {{ limit = {{ check_variable = {{ {V}g = {n} }} }}\n'
              f'\t\tadd_to_variable = {{ KOR_NatAsm_PPP_seats = {ppp - 3} }} add_to_variable = {{ KOR_NatAsm_DP_seats = {3 - ppp} }}\n'
              f'\t\tadd_to_variable = {{ {V}rift = {rift} }}\n\t}}\n')
    s += ('\tclamp_variable = { var = KOR_NatAsm_PPP_seats min = 0 max = 300 } clamp_variable = { var = KOR_NatAsm_DP_seats min = 0 max = 300 }\n'
          f'\t{CL}\n\tKOR_rerender_NatAsm = yes\n}}\n')
    # 2028 총선에 더할 값
    s += f'''TFRKPHN_hg_ge_calc = {{
	set_variable = {{ {V}ge = 0 }}
	if = {{ limit = {{ has_variable = {V}base }}
		set_variable = {{ {V}ge = {V}base }} subtract_from_variable = {{ {V}ge = 8 }} multiply_variable = {{ {V}ge = 1.5 }}
	}}
	if = {{ limit = {{ has_variable = {V}rift check_variable = {{ {V}rift > 40 }} }}
		set_temp_variable = {{ hg_t = {V}rift }} subtract_from_temp_variable = {{ hg_t = 40 }} multiply_temp_variable = {{ hg_t = 0.3 }} subtract_from_variable = {{ {V}ge = hg_t }}
	}}
	if = {{ limit = {{ has_country_flag = TFRKPHN_hg_split }} subtract_from_variable = {{ {V}ge = 8 }} }}
	if = {{ limit = {{ has_variable = TFRKPHN_nx_adj }} add_to_variable = {{ {V}ge = TFRKPHN_nx_adj }} }}	# le_next 차기 주자
	if = {{ limit = {{ has_variable = TFRKPHN_dp_arc }} add_to_variable = {{ {V}ge = TFRKPHN_dp_arc }} }}	# hong_opp 마지막 원내 협상
	if = {{ limit = {{ has_variable = TFRKPHN_riv }} set_temp_variable = {{ rv_t = TFRKPHN_riv }} subtract_from_temp_variable = {{ rv_t = 50 }} multiply_temp_variable = {{ rv_t = 0.2 }} add_to_variable = {{ {V}ge = rv_t }} }}	# rival 대결 저울
	round_variable = {V}ge
}}
'''
    wr('common/scripted_effects/TFRKPHN_hong_le26_scripted_effects.txt', s)
    # 이인제, 오세훈 총선 계산에 한 줄씩 (빌더가 저장소에 없어 직접 고친다)
    for f, var in [('TFRKPHN_lee_ge2028_scripted_effects.txt', 'TFRKPHN_lge28'), ('TFRKPHN_oh_ge2028_scripted_effects.txt', 'TFRKPHN_ge28')]:
        p = R + 'common/scripted_effects/' + f; t = open(p, encoding='utf-8').read()
        t = ''.join(l for l in t.splitlines(True) if '# hong_le26' not in l)
        a = f'\tadd_to_variable = {{ {var} = {var}_bonus }}\n'
        assert t.count(a) == 1, f
        t = t.replace(a, a + f'\tTFRKPHN_hg_ge_calc = yes add_to_variable = {{ {var} = {V}ge }}\t# hong_le26 지선 기반과 당내 불만 (tools/hong_le26/build.py)\n')
        open(p, 'w', encoding='utf-8', newline='\n').write(t)

def on_actions():
    wr('common/on_actions/TFRKPHN_hong_le26_on_actions.txt', HDR + f'''on_actions = {{
	on_weekly_KOR = {{
		effect = {{
			if = {{ limit = {{ has_country_flag = TFRKPHN_l6_hong_link has_country_flag = TFRKPHN_l6_done NOT = {{ has_country_flag = TFRKPHN_hg_le26_done }} }}
				set_country_flag = TFRKPHN_hg_le26_done
				TFRKPHN_hg_le26_grade = yes
				country_event = {{ id = tfrkphn.7655 days = 2 }}
			}}
			if = {{ limit = {{ has_variable = {V}rift has_government = conservative }}
				add_to_variable = {{ {V}rift = -0.25 }}
				{CL}
				if = {{ limit = {{ check_variable = {{ {V}rift > 59.5 }} NOT = {{ has_country_flag = TFRKPHN_hg_rift_blame }} }}
					set_country_flag = TFRKPHN_hg_rift_blame
					country_event = {{ id = tfrkphn.7656 days = 3 }}
				}}
				if = {{ limit = {{ check_variable = {{ {V}rift > 84.5 }} NOT = {{ has_country_flag = TFRKPHN_hg_split }} }}
					set_country_flag = TFRKPHN_hg_split
					country_event = {{ id = tfrkphn.7657 days = 5 }}
				}}
			}}
		}}
	}}
}}
''')

D0 = ('지방선거 다음 날 아침, 청와대 정무수석실 칠판에는 숫자 두 줄이 적혔다. 위 줄은 광역단체장, 아래 줄은 같은 날 치른 국회의원 재보궐선거 다섯 석이었다. 국민의힘이 이긴 광역단체장은 열여섯 곳 가운데 [?TFRKPHN_l6_wins|0]곳이었다.\n\n'
      '[TFRKPHN_hg_le26_dt]\n\n'
      '대통령은 아침 회의에 들어오자마자 칠판부터 보았다. 지역 지지도 지도를 펴 놓고 이긴 곳과 진 곳을 하나씩 짚었다. 숫자를 다 본 뒤에야 의자에 앉았다. 정무수석은 지역별 득표율 표를 따로 뽑아 대통령 앞에 놓았다. 대통령은 표를 넘기지 않고 맨 위 서울 칸만 손가락으로 두 번 두드렸다. 「광역은 사 년짜리고, 국회 다섯 석은 내일부터 표다. 그리고 이 숫자는 이 년 뒤 총선에서 그대로 다시 나온다.」')
G_TXT = {
 4: '압승이었다. 출구조사가 뜨자 국민의힘 상황실에서 박수가 한참 이어졌다. 재보궐 다섯 석 가운데 넷을 가져갔다. 전쟁을 이끈 정부에 대한 중간평가라는 말은 하룻밤 사이에 승전 정부에 대한 재신임이라는 말로 바뀌었다. 공천 불만을 말하던 수도권 의원들도 그날은 축하 화환부터 보냈다.',
 3: '선전이었다. 영남과 강원은 지켰고 수도권은 반쯤 내줬다. 재보궐에서는 세 석을 건졌다. 당 지도부는 이겼다고 했고, 수도권 의원들은 이긴 게 아니라 덜 진 것이라고 했다. 두 말 모두 틀리지 않았다.',
 2: '패배였다. 지도에 빨간색은 영남과 강원에만 남았다. 재보궐에서는 한 석만 건졌다. 수도권 의원들 사이에서 영남 공천표가 당을 집어삼키고 있다는 말이 처음으로 기자들 앞에서 나왔다. 청와대는 그날 논평을 내지 않았다.',
 1: '참패였다. 출구조사 화면에서 빨간색은 대구와 경북 언저리에만 남았다. 재보궐 다섯 석도 하나도 건지지 못했다. 야당은 승전 정부의 시효가 끝났다는 논평을 냈다. 그날 밤 수도권 의원 열 명이 여의도의 한 식당에서 따로 모였다는 기사가 다음 날 아침 나왔다.',
}
TT = {4: '재보궐 §G국민의힘 4석§!, 민주당 1석\\n국민의힘 당내 불만 §G-15§!, 안정도 §G+5%§!',
      3: '재보궐 §G국민의힘 3석§!, 민주당 2석\\n국민의힘 당내 불만 §G-5§!, 안정도 §G+2%§!',
      2: '재보궐 국민의힘 1석, §R민주당 4석§!\\n국민의힘 당내 불만 §R+15§!, 안정도 §R-2%§!',
      1: '재보궐 §R국민의힘 0석§!, 민주당 5석\\n국민의힘 당내 불만 §R+35§!, 안정도 §R-5%§!'}

EV = {
 7656: ('수도권의 의원총회',
  '의원총회는 비공개로 시작해 한 시간 만에 고성이 문밖으로 새어 나왔다. 목소리를 높인 쪽은 윤상현 의원을 비롯한 수도권 의원들이었다. 「공천표를 보십시오. 영남 현역은 다 살고, 수도권은 낙하산입니다. 그러니 서울에서 집니다.」\n\n'
  '도봉에서 올라온 초선 김재섭 의원은 다른 말을 보탰다. 이십 대와 삼십 대가 당을 떠나는 속도를 그린 표였다. 영남 중진들은 듣지 않았다. 전쟁에서 이긴 당이 왜 수도권 눈치를 봐야 하느냐고 했다. 두 쪽 모두 같은 것을 요구했다. 누군가는 책임을 져야 한다.\n\n'
  '대통령은 그날 저녁 원내대표 윤재옥과 당 대표 이준석을 불렀다. 한 사람은 대구 사람이었고, 다른 한 사람은 서울 노원에서 세 번 떨어진 사람이었다. 대통령은 두 사람에게 같은 질문을 했다. 「뭘 내주면 수습이 되노.」 두 사람의 대답은 달랐다. 윤재옥은 수도권에 공천 몫을 떼어 주자고 했고, 이준석은 공천 시험 점수표를 다시 꺼내 보였다. 대통령은 두 사람 말을 다 듣고 나서도 한참 결재판을 덮지 않았다.',
  [('a', '수도권에 공천 몫을 늘린다', 'add_stability = -0.01 add_political_power = -30', '국민의힘 당내 불만 §G-25§!\\n안정도 §R-1%§! (영남 중진의 반발)', -25, ''),
   ('b', '지도부를 바꾼다', 'add_stability = -0.03 add_political_power = -50', '국민의힘 당내 불만 §G-30§!', -30, ''),
   ('c', '버틴다', 'add_political_power = 25', '국민의힘 당내 불만 §R+10§!', 10, '')]),
 7657: ('세 장의 탈당계',
  '아침 아홉 시, 국회 정당 업무 창구에 국민의힘 탈당계 세 장이 한꺼번에 접수되었다. 김재섭, 구자룡, 박정훈. 도봉과 양천, 송파에서 당선된 초선들이었다.\n\n'
  '셋은 함께 회견을 열었다. 승전 정부의 당이 영남의 당이 되는 동안 수도권과 젊은 표를 버렸다고 했다. 천하람이 먼저 나가 세운 개혁신당으로 가겠다고 했고, 다음 총선에서 국민의힘 후보와 수도권 곳곳에서 맞붙겠다고 했다. 이준석 대표는 그날 아무 말도 하지 않았다. 기자들은 그 침묵을 두고 하루 종일 기사를 썼다.\n\n'
  '정무수석실 칠판에서 국민의힘 칸의 숫자가 셋 줄었다. 담당 행정관은 2028 총선 수도권 지역구 표를 꺼내 셋의 이름이 적힌 칸 옆에 빨간 줄을 그었다. 줄은 생각보다 길었다.\n\n그날 오후 대통령은 정무수석에게 짧게 물었다. 「셋이 나가면 표가 몇 개 빠지노.」 정무수석은 지난 지선의 수도권 득표율 표를 펴서 계산을 시작했다. 계산이 끝나기 전에 대통령은 이미 다음 일정으로 나가고 있었다.',
  [('a', '빨간 줄이 길었다.', 'add_stability = -0.03', '§R김재섭, 구자룡, 박정훈 의원이 탈당합니다§!: 국민의힘 -3석, 무소속 +3석\\n2028 총선에서 국민의힘 §R-8석§!\\n당내 불만은 §Y50§!으로', 0,
    f'add_to_variable = {{ KOR_NatAsm_PPP_seats = -3 }} add_to_variable = {{ KOR_NatAsm_Ind_seats = 3 }} set_variable = {{ {V}rift = 50 }} KOR_rerender_NatAsm = yes')]),
}
PIC = {7655: 'GFX_TFRKPHN_ph_7113', 7656: 'GFX_TFRKPHN_ph_7105', 7657: 'GFX_TFRKPHN_hp_7657'}

def events():
    ev = HDR + 'add_namespace = tfrkphn\n'
    ev += ('country_event = {\n\tid = tfrkphn.7655\n\ttitle = tfrkphn.7655.t\n\tdesc = tfrkphn.7655.d\n\tpicture = ' + PIC[7655] +
           '\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {\n\t\tname = tfrkphn.7655.a\n')
    for n, lo, nm, ppp, rift, st in GR:
        ev += f'\t\tif = {{ limit = {{ check_variable = {{ {V}g = {n} }} }} add_stability = {st} custom_effect_tooltip = TFRKPHN_hg_le26_tt{n} }}\n'
    ev += '\t\tcustom_effect_tooltip = TFRKPHN_hg_le26_base_tt\n\t\thidden_effect = { TFRKPHN_hg_le26_apply = yes }\n\t}\n}\n'
    for eid, (t, d, opts) in EV.items():
        ev += f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = {PIC[eid]}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
        for k, nm, eff, tt, rift, hid in opts:
            ev += (f'\toption = {{\n\t\tname = tfrkphn.{eid}.{k}\n\t\t{eff}\n\t\tcustom_effect_tooltip = tfrkphn.{eid}.{k}_tt\n'
                   f'\t\thidden_effect = {{ add_to_variable = {{ {V}rift = {rift} }} {hid} {CL} }}\n\t}}\n')
        ev += '}\n'
    wr('events/TFRKPHN_hong_le26_events.txt', ev)
    L = ['l_korean:', ' # [안내] tools/hong_le26/build.py 가 만든다. Claude가 쓴 글.',
         ' tfrkphn.7655.t:0 "중간평가"', f' tfrkphn.7655.d:0 "{esc(D0)}"', ' tfrkphn.7655.a:0 "이 숫자는 다시 나온다."',
         ' TFRKPHN_hg_le26_base_tt:0 "2028 총선 기반: 이긴 광역단체장 §Y[?TFRKPHN_hg_base|0]곳§! (8곳보다 많으면 총선 의석이 늘고, 적으면 줍니다)"']
    for n in G_TXT:
        L += [f' TFRKPHN_hg_le26_d{n}:0 "{esc(G_TXT[n])}"', f' TFRKPHN_hg_le26_tt{n}:0 "{TT[n]}"']
    for eid, (t, d, opts) in EV.items():
        L += [f' tfrkphn.{eid}.t:0 "{esc(t)}"', f' tfrkphn.{eid}.d:0 "{esc(d)}"']
        for k, nm, eff, tt, *_ in opts:
            L += [f' tfrkphn.{eid}.{k}:0 "{esc(nm)}"', f' tfrkphn.{eid}.{k}_tt:0 "{tt}"']
    L += [' TFRKPHN_hg_rift_s0:0 ""', ' TFRKPHN_hg_rift_s1:0 "§G잠잠§!"', ' TFRKPHN_hg_rift_s2:0 "§Y술렁임§!"', ' TFRKPHN_hg_rift_s3:0 "§O책임론§!"', ' TFRKPHN_hg_rift_s4:0 "§R분열 직전§!"']
    wr('localisation/korean/TFRKPHN_hong_le26_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    sl = HDR + 'defined_text = {\n\tname = TFRKPHN_hg_le26_dt\n'
    for n in G_TXT:
        sl += f'\ttext = {{ trigger = {{ check_variable = {{ {V}g = {n} }} }} localization_key = TFRKPHN_hg_le26_d{n} }}\n'
    sl += '}\n'
    sl += ('defined_text = {\n\tname = TFRKPHN_hg_rift_line\n'
           f'\ttext = {{ trigger = {{ NOT = {{ has_variable = {V}rift }} }} localization_key = TFRKPHN_hg_rift_none }}\n'
           '\ttext = { localization_key = TFRKPHN_hg_rift_show }\n}\n'
           'defined_text = {\n\tname = TFRKPHN_hg_rift_state\n'
           f'\ttext = {{ trigger = {{ check_variable = {{ {V}rift > 84.5 }} }} localization_key = TFRKPHN_hg_rift_s4 }}\n'
           f'\ttext = {{ trigger = {{ check_variable = {{ {V}rift > 59.5 }} }} localization_key = TFRKPHN_hg_rift_s3 }}\n'
           f'\ttext = {{ trigger = {{ check_variable = {{ {V}rift > 39.5 }} }} localization_key = TFRKPHN_hg_rift_s2 }}\n'
           '\ttext = { localization_key = TFRKPHN_hg_rift_s1 }\n}\n')
    wr('common/scripted_localisation/TFRKPHN_hong_le26_scripted_loc.txt', sl)

# 「대한민국의 민심」 탭 설명 끝에 당내 불만 줄 (원래 글은 그대로, 가장 나중에 읽히는 글을 찾아 덮는다)
def minsim_desc():
    key = 'TFRKPHN_hong_minsim_category_desc'
    out = 'zzzzzzzzzzzzzzzzzz_TFRKPHN_hong_le26_l_korean.yml'
    fs = sorted(glob.glob(R + 'localisation/korean/*.yml')) + sorted(glob.glob(R + 'localisation/korean/replace/*.yml'), key=lambda x: (len(os.path.basename(x).split('_')[0]), os.path.basename(x)))
    v = None
    for f in fs:
        if f.endswith(out): continue
        m = re.search(r'^ ' + key + r':\d? "(.*)"\s*$', open(f, encoding='utf-8-sig', errors='ignore').read(), re.M)
        if m: v = m.group(1)
    v += '[TFRKPHN_hg_rift_line]'
    wr('localisation/korean/replace/' + out,
       'l_korean:\n # [안내] tools/hong_le26/build.py 가 만든다. 「대한민국의 민심」 탭 설명 끝에 국민의힘 당내 불만 줄.\n'
       f' {key}:0 "{v}"\n TFRKPHN_hg_rift_none:0 ""\n'
       ' TFRKPHN_hg_rift_show:0 "\\n\\n§Y국민의힘 당내 불만§! [?TFRKPHN_hg_rift|0] / 100  [TFRKPHN_hg_rift_state]\\n§g수도권 소장파의 불만입니다. 지선 성적으로 움직이고 매주 조금씩 가라앉습니다. 60을 넘으면 책임론, 85를 넘으면 탈당이 나옵니다. 2028 총선 의석을 깎습니다.§!"\n', bom=True)

if __name__ == '__main__':
    effects(); on_actions(); events(); minsim_desc(); print('ok')
