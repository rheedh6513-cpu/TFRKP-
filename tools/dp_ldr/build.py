# -*- coding: utf-8 -*-
# [안내] 홍준표 승전 계열에서 야당(민주당)이 참패하면 대표가 물러나고 실제로 바뀐다 (2026-12-17 사용자, "사퇴 뒤에도 맞상대 유지").
#  - 2026 지선에서 여당이 광역 13곳 이상(TFRKPHN_l6_wins, 사용자 2026-12-17 "13곳 이상으로") 또는 2028 총선에서 여당 200석 이상(개헌선) -> 이재명 사퇴, 정청래 대표 (tfrkphn.7907).
#  - 이재명이 이미 물러난 뒤 2028 총선에서 다시 참패 -> 정청래 사퇴, 김민석 대표 (tfrkphn.7908).
#  - 이재명은 '전 대표'로 남아 다음 대선 주자로 계속 맞선다. 맞상대 사건(7784~7800)에 '전 대표' 글(_ex)을 만들어 끼운다.
#  - 7786 「물러나지 않는 대표」는 이재명이 물러났으면 뜨지 않는다.
#  - 국회 탭 민주당 대표 표시는 tools/na_leaders/build.py 가 깃발로 고른다.
#  rival/build.py, rival/attack.py 를 다시 돌리면 이 도구도 다시 돌릴 것 (사건 파일을 고친다).
import re, sys, glob
W = '/home/claude/work/'
exec(open(W + 'tools/bluehouse/build.py', encoding='utf-8').read().split("L=load(); out=[]")[0].replace("or f==OUT", ""))
L = load()
BAN = ['가 아니라', '다만', '뿐이었', '것이었', '그날 밤', '나란히', '서랍', '간판', '—', '·', '…']
F = 'TFRKPHN_dp_ljm_out'

T7907_HEAD = {
 'l6': '지방선거 다음 날 아침, 더불어민주당 최고위원회 회의장에는 의자가 반쯤 비어 있었다. 광역단체장 가운데 민주당이 지킨 곳은 손에 꼽을 만큼이었고, 재보궐 다섯 석도 대부분 여당에 넘어갔다. 승전 정부의 첫 중간평가에서 야당이 받은 성적표였다.',
 'ge': '총선 개표가 끝난 새벽, 국민의힘의 의석은 이백 석을 넘겼다. 여당 혼자서 개헌안을 낼 수 있는 숫자였다. 더불어민주당 당사 상황실의 화면은 새벽 세 시에 꺼졌고, 최고위원들은 아침 회의에 나오지 않겠다는 문자를 하나둘 보냈다.',
}
T7907_BODY = '''

이재명 대표는 아홉 시 정각에 회견장에 섰다. 원고는 한 장이었다. 그는 낙선한 후보들의 이름을 먼저 불렀고, 패배의 책임은 모두 자기에게 있다고 말했다. 그러고는 오늘부로 대표직에서 물러난다고 했다. 지도부도 함께 물러났다. 질문은 받지 않았다.

당 안의 셈은 빨랐다. 비상대책위원회가 꾸려졌고, 전당대회 날짜는 두 달 뒤로 잡혔다. 가장 먼저 출마를 선언한 사람은 정청래 의원이었다. 그는 지는 당에 필요한 것은 버티는 사람보다 바뀌는 당이라며, 당원이 직접 지도부를 고르는 당을 만들겠다고 했다. 전당대회에서 그는 큰 차이로 이겼다.

이재명은 대표직은 내려놓았지만 의원직과 당원 게시판의 지지자들은 그대로 지켰다. 사퇴 회견 이레 뒤 그는 지역구 시장 골목에서 상인들과 국밥을 먹었다. 기자들이 다음 대선을 묻자 그는 웃기만 했다.

청와대 정무수석은 새 야당 대표의 이력서를 대통령 책상에 올렸다. 대통령은 이력서를 넘기며 축하 화환을 보내라고 일렀다. 그리고 이재명 전 대표에게도 따로 난을 하나 보내라고 덧붙였다.'''
T7908 = '''총선 개표가 끝난 새벽, 국민의힘의 의석은 이백 석을 넘겼다. 더불어민주당은 두 해 사이에 두 번 크게 졌다. 지난 지방선거 참패 뒤 대표가 된 정청래는 아침 일찍 최고위원회를 소집했다.

정청래 대표는 회의 첫머리에서 짧게 말했다. 당원이 뽑아 준 대표가 당원 앞에서 책임을 지겠다고 했다. 그는 그 자리에서 사퇴서를 냈다. 2016년 공천에서 배제되고도 당을 떠나지 않았던 그는, 이번에도 의원직은 지키고 대표 자리만 내려놓았다. 회의장을 나서며 그는 기자들에게 당을 바꾸는 일은 끝나지 않았다고만 말했다.

비상대책위원회를 거쳐 열린 전당대회에서는 김민석 의원이 대표가 됐다. 서울대 총학생회장 출신으로 서른두 살에 영등포을에서 국회에 들어갔고, 서울시장 선거에 나섰다가 진 뒤 오랫동안 국회 밖을 떠돌다 돌아온 사람이었다. 그는 당선 인사에서 다음 지방선거까지 이기는 법을 다시 배우겠다고 했다. 첫 일정은 충청의 낙선자들을 찾아가는 길이었다.

이재명 전 대표는 전당대회장 맨 앞줄에 앉아 있었다. 새 대표가 연단에서 내려오자 그는 먼저 일어나 손을 내밀었다. 다음 대선까지 남은 시간은 세 해 남짓이었다.

청와대 정무수석은 새 야당 대표에게 보낼 축하 화환의 리본 문구를 대통령에게 물었다. 대통령은 이번에도 두 사람에게 따로 보내라고 일렀다.'''

