# 국회 탭: 민주당이 해산된 뒤 민주계 의원들이 무소속으로 당선된 국회(깃발 TFRKPHN_dpk_indbloc)에서는
# 민주당계 줄이 「민주계 무소속 연대」로, 민주당 마크 대신 무소속 마크로 나온다
# (2026-12-04 사용자 "이거 무소속으로 안뜨고 민주당으로 뜸"). 신민당이 서면(TFRKPHN_snd_formed) 신민당이 먼저다.
# 다시 돌려도 된다 (# natasm_ind 표시).
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# natasm_ind'
IND = 'has_country_flag = TFRKPHN_dpk_indbloc NOT = { has_country_flag = TFRKPHN_snd_formed }'
def rk(p): return open(R + p, 'rb').read().decode('utf-8-sig')
def keep(p, s):
    raw = open(R + p, 'rb').read()
    open(R + p, 'wb').write((b'\xef\xbb\xbf' if raw[:3] == b'\xef\xbb\xbf' else b'') + s.encode('utf-8'))
def nl(t): return '\r\n' if '\r\n' in t else '\n'
n = 0
# 1) 이름, 설명, 원내 구성 툴팁 줄
p = 'common/scripted_localisation/TFRKPHN_natasm_orp_scripted_localisation.txt'; t = rk(p)
if MARK not in t:
    e = nl(t)
    for key, new in (('TFRKPHN_NA_kp_name', 'TFRKPHN_NA_ind_name'), ('TFRKPHN_NA_kp_desc', 'TFRKPHN_NA_ind_desc')):
        a = f'\ttext = {{ localization_key = {key} }}'; assert t.count(a) == 1, key
        t = t.replace(a, f'\ttext = {{ trigger = {{ check_variable = {{ KOR_NatAsm_faction = 1 }} {IND} }} localization_key = {new} }}\t{MARK}{e}' + a)
    a = '\ttext = { localization_key = TFRKPHN_NA_dp_line_on }'; assert t.count(a) == 1
    t = t.replace(a, f'\ttext = {{ trigger = {{ {IND} }} localization_key = TFRKPHN_NA_dp_line_ind }}\t{MARK}{e}' + a)
    keep(p, t); n += 1
# 2) 마크: 민주당 마크를 숨기고 무소속 마크(같은 그림의 5번째 칸)를 얹는다
p = 'interface/TFRKP/TFR_Korea_NatAsm.gui'; t = rk(p)
if 'NatAsm_member_icon_ind' not in t:
    e = nl(t)
    a = '\t\tinstantTextboxType = {' + e + '\t\t\tname = "NatAsm_member_text"'; assert t.count(a) == 1
    add = ('\t\ticonType = {\t# TFRKPHN (natasm_ind.py) 민주계 무소속 연대' + e + '\t\t\tname = "NatAsm_member_icon_ind"' + e + '\t\t\tspriteType = "GFX_TFRKPHN_NatAsm_party_icon"' + e
           + '\t\t\tframe = 5' + e + '\t\t\tposition = { x = -23 y = -3 }' + e + '\t\t\tpdx_tooltip = "TFRKPHN_NatAsm_member_loc"' + e + '\t\t}' + e + e)
    keep(p, t.replace(a, add + a)); n += 1
p = 'common/scripted_guis/TFR_scripted_guis_NatAsm.txt'; t = rk(p)
if 'NatAsm_member_icon_ind_visible' not in t:
    e = nl(t)
    a = '\t\t\tNatAsm_member_icon_visible = { NOT = { AND = { check_variable = { KOR_NatAsm_faction = 1 } has_country_flag = TFRKPHN_snd_formed } }'; assert t.count(a) == 1
    t = t.replace(a, a + f' NOT = {{ AND = {{ check_variable = {{ KOR_NatAsm_faction = 1 }} {IND} }} }}')
    b = '\t\t\tNatAsm_member_icon_snd_visible = {'; assert t.count(b) == 1
    t = t.replace(b, f'\t\t\tNatAsm_member_icon_ind_visible = {{ check_variable = {{ KOR_NatAsm_faction = 1 }} {IND} }}\t{MARK}{e}' + b)
    keep(p, t); n += 1
L = ['l_korean:', ' # [안내] 국회 탭의 민주계 무소속 연대 (2026-12-04). tools/natasm_ind.py 가 만든다.',
     ' TFRKPHN_NA_ind_name:0 "민주계 무소속 ([?KOR_NatAsm_DP_seats]석)"',
     ' TFRKPHN_NA_ind_desc:0 "§Y민주계 무소속 연대§!\\n해산된 더불어민주당 출신 의원들이 당적 없이 당선된 뒤 국회 안에서 함께 움직이는 모임입니다. 정당이 아니어서 당 이름도, 당 마크도 없습니다."',
     ' TFRKPHN_NA_dp_line_ind:0 "§3민주계 무소속§!: [?KOR_NatAsm_DP_seats]석"']
open(R + 'localisation/korean/TFRKPHN_natasm_ind_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(L) + '\n')
print('ok', n)
