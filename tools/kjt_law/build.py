# -*- coding: utf-8 -*-
# [안내] 김진태 해피 엔딩 「법대로」 (사용자 2026-12-09 20시 27분 "김진태도 해피 엔딩 하나내자").
#  김진태 자신의 말(취임사 "법 앞에서는 재벌도 장관도 대통령도 같다")과 검사 이력(대검 조직범죄과장)을 그대로 밀고 간다.
#  「백사십 퍼센트」(7180)에 세 번째 선택지 "재검표를 명령한다"를 넣는다.
#   나오는 조건: 실제 민심 55 이상, 또는 「목요일의 독서」(7689)에서 전화선을 뽑았고 실제 민심 45 이상.
#  고르면 TFRKPHN_kjt_law_path -> kl0 재검표(7707) -> kl1 서류 미비(7708) -> kl2 법대로(7709, 엔딩. 민주 보수 정부, 단임 약속)
#  조국 줄기의 마무리: 형법 교과서를 돌려보내고, 보이지 않는 회선이 끊긴다.
#  실존 인물에게 범죄를 지우지 않는다. 숫자를 고친 사람들은 이름 없는 공무원으로 둔다.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def rd(p): return open(R + p, encoding='utf-8').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('「', '"').replace('」', '"').replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 김진태 해피 엔딩 「법대로」. tools/kjt_law/build.py 가 만든다.\n'
GAW = 'OR = { has_global_flag = PRC_japanese_gaw_victory_global has_country_flag = TFRKPHN_gaw_end_test }'
END = ('hidden_effect = { set_country_flag = TFRKPHN_cho2_end set_country_flag = TFRKPHN_kjt_law_end '
       'set_politics = { ruling_party = conservative elections_allowed = yes } '
       'KOR_TFRKPHN_kim_jin_tae_char = { add_country_leader_role = { country_leader = { ideology = korean_neoconservatism } promote_leader = yes } } }')

