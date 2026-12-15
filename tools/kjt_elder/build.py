# [안내] 김진태 엔딩 갈래 「원로의 자리」 (2026-12-15, 사용자 "일단 1번만").
# 버팀을 고른 판에서 실제 민심 50 이상, 발표 지지율 100 이상이면 겨울 대신 이 갈래가 열린다. 사건 7871~7873.
import re
W='/home/claude/work/'
FT=W+'common/national_focus/TFRKPHN_cho_focus.txt'; s=open(FT,encoding='utf-8').read()
GATE='OR = { has_global_flag = PRC_japanese_gaw_victory_global has_country_flag = TFRKPHN_gaw_end_test }'
# 1) 겨울(eh0)은 원로 갈래일 때 닫는다
m=re.search(r'\n\t\tid = TFRKPHN_cho_eh0\s*\n',s); e=s.find('\n\tfocus',m.end()); b=s[m.end():e]
if 'kjt_elder_path' not in b:
    b=b.replace('NOT = { has_country_flag = TFRKPHN_kjt_puppet_path }','NOT = { has_country_flag = TFRKPHN_kjt_puppet_path } NOT = { has_country_flag = TFRKPHN_kjt_elder_path }')
    assert b.count('kjt_elder_path')==2, b.count('kjt_elder_path'); s=s[:m.end()]+b+s[e:]
# 2) 새 중점 셋
NEW='''	focus = {	# 원로의 자리 (tools/kjt_elder)
		id = TFRKPHN_cho_ed0
		icon = GFX_goal_generic_political_pressure
		x = 8
		y = 22
		select_effect = { scoped_play_song = "one_minute_of_silence" scoped_play_song = "TFRKP_TFRKPHN_KJT_END" }
		allow_branch = { has_country_flag = TFRKPHN_kjt_elder_path %(g)s }
		available = { has_country_flag = TFRKPHN_kjt_elder_path %(g)s }
		cost = 2
		prerequisite = { focus = TFRKPHN_cho_27 }
		ai_will_do = { factor = 1 }
		completion_reward = {
			add_political_power = 50
			hidden_effect = { country_event = { id = tfrkphn.7871 hours = 6 } }
		}
	}
	focus = {	# 원로의 자리 (tools/kjt_elder)
		id = TFRKPHN_cho_ed1
		icon = GFX_goal_generic_political_reform
		x = 8
		y = 23
		cost = 2
		prerequisite = { focus = TFRKPHN_cho_ed0 }
		ai_will_do = { factor = 1 }
		completion_reward = {
			add_stability = 0.03
			hidden_effect = { country_event = { id = tfrkphn.7872 hours = 6 } }
		}
	}
	focus = {	# 원로의 자리 (tools/kjt_elder)
		id = TFRKPHN_cho_ed2
		icon = GFX_goal_generic_national_unity
		x = 8
		y = 24
		cost = 2
		prerequisite = { focus = TFRKPHN_cho_ed1 }
		ai_will_do = { factor = 1 }
		completion_reward = {
			add_stability = 0.05
			add_political_power = 100
			set_country_flag = TFRKPHN_kjt_elder_end
			hidden_effect = { country_event = { id = tfrkphn.7873 hours = 6 } }
		}
	}
'''%{'g':GATE}
if 'TFRKPHN_cho_ed0' not in s:
    m=re.search(r'\n\tfocus = \{\t# end4 chains\n\t\tid = TFRKPHN_cho_pp0\s*\n',s)
    if not m: m=re.search(r'\n\tfocus = \{[^\n]*\n\t\tid = TFRKPHN_cho_pp0\s*\n',s)
    s=s[:m.start()+1]+NEW+s[m.start()+1:]
open(FT,'w',encoding='utf-8',newline='').write(s)
# 3) 7180 버팀 선택지에서 갈래 깃발
EV=W+'events/TFRKPHN_cho3_events.txt'; t=open(EV,encoding='utf-8').read()
a="set_country_flag = TFRKPHN_kjt_puppet_path }	# end4 식물 대통령 길\n"
if 'kjt_elder_path' not in t:
    assert t.count(a)==1
    t=t.replace(a,a+"\t\tif = { limit = { NOT = { has_country_flag = TFRKPHN_kjt_puppet_path } has_variable = TFRKPHN_kp_real check_variable = { TFRKPHN_kp_real > 49.5 } check_variable = { TFRKPHN_kp_show > 99.5 } } set_country_flag = TFRKPHN_kjt_elder_path }\t# 원로의 자리 (tools/kjt_elder)\n\t\tcustom_effect_tooltip = TFRKPHN_kjt_elder_path_tt\n")
    open(EV,'w',encoding='utf-8',newline='').write(t)
