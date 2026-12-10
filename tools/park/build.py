# -*- coding: utf-8 -*-
# 조원진 정부의 박근혜 줄기 (사용자 2026-12-10 13시 26분 "조원진이 실제 박근혜 퇴진에 반대했으니 박근혜 이벤 추가").
#  실제 기록: 2017.4.8 대한문 태극기 집회에서 자유한국당 탈당 선언, 2017 대한애국당 창당(2019 우리공화당),
#            2020.3.4 옥중 서신(유영하 변호사 낭독) "기존 거대 야당을 중심으로 태극기를 들었던 여러분 모두 힘을 합쳐 달라",
#            "탄핵과 구속으로 나의 정치 여정은 멈췄다". 같은 날 자유공화당 조원진·김문수 공동대표가 "뜻을 받들겠다"는 회견.
#  실명 (사용자 2026-12-10 14시 52분 "1번"): 유영하(서신을 읽은 변호인, 사저의 말을 전하는 사람), 홍문종(친박신당, 같은 서신을 달리 읽은 경쟁자이자 비판자).
#  원칙: 박근혜는 조원진 정권에 손을 보태는 사람으로 쓰지 않는다 (권위주의 쪽 실존 협력자 금지). 실제 서신처럼 정치에서 물러난 사람으로 침묵한다.
#  사건: 7774 「정론관의 서신」(광화문의 대통령 40일 뒤, 7192 사저 방문 뒤), 7775 「대문 앞의 기자들」(국회 해산 명령 10일 뒤),
#        7776 「닫힌 대문」(마지막 해 20일 뒤, 섣달그믐 담화 전). 광장 열기(TFRKPHN_cr)와 후계 저울(TFRKPHN_heir_adj)에 닿는다.
#  띄우는 법: 매주 중점 완료를 보고 한 번씩 (common/on_actions/TFRKPHN_park_on_actions.txt). 다시 돌려도 된다.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def esc(t): return t.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
CR = 'set_temp_variable = {{ cr_add = {v} }} TFRKPHN_cr_add = yes'
HEIR = 'add_to_variable = {{ TFRKPHN_heir_adj = {v} }}'

EV = [
 (7774, 'TFRKPHN_cho_01', 40, '정론관의 서신', 'GFX_TFRKPHN_hp_7774',
  '대구 사저에 다녀오고 스무 날쯤 지난 밤, 조원진은 집무실 서랍에서 누렇게 바랜 신문 한 장을 꺼냈다. 몇 해 전 삼월 초의 조간이었다. 박근혜 전 대통령의 옥중 서신이 국회 정론관에서 공개된 다음 날 아침 신문이었다. 유영하 변호사가 읽은 서신은 짧았다. 기존의 거대 야당을 중심으로, 태극기를 들었던 사람들이 모두 하나로 힘을 합쳐 달라는 내용이었다.\n\n'
  '그 서신은 그를 가리키지 않았다. 그는 탄핵 선고가 나고 한 달 뒤 대한문 앞 태극기 집회 연단에서 탈당을 선언한 사람이었고, 탄핵에 반대한 사람들을 모아 당을 세운 사람이었다. 서신이 공개된 그날 오후 그는 같은 정론관에서 공동대표와 나란히 서서 그 뜻을 받들겠다고 말했다. 옆에 선 공동대표는 김문수였다. 같은 날 친박신당의 홍문종 대표는 다른 회견에서 총선에서 과반을 넘겨야 그분의 뜻을 이룬다고 말했다. 두 당이 같은 서신을 서로 자기 쪽으로 읽는 동안, 기자들은 친박 군소 정당에 날벼락이 떨어졌다고 썼다.\n\n'
  '그 뒤로 그는 그 신문을 버리지 않았다. 당이 이름을 두 번 바꾸고 사무실을 세 번 옮기는 동안에도 서랍 맨 아래에 있었다. 그날 사저 대문 앞에서 그를 맞은 사람은 십오 분 동안 거의 말이 없었다. 차를 한 잔 권했고, 건강을 물었고, 오는 길이 막히지 않았느냐고 물었다. 조원진은 그 십오 분을 지지자들에게 약속을 지켰다는 한 문장으로 바꿔 말했다. 그는 신문을 펴 놓고 서신의 한 줄을 오래 보았다. 나의 정치 여정은 멈췄다는 줄이었다.',
  [('액자에 넣어 걸어 둔다', 'cr', 5, '광장 열기 §G+5§!\n후계 저울 §Y김진태 쪽으로 1§!', HEIR.format(v=1)),
   ('서랍에 다시 넣는다', 'pp', 0, '정치력 §G+30§!\n후계 저울 §Y김문수 쪽으로 1§!', 'add_political_power = 30 ' + HEIR.format(v=-1))]),
 (7775, 'TFRKPHN_cho_09', 10, '대문 앞의 기자들', 'GFX_TFRKPHN_hp_7775',
  '국회 해산 명령이 발표된 이튿날 아침부터 대구 달성의 사저 앞 골목에는 방송사 중계차가 줄지어 섰다. 기자들이 묻고 싶은 것은 하나였다. 탄핵을 당했던 전직 대통령이, 자기 탄핵에 반대해 당을 세운 대통령의 긴급명령을 어떻게 보느냐는 것이었다.\n\n'
  '대문은 사흘 동안 열리지 않았다. 나흘째 오후 유영하가 골목 끝까지 걸어 나와 종이 한 장을 읽었다. 몇 해 전 정론관에서 옥중 서신을 읽던 그 사람이었다. 전직 대통령은 오래전에 정치의 길을 멈추었고, 지금 정치에 대해 할 말이 없다는 내용이었다. 기자들이 긴급명령에 찬성하느냐 반대하느냐고 다시 묻자, 그는 종이에 적힌 말이 전부라고 답하고 대문 안으로 돌아갔다.\n\n'
  '광화문의 저녁 집회에서는 그 종이를 두고 말이 갈렸다. 연단에 선 사람들은 침묵이 곧 지지라고 말했다. 그러나 천막 뒤편에서는 몇 해 전 옥중 서신 이야기가 다시 돌았다. 그때도 그분은 우리 당을 고르지 않았다는 말이었다. 그날 밤 종편 대담에 나온 홍문종은 그 이야기를 대놓고 했다. 그분의 침묵을 지지로 읽는 사람은 그분을 모르는 사람이라는 것이었다. 대통령실 정무수석은 그날 밤 보고서에, 집회 인원이 처음으로 전주보다 줄었다고 적었다. 조원진은 그 보고서를 읽고 달성으로 전화를 걸지 않았다.',
  [('침묵은 지지다', 'cr', 3, '광장 열기 §G+3§!\n안정도 §R-2%§!', 'add_stability = -0.02'),
   ('그분께 더 묻지 않는다', 'cr', -5, '광장 열기 §R-5§!\n안정도 §G+2%§!\n후계 저울 §Y김문수 쪽으로 1§!', 'add_stability = 0.02 ' + HEIR.format(v=-1))]),
 (7776, 'TFRKPHN_cho_20', 20, '닫힌 대문', 'GFX_TFRKPHN_hp_7776',
  '물러나겠다는 담화를 녹화하기 열흘 전, 조원진은 마지막으로 대구에 내려갔다. 이번에는 결의문 액자도, 휴게소마다 기다리던 지지자들도 없었다. 경호 차량 두 대와 비서관 한 사람이 전부였다.\n\n'
  '사저 대문은 열리지 않았다. 안에서 나온 사람은 유영하였다. 그는 전직 대통령이 몸이 좋지 않아 손님을 맞기 어렵다고 말하며 보온병 하나를 건넸다. 대추를 달인 차였다. 조원진은 대문 앞에서 한참 서 있다가 보온병을 받아 들고 고개를 숙였다. 골목 끝 슈퍼마켓 주인이 그 장면을 보았다. 첫 방문 때 천 명이 모였던 골목에는 그날 그 주인과 동네 아이 둘뿐이었다.\n\n'
  '서울로 올라오는 차 안에서 그는 보온병을 열지 않았다. 비서관이 무슨 말씀을 전하고 싶으셨느냐고 조심스럽게 묻자, 그는 한참 창밖을 보다가 대답했다. 탄핵을 막지 못해 죄송하다는 말을 그동안 한 번도 직접 하지 못했다고 했다. 그 말을 하러 여러 해 동안 광장에 섰는데, 정작 대문 앞에서는 할 수 없었다고 했다. 비서관은 그날의 일정표에 방문이라고만 적었다.',
  [('보온병을 집무실 책상에 둔다', 'none', 0, '안정도 §G+2%§!', 'add_stability = 0.02')]),
]

