# -*- coding: utf-8 -*-
# [안내] 우공 후계 엔딩 갈래 시험 (사용자 2026-12-09 20시 33분 "1,2 하고").
#  콘솔에서 event tfrkphn.77NN 를 치면 그 갈래의 수치를 맞추고 우공 트리를 불러, 갈림길 사건을 바로 띄운다.
#  대아대전 승리 조건은 TFRKPHN_gaw_end_test 로 연다. 한 판에 하나씩만 쓰는 것을 권한다.
#   김진태 (「백사십 퍼센트」 7180 을 띄움)
#    7720 겨울         실제 민심 45, 광장 50 -> 「인터넷부터 끊는다」
#    7721 식물 대통령   실제 민심 30, 광장 65 -> 「인터넷부터 끊는다」
#    7722 법대로       실제 민심 56          -> 「재검표를 명령한다」
#    7723 걸어서       실제 민심 25, 광장 40 -> 「발포 명령을 내리지 않는다」
#    7724 남은 광장     실제 민심 25, 광장 70 -> 「발포 명령을 내리지 않는다」
#   김문수 (대통령제 국민투표 7291 을 띄움)
#    7725 네 번째 압승  예상 득표 55, 노동자 50, 광장 40, 나랏빚 30
#    7726 야인         예상 득표 55, 노동자 50, 광장 65
#    7727 인정         예상 득표 40, 노동자 45, 광장 40, 나랏빚 30
#    7728 승복         예상 득표 40, 노동자 45, 광장 65, 나랏빚 30
#    7729 알바니아식    예상 득표 40, 노동자 45, 광장 40, 나랏빚 90
#    7730 폴란드식      예상 득표 55, 노동자 25, 광장 65
#    7731 둥근 탁자(승) 칠판, 노동자 72, 나랏빚 30 (둥근 탁자에서 강경파 자리 없음 -> 78)
#    7732 둥근 탁자(패) 칠판, 노동자 62, 나랏빚 30
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)

CLR = ' '.join(f'clr_country_flag = TFRKPHN_{f}' for f in
               ['kjt_hold_path', 'kjt_fall_path', 'kjt_puppet_path', 'kjt_law_path', 'kjt_line_cut', 'cho2_end',
                'kmu_hold_path', 'kmu_fall_path', 'kmu_yain_path', 'kmu_ml_path', 'kmu_alb_path', 'kmu_dem_path', 'kmu_chalk', 'kmu_ml_signed'])
BASE = ('set_country_flag = TFRKPHN_e21_cho set_country_flag = TFRKPHN_gaw_end_test set_country_flag = TFRKPHN_cho_new_const '
        'load_focus_tree = { tree = TFRKPHN_cho_tree keep_completed = no } ')
KJT = (BASE + 'set_country_flag = TFRKPHN_kjt_pres set_country_flag = TFRKPHN_kp_init clr_country_flag = TFRKPHN_kmu_pres '
       'unlock_national_focus = TFRKPHN_cho_21 unlock_national_focus = TFRKPHN_cho_26 unlock_national_focus = TFRKPHN_cho_q4 unlock_national_focus = TFRKPHN_cho_q8 unlock_national_focus = TFRKPHN_cho_27 ')
KMU = (BASE + 'set_country_flag = TFRKPHN_kmu_pres set_country_flag = TFRKPHN_kv_init clr_country_flag = TFRKPHN_kjt_pres '
       'unlock_national_focus = TFRKPHN_cho_k21 unlock_national_focus = TFRKPHN_cho_k26 unlock_national_focus = TFRKPHN_cho_r4 unlock_national_focus = TFRKPHN_cho_r8 unlock_national_focus = TFRKPHN_cho_k27 ')
def kjt(real, cr, show=70): return f'{KJT}set_variable = {{ TFRKPHN_kp_real = {real} }} set_variable = {{ TFRKPHN_kp_show = {show} }} set_variable = {{ TFRKPHN_cr = {cr} }} TFRKPHN_kp_refresh = yes country_event = tfrkphn.7180'
def kmu(vote, labor, cr, debt, extra=''): return (f'{KMU}{extra} set_variable = {{ TFRKPHN_kv_vote = {vote} }} set_variable = {{ TFRKPHN_kv_labor = {labor} }} '
                                                  f'set_variable = {{ TFRKPHN_cr = {cr} }} set_variable = {{ TFRKPHN_kb_debt = {debt} }} TFRKPHN_kv_refresh = yes country_event = tfrkphn.7291')
CASES = {
 7720: kjt(45, 50), 7721: kjt(30, 65), 7722: kjt(56, 50), 7723: kjt(25, 40), 7724: kjt(25, 70),
 7725: kmu(55, 50, 40, 30), 7726: kmu(55, 50, 65, 30), 7727: kmu(40, 45, 40, 30), 7728: kmu(40, 45, 65, 30),
 7729: kmu(40, 45, 40, 90), 7730: kmu(55, 25, 65, 30),
 7731: kmu(55, 72, 40, 30, 'set_country_flag = TFRKPHN_kmu_chalk'), 7732: kmu(55, 62, 40, 30, 'set_country_flag = TFRKPHN_kmu_chalk'),
}

if __name__ == '__main__':
    ev = '# [안내] 우공 후계 엔딩 갈래 시험 사건. 콘솔에서 event tfrkphn.7720 ~ 7732. tools/debug_route/build.py 가 만든다.\nadd_namespace = tfrkphn\n'
    for eid, eff in CASES.items():
        ev += f'country_event = {{\n\tid = tfrkphn.{eid}\n\thidden = yes\n\tis_triggered_only = yes\n\timmediate = {{\n\t\t{CLR}\n\t\t{eff}\n\t\tmark_focus_tree_layout_dirty = yes\n\t}}\n}}\n'
    wr('events/TFRKPHN_debug_route_events.txt', ev)
    print('ok')