# 4) 사건
D1='''재선 취임식 넉 달 뒤, 김진태는 청와대 상춘재로 여당 지도부와 국무위원 열두 명을 불렀다. 저녁상이 물려지자 그는 수첩을 펴고 다음 대통령 선거에 나가지 않겠다고 말했다. 상춘재가 조용해지자 그는 한 사람의 이름을 불렀다. 자리를 바꾸던 시절 대통령 자리를 한 차례 맡았던 윤상현이었다.

윤상현은 그 자리에서 대답하지 않았다. 여당 강경파 의원들은 대통령이 물러나면 광장이 흩어진다며 반대했고, 검찰총장은 김진태에게 따로 면담을 청했다. 김진태는 강경파의 반대를 끝까지 듣고 수첩을 덮었다.

"내가 자리를 비워도 나라가 돌아가게 해 두는 게 내 마지막 일입니다. 법은 내가 떠나도 남습니다. 윤 의원, 준비하세요."

이튿날 여당 당무위원회는 윤상현을 차기 대선 후보로 추대하는 결의를 냈다. 발표 지지율을 알리던 넘김판은 그 주부터 대통령 이름 대신 여당 이름을 달았고, 야당은 사람만 바뀌는 선거라고 논평했다.'''
D2='''국가원로회의법이 국회 본회의를 통과했다. 전직 대통령과 전직 국회의장, 전직 대법원장이 회의에 앉고, 국가 안위에 관한 대통령의 결정에 앞서 의견을 낸다. 국무회의는 그 의견을 회의록에 남겨야 한다. 법 어디에도 의장의 임기는 적혀 있지 않았다.

야당은 그 의장석이 한 사람을 위해 만든 자리라고 비판했다. 법제처장은 국회 법제사법위원회에서 위헌 소지를 묻는 질문에 헌법재판소가 판단할 일이라고만 답했고, 헌법재판소는 심판 청구를 받고도 선고 날짜를 잡지 않았다.

대통령 선거에서 윤상현은 득표율 육십일 퍼센트로 당선되었다. 김진태는 개표 방송을 원로회의 청사로 정해진 삼청동의 옛 관공서 건물에서 보았다. 당선이 확실해지자 그는 윤상현에게 축하 전화를 걸었고, 통화가 끝난 뒤 비서실장에게 청사 이 층 창문의 블라인드를 바꾸라고 일렀다.

취임식 다음 날 원로회의는 첫 회의를 열어 김진태를 의장으로 뽑았다. 반대표는 없었다.'''
D3='''윤상현 대통령이 취임하고 석 달이 지났습니다. 매주 월요일 아침이면 국무회의 안건 사본이 삼청동 원로회의 청사로 올라갑니다. 서류는 원로회의 의장의 의견서를 달고 오후에 청와대로 돌아옵니다. 의견서에는 법적 구속력이 없었지만, 의견서와 다른 결정이 국무회의를 통과한 적은 없습니다.

외국 대사들은 청와대에서 신임장을 낸 뒤 삼청동에 들르는 길을 익혔습니다. 신문은 김진태를 의장이라고 불렀고, 광장의 지지자들은 여전히 대통령이라고 불렀습니다. 넘김판에는 이제 정부 지지율과 원로회의 신뢰도가 함께 걸렸고, 두 숫자는 늘 비슷하게 움직였습니다.

원로회의 개원 일주년 기념식에서 김진태는 짧게 연설했습니다.

"나는 이제 아무것도 결재하지 않습니다. 의견을 낼 뿐입니다. 의견을 듣고 안 듣고는 대통령이 정합니다."

기념식 맨 앞줄에 앉은 윤상현 대통령은 연설이 끝나자 가장 먼저 일어나 박수를 쳤습니다. 대통령은 그해 가을 국무회의에서 원로회의 예산을 두 배로 늘리는 안에 서명했고, 야당은 그 서명이 누구의 결정이었느냐고 국회에서 물었습니다. 대통령실은 그 질문에 답하지 않았습니다.'''
def q(x): return x.replace('"','\\"').replace('\n','\\n')
for d in (D1,D2,D3):
    assert len(d.replace('\n',''))>=450,len(d.replace('\n',''))
    for bad in ['아니라','다만','그날 밤','나란히','서랍','간판','것이었다','뿐이었다']: assert bad not in d,bad
