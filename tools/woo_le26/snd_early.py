# [안내] 신민당을 2026년 봄 지방선거 전에 (2026-12-16 사용자 "민주계 무소속은 좀 그러니 신민당을 좀 빨리 등장시킬까", 답 "2026년 창당, 7082는 합류로").
# 7901 신민당 창당: 김부겸을 따르는 옛 민주당 사람들, 대표 허영, 헌정회복연대 연정 밖의 제1야당. 김동연 쪽은 조건을 걸고 합류를 미룬다.
#   국회 1번 칸 이름과 색만 신민당으로(TFRKPHN_snd_formed). 정당 이름(social_liberal)은 연정 민주계가 쓰고 있어 건드리지 않는다.
# 7082는 이 경우 김동연 쪽 합류 사건(제목·본문 다른 판)이 된다. 효과(김동연 쪽 의석 30 합류)는 그대로.
# build.py 가 끝에서 실행한다.
W='/home/claude/work/'
BAN=['아니라','다만','그날 밤','나란히','서랍','간판','것이었다','뿐이었다','계엄','윤석열','—','–','「','」','×','·','…']
T1='신민당 창당'; A1='제1야당이 섰다.'
D1='''3월 첫 주말, 국회 앞 한 컨벤션홀에서 신민당 창당 대회가 열렸다. 헌법재판소의 해산 결정 뒤 흩어졌던 옛 민주당 사람들 가운데 헌정회복연대 연정에 들어가지 않은 쪽이 한자리에 모였다. 법은 해산된 당의 이름과 강령을 다시 쓰지 못하게 막아 놓았기 때문에, 그들은 오래전 두 야당이 합쳐 만들었던 통합 야당의 이름을 빌려 왔다.

창당을 이끈 것은 김부겸을 따르는 사람들이었다. 그러나 대표 자리에는 어느 계파에도 속하지 않은 원로 헌법학자 허영이 앉았다. 준비위원회는 지방선거를 석 달 앞두고 당을 세워야 했고, 계파 싸움으로 시간을 쓸 여유가 없었다. 창당 발기인 명부에는 현직 국회의원보다 해산 때 의원직을 잃은 사람들의 이름이 더 많았다. 허영은 대표 수락 연설에서 헌법을 되살리는 일은 야당도 함께 져야 할 몫이라고 말했다.

김동연을 따르는 제3지대 의원들에게도 사람을 보냈지만 답은 오지 않았다. 그들은 나랏빚 상환을 강령 첫 줄에 넣어 달라는 조건을 걸고, 지방선거 뒤에 다시 이야기하자고 했다. 창당 대회 단상 한쪽에는 그들을 위해 비워 둔 의자가 남았다.

대회가 끝난 뒤 지역위원장들은 후보 명단을 들고 각자 지역으로 내려갔다. 서울의 정원오, 부산의 전재수, 대구의 김부겸, 경기의 추미애가 그 명단 맨 위에 있었다. 허영은 이튿날 아침 첫 최고위원회의를 열어 지방선거 공천 일정을 확정했다.'''
T2='김동연계의 합류';
D2='''의원회관 7층 복도에 빈 상자가 쌓였다. 김동연을 따르는 제3지대 의원들이 짐을 싸서 신민당 사무실이 있는 층으로 옮겼다.

신민당은 지방선거 석 달 전 김부겸을 따르는 옛 민주당 사람들이 먼저 세운 당이었다. 그때 김동연 쪽은 나랏빚 상환을 강령 첫 줄에 넣어 달라는 조건을 걸고 합류를 미뤘다. 야당이 둘로 나가면 헌정회복연대를 이기지 못한다는 여론조사가 나오자, 양쪽 대표 네 사람이 사흘을 붙어 앉았다. 마지막 날 새벽 신민당은 강령 첫 줄을 고쳐 나랏빚 상환을 넣었고, 김부겸 쪽은 둘째 줄에 지역 균형을 남겼다.

허영 대표는 자리를 지켰고, 최고위원 자리는 두 쪽이 똑같이 나눴다. 후보는 전당대회에서 대의원 투표로 뽑기로 했다. 김동연 쪽에서 건너온 의원들은 서른 명 남짓이었다. 경제 부처 출신이 많았던 그들은 첫 정책위원회 회의에서 재정 준칙 법안 초안부터 꺼냈고, 김부겸 쪽 의원들은 그 초안 위에 지역 균형 예산 조항을 덧붙였다. 합류식 날 두 김씨는 단상 양쪽 끝에 앉아 박수를 쳤고, 창당 대회 때부터 비워 두었던 의자에는 김동연 쪽 원내대표가 앉았다. 허영은 인사말에서 두 사람을 번갈아 보며, 이제 두 분이 같이 지킬 당이라고 말했다.

그 주말 신민당 지지율은 헌정회복연대를 처음으로 앞질렀다. 김무성은 중계를 다 본 뒤 연정에 남은 의원들을 조찬 모임에 불렀다.'''
for t in (T1,A1,D1,T2,D2):
    for b in BAN: assert b not in t,(b,t[:20])