def events():
    o = ['add_namespace = tfrkphn', '# [안내] tools/park/build.py 가 만든다. 조원진 정부의 박근혜 줄기.']
    for n, foc, days, t, pic, d, opts in EV:
        assert len(d.replace('\n', '')) >= 450, (n, len(d))
        s = f'country_event = {{\n\tid = tfrkphn.{n}\n\ttitle = tfrkphn.{n}.t\n\tdesc = tfrkphn.{n}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
        for i, (nm, kind, v, tt, eff) in enumerate(opts):
            k = 'ab'[i]
            cr = (' ' + CR.format(v=v)) if kind == 'cr' else ''
            s += f'\toption = {{\n\t\tname = tfrkphn.{n}.{k}\n\t\tcustom_effect_tooltip = tfrkphn.{n}.{k}_tt\n\t\thidden_effect = {{ {eff}{cr} }}\n\t}}\n'
        o.append(s + '}')
    open(R + 'events/TFRKPHN_park_events.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(o) + '\n')
    oa = ['# [안내] tools/park/build.py 가 만든다.', 'on_actions = {', '\ton_weekly_KOR = {', '\t\teffect = {']
    for n, foc, days, *_ in EV:
        oa.append(f'\t\t\tif = {{ limit = {{ has_completed_focus = {foc} NOT = {{ has_country_flag = TFRKPHN_park_{n} }} }} set_country_flag = TFRKPHN_park_{n} country_event = {{ id = tfrkphn.{n} days = {days} }} }}')
    oa += ['\t\t}', '\t}', '}']
    open(R + 'common/on_actions/TFRKPHN_park_on_actions.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(oa) + '\n')

def loc():
    L = ['l_korean:', ' # [안내] tools/park/build.py 가 만든다. 실제 기록(2017 탈당, 2020 옥중 서신)에 기대고, 그 뒤는 가상.']
    for n, foc, days, t, pic, d, opts in EV:
        L += [f' tfrkphn.{n}.t:0 "{t}"', f' tfrkphn.{n}.d:0 "{esc(d)}"']
        for i, (nm, kind, v, tt, eff) in enumerate(opts):
            k = 'ab'[i]; L += [f' tfrkphn.{n}.{k}:0 "{nm}"', f' tfrkphn.{n}.{k}_tt:0 "{esc(tt)}"']
    txt = '\n'.join(L) + '\n'
    bad = {c for c in txt if not (('\uac00' <= c <= '\ud7a3') or ord(c) < 128 or c in '§£')}
    assert not bad, bad
    open(R + 'localisation/korean/TFRKPHN_park_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(txt)

if __name__ == '__main__':
    events(); loc(); print('ok')