open(W+'localisation/korean/TFRKPHN_kjt_elder_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write('\n'.join([
'l_korean:',' # [안내] 김진태 엔딩 갈래 「원로의 자리」 (2026-12-15). tools/kjt_elder/build.py 가 만든다.',
' TFRKPHN_cho_ed0:0 "후계자 지명"',
' TFRKPHN_cho_ed0_desc:0 "다음 대통령 선거에 나가지 않고 후계자를 세웁니다. 자리를 바꾸던 시절의 대통령이 다시 이름을 올립니다."',
' TFRKPHN_cho_ed1:0 "국가원로회의"',
' TFRKPHN_cho_ed1_desc:0 "전직 대통령이 국정에 의견을 내는 원로회의를 법으로 세웁니다. 의장의 임기는 적지 않습니다."',
' TFRKPHN_cho_ed2:0 "원로의 결재"',
' TFRKPHN_cho_ed2_desc:0 "대통령은 바뀌었지만 결재 서류는 여전히 삼청동을 거칩니다."',
' TFRKPHN_kjt_elder_path_tt:0 "실제 민심이 §Y50§! 이상이고 발표 지지율이 §Y100§! 이상이면 §Y겨울§! 대신 엔딩 가지 §Y원로의 자리§!가 열립니다."',
' tfrkphn.7871.t:0 "상춘재의 저녁"',' tfrkphn.7871.d:0 "%s"'%q(D1),' tfrkphn.7871.a:0 "\\"윤 의원, 준비하세요.\\""',
' tfrkphn.7872.t:0 "임기 없는 의장석"',' tfrkphn.7872.d:0 "%s"'%q(D2),' tfrkphn.7872.a:0 "반대표는 없었다."',
' tfrkphn.7873.t:0 "삼청동의 월요일"',' tfrkphn.7873.d:0 "%s"'%q(D3),' tfrkphn.7873.a:0 "\\"의견을 낼 뿐입니다.\\""',
])+'\n')
open(W+'events/TFRKPHN_kjt_elder_events.txt','w',encoding='utf-8',newline='\n').write('''# [안내] 김진태 엔딩 갈래 「원로의 자리」 (tools/kjt_elder)
add_namespace = tfrkphn
country_event = { id = tfrkphn.7871 title = tfrkphn.7871.t desc = tfrkphn.7871.d picture = GFX_TFRKPHN_chop_7178 is_triggered_only = yes option = { name = tfrkphn.7871.a } }
country_event = { id = tfrkphn.7872 title = tfrkphn.7872.t desc = tfrkphn.7872.d picture = GFX_TFRKPHN_chop_7179 is_triggered_only = yes option = { name = tfrkphn.7872.a } }
country_event = { id = tfrkphn.7873 title = tfrkphn.7873.t desc = tfrkphn.7873.d picture = GFX_TFRKPHN_chop_7172 is_triggered_only = yes option = { name = tfrkphn.7873.a } }
''')
print('ok',[len(d.replace(chr(10),'')) for d in (D1,D2,D3)])