EV = {
 7707: ('재검표', 'GFX_TFRKPHN_chop_7180', '숫자를 받아들인다.', 'add_stability = -0.05', '', '',
  '백사십이라고 적힌 종이를 든 사람들이 광화문에서 시청까지 차도를 메운 밤, 김진태는 내무부 장관의 전화를 받지 않았다. 대신 대법원장과 중앙선거관리위원장에게 차례로 전화를 걸었다. 통화는 둘 다 짧았다. 이튿날 아침 그는 청와대 춘추관에 혼자 섰다.\n\n'
  '「법 앞에서는 대통령도 같다고 취임식에서 말했습니다. 그 말을 오늘 제게 적용합니다. 이번 선거의 모든 투표함을 법원 입회 아래 다시 셉니다. 숫자가 맞지 않으면 선거는 무효입니다.」\n\n'
  '회견장이 술렁였다. 여당 대표는 회견이 끝나기도 전에 당사에서 긴급 회의를 열었고, 광장 단체들은 대통령이 겁을 먹었다고 했다. 백사십 종이를 든 시위대는 처음으로 무엇을 외쳐야 할지 몰라 한참을 서 있었다.\n\n'
  '재검표는 열하루 동안 이어졌다. 전국 개표소마다 판사 한 명과 각 당 참관인이 앉았다. 마지막 날 발표된 숫자는 김진태 득표율 사십육 퍼센트였다. 정부가 처음 발표한 팔십 퍼센트의 절반을 조금 넘는 숫자였고, 과반에도 모자랐다.'),
 7708: ('서류 미비', 'GFX_TFRKPHN_chop_7174', '임기 조항을 없앤다.', 'add_political_power = -50 add_stability = 0.03', '', '',
  '재검표가 끝난 주에 중앙선거관리위원회는 두 야당 후보의 등록 취소 결정을 거둬들였다. 서류 미비라던 서류는 위원회 금고에서 그대로 나왔다. 빠진 장은 없었다. 위원회 사무총장이 사표를 냈고, 검찰은 개표 숫자를 고친 공무원 열한 명을 불러 조사하기 시작했다.\n\n'
  '김진태는 검찰에 한 가지만 주문했다. 위에서 시킨 사람이 있으면 끝까지 따라 올라가라. 그 위가 청와대여도 마찬가지다. 검사 시절 그는 대검찰청 조직범죄과장을 지냈다. 꼭대기를 잡지 못한 수사가 어떻게 끝나는지 그는 알고 있었다.\n\n'
  '수사는 여당 당사 앞에서 한 번 멈칫했다. 여당 사무총장은 기자들 앞에서 대통령이 당을 버렸다고 말했다. 여당 의원 서른 명이 탈당계를 냈고, 국회에서는 대통령 탄핵소추안 이야기가 돌았다. 그달 첫째 목요일, 대통령 일정표의 그 칸에는 독서 대신 국무회의가 적혀 있었다.\n\n'
  '재선거는 석 달 뒤로 잡혔다. 김진태는 다시 나가겠다고 했다. 다만 새 헌법의 임기 초기화 조항을 먼저 없애고, 이번이 마지막 출마라는 문장을 법에 넣겠다고 했다.'),
 7709: ('법대로', 'GFX_TFRKPHN_chop_7181', '법대로.', 'add_stability = 0.10 add_political_power = 100', '§G나라가 민주 정부로 돌아오고, 김진태가 공정한 선거로 다시 대통령이 됩니다. 임기는 한 번입니다.§!', END,
  '재선거 날 투표율은 칠십사 퍼센트였다. 방송사들은 출구조사를 처음으로 정부 허가 없이 발표했다. 김진태는 오십이 퍼센트를 얻었다. 개표 막대그래프의 숫자를 다 더해도 백을 넘지 않았다. 진행자는 화면의 숫자를 그대로 읽었고, 이번에는 아무도 수학을 다시 배우라고 하지 않았다.\n\n'
  '두 번째 취임식도 이십 분 만에 끝났다. 그는 취임사에서 임기는 한 번이고, 다섯 해 뒤 이 자리에는 다른 사람이 설 것이라고 했다. 연단을 내려오는 그의 등 뒤로 이번에는 박수가 조금 늦게, 그러나 길게 따라왔다.\n\n'
  '목요일 저녁 두 시간은 일정표에서 사라졌다. 관저 서재의 기록에 남지 않던 회선은 철거되었다. 오래된 형법 교과서 한 권이 우편으로 어딘가에 부쳐졌다. 소포에는 보낸 사람 이름만 적혀 있었다.\n\n'
  '같은 주 서울 근교의 한 서재에서 소포 하나가 뜯겼다. 조국은 돌아온 교과서의 속표지를 펼쳤다. 82라는 숫자 옆에 볼펜으로 한 줄이 새로 적혀 있었다. 오상방위는 조문에 없습니다. 법은 조문에 있습니다. 그는 책을 책장의 빈자리에 꽂았다. 그날 저녁 그는 한 번도 전화기를 들지 않았다.'),
}
FOC = [
 ('kl0', '재검표', '모든 투표함을 법원 입회 아래 다시 셉니다. 숫자가 맞지 않으면 선거는 무효입니다.', 8, 22, 'TFRKPHN_cho_27', 7707, 'TFRKPHN_kjt_law_path'),
 ('kl1', '서류 미비', '등록이 취소됐던 야당 후보들을 되살리고, 숫자를 고친 사람을 끝까지 따라 올라갑니다.', 8, 23, 'TFRKPHN_cho_kl0', 7708, None),
 ('kl2', '법대로', '공정한 재선거를 치르고, 임기는 한 번으로 돌려놓습니다.', 8, 24, 'TFRKPHN_cho_kl1', 7709, None),
]