def chk(t):
    for w in BAN: assert w not in t, w
    assert len(t) >= 630, len(t)
loc = {}
for k in ('l6', 'ge'):
    t = T7907_HEAD[k] + T7907_BODY; chk(t); loc['tfrkphn.7907.d_' + k] = t
chk(T7908); loc['tfrkphn.7908.d'] = T7908
loc['tfrkphn.7907.t'] = '패장의 사퇴'
loc['tfrkphn.7907.a'] = '새 대표에게 화환을 보낸다.'
loc['tfrkphn.7907.tt'] = '§Y정청래§!가 더불어민주당 대표가 됩니다.\\n이재명은 전 대표로 남아 다음 대선을 준비합니다.'
loc['tfrkphn.7908.t'] = '두 번째 사퇴'
loc['tfrkphn.7908.a'] = '이번에도 두 사람에게 보낸다.'
loc['tfrkphn.7908.tt'] = '§Y김민석§!이 더불어민주당 대표가 됩니다.'

# 맞상대 사건의 '전 대표' 글
SPEC = [('새 정부의 첫 교섭단체 대표 연설은 야당 차례로 시작했다. 더불어민주당 대표 이재명은 연단에 올라',
         '새 정부의 첫 교섭단체 대표 연설은 야당 차례로 시작했다. 민주당 지도부는 그 연설을 이재명 전 대표에게 맡겼다. 연단에 오른 이재명은'),
        ('성남시장과 경기지사를 지낸 야당 대표가', '성남시장과 경기지사를 지낸 야당의 전 대표가'),
        ('대통령과 야당 대표가 생방송으로', '대통령과 야당의 대선 주자가 생방송으로'),
        ('더불어민주당 대표 이재명', '더불어민주당 전 대표 이재명'),
        ('이재명 민주당 대표', '이재명 민주당 전 대표'),
        ('이재명 대표', '이재명 전 대표')]
RIV = ['7784', '7785', '7787', '7788', '7789', '7790', '7791', '7798', '7799', '7800']
for e in RIV:
    k = 'tfrkphn.%s.d' % e; v = L[k]; nv = v
    for a, b in SPEC: nv = nv.replace(a, b)
    nv = nv.replace('전 전 대표', '전 대표')
    loc[k + '_ex'] = nv
    print(e, '바뀜' if nv != v else '그대로', nv.count('전 대표'))