for d in (D1,D2):
    n=len(d.replace('\n','')); assert n>=630,n; print('snd',n)
ev='''# [안내] 신민당을 지방선거 전에. tools/woo_le26/snd_early.py 가 만든다.
add_namespace = tfrkphn
country_event = {
	id = tfrkphn.7901
	title = tfrkphn.7901.t
	desc = tfrkphn.7901.d
	picture = GFX_TFRKPHN_snd_flag
	is_triggered_only = yes
	option = {
		name = tfrkphn.7901.a
		set_country_flag = TFRKPHN_snd_formed
		set_country_flag = TFRKPHN_snd_early
		custom_effect_tooltip = TFRKPHN_snd_early_tt
		hidden_effect = { clr_country_flag = TFRKPHN_dpk_indbloc KOR_rerender_NatAsm = yes }
	}
}
'''
open(W+'events/TFRKPHN_snd_early_events.txt','w',encoding='utf-8',newline='\n').write(ev)
y='l_korean:\n # [안내] 신민당을 지방선거 전에 (tools/woo_le26/snd_early.py)\n'
y+=' tfrkphn.7901.t:0 "%s"\n tfrkphn.7901.d:0 "%s"\n tfrkphn.7901.a:0 "%s"\n'%(T1,D1.replace('\n','\\n'),A1)
y+=' TFRKPHN_snd_early_tt:0 "국회의 옛 민주당 자리가 §R신민당§!으로 바뀝니다."\n'
y+=' tfrkphn.7082.tj:0 "%s"\n tfrkphn.7082.dj:0 "%s"\n'%(T2,D2.replace('\n','\\n'))
open(W+'localisation/korean/TFRKPHN_snd_early_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write(y)
# 7082: 일찍 세운 판이면 합류 사건으로
p=W+'events/TFRKPHN_samkim_events.txt'
raw=open(p,'rb').read(); bom=raw[:3]==b'\xef\xbb\xbf'; s=raw.decode('utf-8-sig'); crlf='\r\n' in s; s=s.replace('\r\n','\n')
a='\tid = tfrkphn.7082\n\ttitle = tfrkphn.7082.t\n\tdesc = tfrkphn.7082.d\n'
if a in s:
    s=s.replace(a,'\tid = tfrkphn.7082\n\ttitle = { text = tfrkphn.7082.t trigger = { NOT = { has_country_flag = TFRKPHN_snd_early } } }\n\ttitle = { text = tfrkphn.7082.tj trigger = { has_country_flag = TFRKPHN_snd_early } }\n\tdesc = { text = tfrkphn.7082.d trigger = { NOT = { has_country_flag = TFRKPHN_snd_early } } }\n\tdesc = { text = tfrkphn.7082.dj trigger = { has_country_flag = TFRKPHN_snd_early } }\n',1)
    open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+(s.replace('\n','\r\n') if crlf else s).encode())
assert 'tfrkphn.7082.dj' in s