# ---- 지도자는 윤상현, 국가수반은 김진태 (사용자 2026-12-15 "윤상현으로 바꾸고 tfr독일처럼 국가수반이 김진태로") ----
open(W+'common/ideas/TFRKPHN_kjt_elder_ideas.txt','w',encoding='utf-8',newline='\n').write('''# [안내] 원로의 자리: 국가수반 김진태 (tools/kjt_elder)
ideas = {
	country = {
		TFRKPHN_kjt_elder_hos = {
			picture = TFRKPHN_kim_jin_tae
			allowed_civil_war = { always = yes }
			removal_cost = -1
			modifier = {
				stability_factor = 0.05
				political_power_factor = 0.10
				drift_defence_factor = 0.20
			}
		}
	}
}
''')
open(W+'common/country_leader/TFRKPHN_ysh_traits.txt','w',encoding='utf-8',newline='\n').write('''# [안내] 원로의 자리: 윤상현 대통령 특성 (tools/kjt_elder)
leader_traits = {
	TFRKPHN_trait_leader_ysh = {
		random = no
		political_power_factor = -0.10
		stability_factor = 0.03
		ai_will_do = { factor = 1 }
	}
}
''')
open(W+'common/scripted_effects/TFRKPHN_kjt_elder_scripted_effects.txt','w',encoding='utf-8',newline='\n').write('''# [안내] 원로의 자리: 윤상현을 지도자로 (tools/kjt_elder)
TFRKPHN_lead_ysh = {
	if = { limit = { NOT = { has_character = KOR_yoon_sang_hyun_char } } recruit_character = KOR_yoon_sang_hyun_char }
	if = { limit = { has_character = KOR_yoon_sang_hyun_char NOT = { has_country_flag = TFRKPHN_ysh_role } }
		set_country_flag = TFRKPHN_ysh_role
		KOR_yoon_sang_hyun_char = { add_country_leader_role = { country_leader = { desc = TFRKPHN_ysh_desc ideology = korean_ilminism traits = { TFRKPHN_trait_leader_ysh } expire = "2065.1.1" } promote_leader = yes } }
	}
	else_if = { limit = { has_character = KOR_yoon_sang_hyun_char NOT = { has_country_leader = { character = KOR_yoon_sang_hyun_char ruling_only = yes } } } KOR_yoon_sang_hyun_char = { promote_character = korean_ilminism } }
}
''')
# 7872 선택지에 효과
EVF=W+'events/TFRKPHN_kjt_elder_events.txt'; t=open(EVF,encoding='utf-8').read()
t=t.replace('option = { name = tfrkphn.7872.a }','option = { name = tfrkphn.7872.a custom_effect_tooltip = TFRKPHN_kjt_elder_ysh_tt set_country_flag = TFRKPHN_kjt_elder_ysh TFRKPHN_lead_ysh = yes add_ideas = TFRKPHN_kjt_elder_hos }')
open(EVF,'w',encoding='utf-8',newline='\n').write(t)
# 지킴이: 김진태로 되돌리지 않게
p=W+'common/on_actions/TFRKPHN_regime_guard_on_actions.txt'; g=open(p,encoding='utf-8').read()
a='\t\t\t\telse_if = { limit = { has_country_flag = TFRKPHN_kjt_pres } if = { limit = { has_country_flag = TFRKPHN_kjt_made } }'
if 'kjt_elder_ysh' not in g:
    assert g.count(a)==1
    g=g.replace(a,'\t\t\t\telse_if = { limit = { has_country_flag = TFRKPHN_kjt_elder_ysh } TFRKPHN_lead_ysh = yes }\t# 원로의 자리 (tools/kjt_elder)\n'+a)
    open(p,'w',encoding='utf-8',newline='').write(g)
p=W+'common/on_actions/TFRKPHN_kjt_kmu_cabinet_on_actions.txt'; g=open(p,encoding='utf-8').read()
a='if = { limit = { has_country_flag = TFRKPHN_kjt_pres NOT = { has_country_flag = TFRKPHN_kjt_fallen }'
if 'kjt_elder_ysh' not in g:
    assert g.count(a)>=1
    g=g.replace(a,'if = { limit = { has_country_flag = TFRKPHN_kjt_pres NOT = { has_country_flag = TFRKPHN_kjt_elder_ysh } NOT = { has_country_flag = TFRKPHN_kjt_fallen }')
    open(p,'w',encoding='utf-8',newline='').write(g)
with open(W+'localisation/korean/TFRKPHN_kjt_elder_l_korean.yml','a',encoding='utf-8',newline='\n') as f:
    f.write('''\n TFRKPHN_kjt_elder_hos:0 "국가수반: 원로회의 의장 김진태"
 TFRKPHN_kjt_elder_hos_desc:0 "대통령은 윤상현이지만, 국무회의 안건은 매주 삼청동 국가원로회의를 거쳐 돌아옵니다. 원로회의 의장 김진태는 결재하지 않고 의견만 냅니다. 그 의견과 다른 결정이 나온 적은 없습니다."
 TFRKPHN_kjt_elder_ysh_tt:0 "§Y윤상현§!이 대통령이 됩니다. §Y김진태§!는 국가원로회의 의장으로 국가수반 자리에 남습니다."
 TFRKPHN_trait_leader_ysh:0 "원로회의의 대통령"
 TFRKPHN_ysh_desc:0 "출생: 1962년 대한민국 충청남도 청양군\\n\\n이력: 인천 동구 미추홀구을 국회의원\\n\\n윤상현은 자리를 바꾸던 시절 김진태와 대통령 자리를 한 차례 주고받았습니다. 김진태가 불출마를 선언하고 후계자로 그의 이름을 부르자 여당은 그를 대통령 후보로 추대했고, 그는 득표율 61퍼센트로 당선되었습니다.\\n\\n대통령이 된 뒤에도 국무회의 안건은 매주 삼청동 국가원로회의를 거쳐 돌아옵니다. 신문은 그를 대통령이라 부르지만, 외국 대사들은 신임장을 낸 뒤 삼청동에 들르는 길을 먼저 익혔습니다."
''')
print('hos ok')