y = 'l_korean:\n # [안내] tools/dp_ldr/build.py\n' + ''.join(' %s:0 "%s"\n' % (k, v.replace('\n', '\\n') if '\\n' not in v or k.startswith('tfrkphn.79') else v) for k, v in loc.items())
open(W + 'localisation/korean/TFRKPHN_dp_ldr_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(y)

riv = lambda n: 'if = { limit = { has_variable = TFRKPHN_riv } add_to_variable = { TFRKPHN_riv = %d } clamp_variable = { var = TFRKPHN_riv min = 0 max = 100 } }' % n
open(W + 'events/TFRKPHN_dp_ldr_events.txt', 'w', encoding='utf-8', newline='\n').write('''# [안내] 야당 대표 사퇴와 교체. tools/dp_ldr/build.py 가 만든다.
add_namespace = tfrkphn
country_event = {
	id = tfrkphn.7907
	title = tfrkphn.7907.t
	desc = { text = tfrkphn.7907.d_ge trigger = { has_country_flag = TFRKPHN_dp_out_ge } }
	desc = { text = tfrkphn.7907.d_l6 trigger = { NOT = { has_country_flag = TFRKPHN_dp_out_ge } } }
	picture = GFX_TFRKPHN_hp_7671
	is_triggered_only = yes
	fire_only_once = yes
	option = {
		name = tfrkphn.7907.a
		custom_effect_tooltip = tfrkphn.7907.tt
		hidden_effect = { set_country_flag = TFRKPHN_dp_ldr_jcr }
		add_political_power = 20
		%s
	}
}
country_event = {
	id = tfrkphn.7908
	title = tfrkphn.7908.t
	desc = tfrkphn.7908.d
	picture = GFX_TFRKPHN_hp_7671
	is_triggered_only = yes
	fire_only_once = yes
	option = {
		name = tfrkphn.7908.a
		custom_effect_tooltip = tfrkphn.7908.tt
		hidden_effect = { set_country_flag = TFRKPHN_dp_ldr_kmsk }
		add_political_power = 20
		%s
	}
}
''' % (riv(3), riv(3)))

HONG = 'OR = { has_country_flag = KOR_lee_taiwan_war_victory has_country_flag = KOR_lee_taiwan_war_victory_supported }'
open(W + 'common/on_actions/TFRKPHN_dp_ldr_on_actions.txt', 'w', encoding='utf-8', newline='\n').write('''# [안내] 야당 참패 때 대표 교체. tools/dp_ldr/build.py 가 만든다.
on_actions = {
	on_weekly_KOR = {
		effect = {
			# 2026 지선 여당 광역 13곳 이상
			if = { limit = { original_tag = KOR %s has_country_flag = TFRKPHN_hg_le26_done check_variable = { TFRKPHN_l6_wins > 12.5 } NOT = { has_country_flag = %s } }
				set_country_flag = %s
				country_event = { id = tfrkphn.7907 days = 3 }
			}
			# 2028 총선 여당 200석 이상 (이인제, 오세훈 정부)
			if = { limit = { original_tag = KOR %s OR = { has_country_flag = TFRKPHN_lge28_done has_country_flag = TFRKPHN_ge28_done } NOT = { has_country_flag = TFRKPHN_dp_ge28_chk } }
				set_country_flag = TFRKPHN_dp_ge28_chk
				if = { limit = { check_variable = { KOR_NatAsm_PPP_seats > 199.5 } }
					if = { limit = { NOT = { has_country_flag = %s } }
						set_country_flag = %s set_country_flag = TFRKPHN_dp_out_ge
						country_event = { id = tfrkphn.7907 days = 2 }
					}
					else_if = { limit = { has_country_flag = TFRKPHN_dp_ldr_jcr NOT = { has_country_flag = TFRKPHN_dp_ldr_kmsk } }
						country_event = { id = tfrkphn.7908 days = 2 }
					}
				}
			}
		}
	}
}
''' % (HONG, F, F, HONG, F, F))

# 사건 파일에 '전 대표' 글 끼우기, 7786 막기
def patch(path, fn):
    raw = open(path, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf'); s = raw.decode('utf-8-sig'); crlf = '\r\n' in s; s = s.replace('\r\n', '\n')
    s2 = fn(s)
    if s2 != s: open(path, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + (s2.replace('\n', '\r\n') if crlf else s2).encode('utf-8'))
    return s2 != s
for path in glob.glob(W + 'events/*.txt'):
    def fn(s):
        for e in RIV:
            a = '\tid = tfrkphn.%s\n' % e
            if a not in s: continue
            i = s.index(a); j = s.index('\n}\n', i)
            blk = s[i:j]
            d = '\tdesc = tfrkphn.%s.d\n' % e
            if d in blk:
                nb = blk.replace(d, '\tdesc = { text = tfrkphn.%s.d_ex trigger = { has_country_flag = %s } }\t# dp_ldr\n\tdesc = { text = tfrkphn.%s.d trigger = { NOT = { has_country_flag = %s } } }\n' % (e, F, e, F))
                s = s[:i] + nb + s[j:]
        a = '\tid = tfrkphn.7786\n'
        if a in s:
            i = s.index(a); j = s.index('\n}\n', i); blk = s[i:j]
            if 'dp_ldr' not in blk:
                nb = blk.replace('\tis_triggered_only = yes\n', '\tis_triggered_only = yes\n\ttrigger = { NOT = { has_country_flag = %s } }\t# dp_ldr: 이재명이 물러났으면 뜨지 않는다\n' % F)
                s = s[:i] + nb + s[j:]
        return s
    if patch(path, fn): print('고침', path.split('/')[-1])
