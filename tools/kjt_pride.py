# 김진태가 지지를 얻은 까닭: 자부심의 상징 (2026-12-03, 사용자 "4번을 넣자").
# 해협에서 잃은 배(울산함)의 이름을 천안함의 전례처럼 새 배에 다시 붙이고 국군의 날 시가행진을 되살린다. 사건 7402.
# 「법대로」(7174) 75일 뒤. 한 번만 고친다 (# kjt_pride 표시).
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# kjt_pride'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)

EV = '''# [안내] 김진태가 지지를 얻은 까닭: 자부심의 상징 (7402). tools/kjt_pride.py 가 만든다. 글은 Claude 가 씀.
add_namespace = tfrkphn
country_event = {
	id = tfrkphn.7402
	title = tfrkphn.7402.t
	desc = tfrkphn.7402.d
	picture = GFX_TFRKPHN_hp_7402
	is_triggered_only = yes
	option = {
		name = tfrkphn.7402.a
		add_stability = 0.03
		add_war_support = 0.05
		if = {
			limit = { has_country_flag = TFRKPHN_kp_init NOT = { has_country_flag = TFRKPHN_kp_closed } }
			custom_effect_tooltip = TFRKPHN_kjt_pride_tt
			hidden_effect = { add_to_variable = { TFRKPHN_kp_real = 5 } add_to_variable = { TFRKPHN_kp_show = 3 } TFRKPHN_kp_refresh = yes }
		}
	}
}
'''

D = """울산의 조선소 도크에서 새 호위함이 물에 뜰 준비를 마쳤다. 선체 옆에는 흰 천이 덮여 있었다. 천 아래 적힌 이름을 미리 아는 사람은 조선소 안에서도 몇 되지 않았다.

패전 뒤 해군은 해협에서 잃은 배들의 이름을 함정 명부에서 지웠다. 같은 이름을 다시 쓰면 상처를 건드린다는 말이 있었다. 국군의 날 시가행진도 그해부터 열리지 않았다. 진 나라가 행진을 하면 웃음거리가 된다는 이유였다.

진수식 날 아침, 대통령은 흰 천의 끈을 유족 대표에게 넘겼다. 해협에서 돌아오지 못한 울산함 갑판병의 어머니였다. 천이 내려가자 선체에 울산이라는 두 글자가 드러났다. 도크에 모인 사람들 사이에서 잠깐 소리가 끊겼다가 박수가 터졌다.

대통령은 연설에서 천안함 이야기를 꺼냈다. 2010년 3월 백령도 앞바다에서 초계함 천안함이 두 동강 나 장병 마흔여섯 명이 돌아오지 못했다. 해군은 그 이름을 지우지 않았다. 열한 해 뒤 같은 이름의 호위함이 물에 떴고, 그 배는 지금도 서해를 지킨다. 대통령은 울산도 그렇게 될 것이라고 했다. 배는 가라앉아도 이름은 가라앉지 않는다는 것이었다. 해협에서 잃은 열한 척의 이름을 하나씩 새 배에 다시 붙이고, 그해 가을 국군의 날 시가행진을 다시 열겠다고 했다.

그날 저녁 뉴스는 진수식 장면을 첫머리에 올렸다. 다음 주 여론조사에서 대통령 지지율은 여섯 포인트 올랐고, 가장 크게 오른 층은 이십 대 남성이었다. 진 전쟁을 입에 올리지 않던 사람들이 처음으로 그 전쟁을 자랑처럼 이야기했다.

모두가 반긴 것은 아니었다. 같은 배에서 아들을 잃은 다른 유족은 기자에게, 이름보다 배가 왜 가라앉았는지를 먼저 밝혀야 한다고 말했다. 해군은 침몰 조사 보고서를 아직 공개하지 않고 있었다. 새 울산함의 건조비는 전쟁 빚을 갚느라 깎인 청년 주거 예산의 한 해 치와 거의 같았다.

진수식이 끝나고 도크의 늙은 용접공 하나가 작업복 주머니에서 빛바랜 사진을 꺼냈다. 그는 옛 울산함을 만들 때도 이 도크에 있었다. 그는 새 선체의 용접선을 손바닥으로 한 번 쓸었다."""

T = {
    'tfrkphn.7402.t': '같은 이름',
    'tfrkphn.7402.a': '배는 가라앉아도 이름은 가라앉지 않는다.',
    'TFRKPHN_kjt_pride_tt': '실제 민심 §G+5§!, 발표 지지율 §G+3§!',
}

def y(s): return '\\n\\n'.join(p.strip().replace('\n', ' ') for p in s.strip().split('\n\n')).replace('"', '\\"')

if __name__ == '__main__':
    wr('events/TFRKPHN_kjt_pride_events.txt', EV)
    L = ['l_korean:', ' # [안내] 김진태가 지지를 얻은 까닭: 자부심의 상징 (2026-12-03). Claude 가 쓴 글. tools/kjt_pride.py 가 만든다.']
    L.append(f' tfrkphn.7402.d:0 "{y(D)}"')
    for k, v in T.items(): L.append(f' {k}:0 "{v}"')
    wr('localisation/korean/TFRKPHN_kjt_pride_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    p = 'events/TFRKPHN_cho3_events.txt'
    t = rd(p)
    if MARK not in t:
        a = '\t\tname = tfrkphn.7174.a\n'
        assert t.count(a) == 1
        t = t.replace(a, a + f'\t\thidden_effect = {{ country_event = {{ id = tfrkphn.7402 days = 75 }} }}\t{MARK} 같은 이름 (kjt_pride.py)\n')
        wr(p, t)
    print('ok', len(D))