def build():
    ev = HDR + 'add_namespace = tfrkphn\n'
    L = ['l_korean:', ' # [안내] tools/kjt_law/build.py 가 만든다. Claude가 쓴 글.']
    for eid, (t, pic, opt, eff, tt, hid, d) in EV.items():
        assert len(d) >= 450, (eid, len(d))
        ev += (f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n'
               f'\toption = {{\n\t\tname = tfrkphn.{eid}.a\n\t\t{eff}\n' + (f'\t\tcustom_effect_tooltip = tfrkphn.{eid}.a_tt\n' if tt else '') + (f'\t\t{hid}\n' if hid else '') + '\t}\n}\n')
        L += [f' tfrkphn.{eid}.t:0 "{esc(t)}"', f' tfrkphn.{eid}.d:0 "{esc(d)}"', f' tfrkphn.{eid}.a:0 "{esc(opt)}"']
        if tt: L.append(f' tfrkphn.{eid}.a_tt:0 "{tt}"')
    for k, n, ds, *_ in FOC:
        L += [f' TFRKPHN_cho_{k}:0 "{esc(n)}"', f' TFRKPHN_cho_{k}_desc:0 "{esc(ds)}"']
    L += [' tfrkphn.7180.c:0 "재검표를 명령한다."',
          ' TFRKPHN_kl_tt:0 "§G법대로 간다.§! 모든 투표함을 법원 입회 아래 다시 셉니다. 정권은 민주 정부로 돌아갑니다."']
    wr('events/TFRKPHN_kjt_law_events.txt', ev)
    wr('localisation/korean/TFRKPHN_kjt_law_l_korean.yml', '\n'.join(L) + '\n', bom=True)

def patch():
    p = 'events/TFRKPHN_cho3_events.txt'; s = rd(p)
    if 'tfrkphn.7180.c' not in s:
        i = s.index('id = tfrkphn.7180'); j = s.index('\n}\n', i)
        opt = ('\toption = {\t# kjt_law 해피 엔딩\n\t\tname = tfrkphn.7180.c\n'
               '\t\ttrigger = { has_variable = TFRKPHN_kp_real OR = { check_variable = { TFRKPHN_kp_real > 54.5 } AND = { has_country_flag = TFRKPHN_kjt_line_cut check_variable = { TFRKPHN_kp_real > 44.5 } } } }\n'
               '\t\tcustom_effect_tooltip = TFRKPHN_kl_tt\n\t\tadd_stability = -0.05\n\t\tset_country_flag = TFRKPHN_kjt_law_path\n\t\tmark_focus_tree_layout_dirty = yes\n\t}')
        s = s[:j] + '\n' + opt + s[j:]
        wr(p, s)
    p = 'common/national_focus/TFRKPHN_cho_focus.txt'; s = rd(p)
    if 'TFRKPHN_cho_kl0' not in s:
        out = ''
        for k, n, ds, x, y, pre, eid, flag in FOC:
            head = f'\t\tallow_branch = {{ has_country_flag = {flag} {GAW} }}\n\t\tavailable = {{ has_country_flag = {flag} {GAW} }}\n' if flag else ''
            if k == 'kl0': head = '\t\tselect_effect = { scoped_play_song = "one_minute_of_silence" scoped_play_song = "TFRKP_TFRKPHN_KJT_END" }\n' + head
            out += (f'\tfocus = {{\t# kjt_law\n\t\tid = TFRKPHN_cho_{k}\n\t\ticon = GFX_goal_generic_scales\n\t\tx = {x}\n\t\ty = {y}\n{head}\t\tcost = 2\n'
                    f'\t\tprerequisite = {{ focus = {pre} }}\n\t\tai_will_do = {{ factor = 1 }}\n\t\tcompletion_reward = {{\n\t\t\thidden_effect = {{ country_event = {{ id = tfrkphn.{eid} hours = 6 }} }}\n\t\t}}\n\t}}\n')
        k = s.rindex('}'); s = s[:k] + out + s[k:]
        wr(p, s)

if __name__ == '__main__':
    build(); patch(); print('ok')
