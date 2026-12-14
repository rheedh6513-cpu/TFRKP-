# 국민의힘이 빠져 있던 줄기를 메운다 (2026-12-14).
# 우원식 루트: 스스로 해산하고 헌정회복연대에 합류(7832). 조원진 줄기: 민주당 해산 뒤 제1야당이 됨(7833). 심상정 루트: 비대위 첫 당론(7834).
# 기존 글에도 국민의힘 이름을 보탠다.
# 기존 글은 게임에 나오는 판(가장 늦게 읽히는 파일)을 가져와 고친 뒤 z24 덮어쓰기 파일에 적는다. 사용자 파일(z25 my_fix)보다는 앞이다.
import re,glob,os
W='/home/claude/work/'
files=sorted(glob.glob(W+'localisation/korean/*.yml'))+sorted(glob.glob(W+'localisation/korean/replace/*.yml'))
OUT=W+'localisation/korean/replace/zzzzzzzzzzzzzzzzzzzzzzzz_TFRKPHN_ppp_l_korean.yml'
L={}
for f in files:
    b=os.path.basename(f)
    if 'TFRKP_HN_l_korean' in b or '_my_' in b or f==OUT: continue
    for line in open(f,encoding='utf-8-sig',errors='ignore'):
        m=re.match(r'\s*([\w.\-]+):\d*\s*"(.*)"\s*$',line)
        if m: L[m.group(1)]=m.group(2)
FIX=[
 ('tfrkphn.7044.d','무너진 양당의 지지자들','패전 책임으로 무너진 국민의힘과 해산당한 민주당의 지지자들'),
 ('tfrkphn.7046.d','한편 민주당, 국민의힘, 제3지대 연합, 정의당은','한편 해산된 민주당 출신 인사들과 국민의힘, 제3지대 연합, 정의당은'),
 ('tfrkphn.7061.d','헌정회복연대에 남은 의원들은 보수 원로 김무성을 내세웠다.','국민의힘을 해산하고 들어온 의원들이 대부분인 헌정회복연대는 보수 원로 김무성을 내세웠다.'),
 ('tfrkphn.7166.d','과반에는 한참 못 미쳤다. ','과반에는 한참 못 미쳤다. 국민의힘은 영남 의석 대부분을 우리공화당에 내주고도 수도권에서 버텨 제1야당 자리를 지켰다. '),
 ('tfrkphn.7683.d','야당 의원 백여 명이','국민의힘 의원들을 앞세운 야당 의원 백여 명이'),
 ('tfrkphn.7403.d','제1야당은 간첩 사건을','제1야당 국민의힘은 간첩 사건을'),
 ('tfrkphn.7403.d27','제1야당은 간첩 사건을','제1야당 국민의힘은 간첩 사건을'),
 ('tfrkphn.7176.d','국회에서는 정당 등록 요건이 대폭 높아졌습니다. ','국회에서는 정당 등록 요건이 대폭 높아졌습니다. 새 요건에 들어간 헌법 수호 서약서를 끝내 내지 않은 국민의힘은 등록이 취소되었고, 소속 의원 상당수는 서약서를 내고 여당 쪽 새 당으로 옮겨 갔습니다. '),
 ('tfrkphn.7205.d','김무성을 따르는 이들이 급히 꾸린 신당은','옛 국민의힘 사람들과 김무성을 따르는 이들이 급히 꾸린 신당은'),
 ('tfrkphn.7285.d','야당은 일곱 갈래로','국민의힘을 비롯한 야당은 일곱 갈래로'),
 ('tfrkphn.7285.d27','야당은 일곱 갈래로','국민의힘을 비롯한 야당은 일곱 갈래로'),
 ('tfrkphn.7292.d','왼쪽 끝의 정당부터 탄핵 때 갈라져 나온 보수 정당까지','왼쪽 끝의 정당부터 국민의힘, 그리고 탄핵 때 여당에서 갈라져 나온 보수 정당까지'),
 ('tfrkphn.7034.d','여의도의 두 거대 정당 당사는','여의도의 민주당과 국민의힘 당사는'),
 ('tfrkphn.7034.dc','여의도의 두 거대 정당 당사는','여의도의 민주당과 국민의힘 당사는'),
 ('tfrkphn.7650.d','국민의당은 연합을 떠난 뒤 야당 자리에','국민의당은 연합을 떠난 뒤 국민의힘과 함께 야당 자리에'),
 ('tfrkphn.7581.d','야당은 나라가 전쟁 뒤를','국민의힘은 나라가 전쟁 뒤를'),
]
out=['l_korean:',' # [안내] 국민의힘 언급 보탬 (2026-12-14). tools/ppp/build.py 가 만든다.']
for k,a,b in FIX:
    v=L[k]; assert a in v,(k,a); out.append(' %s:0 "%s"'%(k,v.replace(a,b,1)))
open(OUT,'w',encoding='utf-8-sig',newline='\n').write('\n'.join(out)+'\n')
D='''국민의힘 전국위원회가 여의도 당사 대회의실에서 당을 해산하고 소속 의원과 당원이 개인 자격으로 헌정회복연대에 합류한다는 결의안을 표결에 부쳤다. 이승만의 자유당에서 시작한 보수 정당의 계보는 박정희의 민주공화당과 노태우, 김영삼이 손잡은 민주자유당을 거쳐 이름을 여러 번 바꾸며 국민의힘까지 이어져 왔다.

패전 뒤 당 지지율은 한 자릿수로 떨어졌고, 탄핵 표결 날 강경파 의원 스물네 명이 우리공화당으로 넘어갔다. 지난 대선에서 당은 후보를 내지 못한 채 우원식 지지 선언문에 대표 이름만 올렸다. 민주당이 해산 결정으로 사라진 뒤 옛 거대 정당 가운데 국회에 남은 당은 국민의힘밖에 없었고, 거리에서는 국민의힘을 패전의 당이라 불렀다.

결의안을 낸 권영세 의원이 단상에 올랐다.

\"당 이름을 지키자고 버티면 우리는 다음 선거에서도 패전의 당으로 남습니다. 헌법을 지킨 사람들 옆에 서야 다시 국민 앞에 설 수 있습니다.\"

대구와 경북의 원외 당협위원장 몇이 자리에서 일어나 당원들이 고른 당을 의원들이 없앤다고 맞섰다. 한 위원장은 단상을 향해 소리쳤다.

\"이승만 대통령 때부터 이어 온 당을 우리 손으로 없앱니까? 당원들한테는 뭐라고 합니까?\"

표결은 두 시간 넘게 미뤄졌다가 자정 무렵 끝났고, 찬성이 3분의 2를 넘겼다. 반대한 의원 가운데 넷은 무소속으로 남았고 둘은 이튿날 우리공화당에 입당 원서를 냈다. 당 대표는 해산을 선포한 뒤 당원 명부와 회계 장부를 선관위에 넘기겠다고 밝혔다.

이틀 뒤 헌정회복연대는 국민의힘 출신 의원들을 받아들여 국회 과반에 바짝 다가섰다. 우원식은 그 주 국무회의에서 연대에 들어온 당과 의원들이 한 달에 한 번 대통령과 마주 앉는 협의회를 열자고 제안했고, 국무위원들은 그 자리에서 첫 날짜를 잡았다.'''
D1=D.replace('\n','\\n')
open(W+'localisation/korean/TFRKPHN_ppp_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write('l_korean:\n # [안내] 국민의힘이 스스로 해산하는 사건 (2026-12-14). tools/ppp/build.py 가 만든다.\n tfrkphn.7832.t:0 "자진 해산"\n tfrkphn.7832.d:0 "%s"\n tfrkphn.7832.a:0 "살신성의."\n'%D1)
open(W+'events/TFRKPHN_ppp_events.txt','w',encoding='utf-8',newline='\n').write('''# [안내] 우원식 루트: 국민의힘이 해산하고 헌정회복연대에 합류한다 (2026-12-14). 「전차에서 내려온 대통령」(TFRKPHN_woo_01) 마흔닷새 뒤.
add_namespace = tfrkphn
country_event = {
	id = tfrkphn.7832
	title = tfrkphn.7832.t
	desc = tfrkphn.7832.d
	picture = GFX_TFRKPHN_ph_7055
	is_triggered_only = yes
	option = {
		name = tfrkphn.7832.a
		add_political_power = 30
		add_stability = 0.02
		set_country_flag = TFRKPHN_ppp_folded
	}
}
''')
p=W+'common/national_focus/TFRKPHN_woo_focus.txt'; s=open(p,encoding='utf-8-sig').read()
a='\t\t\tset_country_flag = TFRKPHN_woo_route\n'
if 'tfrkphn.7832' not in s:
    assert s.count(a)==1; s=s.replace(a,a+'\t\t\tcountry_event = { id = tfrkphn.7832 days = 45 }\t# 국민의힘 자진 해산 (tools/ppp)\n'); open(p,'w',encoding='utf-8',newline='').write(s)
print(len(D.replace('\n','')),'자')

# ---- 조원진 줄기 7833, 심상정 루트 7834 (2026-12-14) ----
D2='''민주당 의원들이 의원직을 잃은 다음 날 아침, 국회 본회의장 왼쪽 절반이 비어 있었다. 국회 사무처 직원들은 빈 자리의 명패를 떼어 상자에 담았고, 남은 명패는 국민의힘과 제3지대, 정의당, 우리공화당 의원들의 것이었다. 전날까지 둘째 당이던 국민의힘이 하룻밤 사이에 국회에서 가장 큰 당이 되었다.

국민의힘으로서는 반길 일이 못 되었다. 광화문에서는 홍준표 탄핵에 찬성표를 던진 국민의힘 의원들을 배신자라 불렀고, 해산된 민주당 지지자들은 패전을 부른 당이 남의 빈자리를 차지했다고 했다. 다음 해산 청구 대상을 묻는 기자에게 법무부 장관이 법대로 하겠다는 말만 되풀이하자, 당사 복도에서는 다음 차례가 누구냐는 말이 돌았다.

비상대책위원장 권영세는 의원총회를 사흘 내리 열었다. 대구와 경북 의원들은 대통령과 척을 지면 다음은 우리라며 정부 법안 몇 건은 받아 주자고 했다. 수도권 의원들은 지금 물러서면 국회가 통째로 광화문 천막으로 옮겨 간다고 맞섰다. 둘째 날 밤 대구 의원 셋이 우리공화당에 입당 원서를 냈다.

셋째 날 의원총회는 표결 없이 끝났다. 권영세는 회의장을 나서며 기자들에게 말했다.

\\"민주당이 맡던 자리를 오늘부터 우리가 맡습니다. 우리가 막지 않으면 이 건물에서 막을 사람이 없습니다.\\"

홍준표 정부 내내 정부를 감싸는 논평만 써 온 국민의힘 당직자들은 그날 오후 처음으로 제1야당 이름을 걸고 성명서를 냈다. 이튿날 국회 법제사법위원회는 정부가 올린 긴급 법안 세 건을 상정하지 않았다. 그 저녁 광화문 연단에 선 조원진은 국민의힘 의원들의 이름을 하나씩 부른 뒤, 저 사람들이 국민을 이길 수 있는지 두고 보자고 말했다.'''
D3='''취임식 사흘 뒤 여의도 국민의힘 당사 대회의실에서 비상대책위원회 첫 회의가 열렸다. 홍준표 정부가 무너지고 치른 선거에서 국민의힘 후보는 심상정은 물론 우리공화당 후보에게도 크게 밀렸다. 직선제가 시작된 뒤 보수 정당 후보가 이만큼 진 적은 없었다.

비상대책위원장을 맡은 주호영은 회의 첫머리에 의석표부터 돌렸다. 대통령은 정의당에서 나왔지만 국회 의석은 여전히 민주당과 국민의힘이 대부분을 쥐고 있었다. 새 정부가 법 하나를 통과시키려면 민주당과 손을 잡거나 국민의힘의 표를 얻어야 했다.

회의는 곧 둘로 갈렸다. 영남 의원들은 차별금지법만큼은 당의 운명을 걸고 막자고 했다. 지역의 교회와 당원들이 지켜보고 있다는 이유였다. 수도권 초선들은 패전 빚을 갚는 법안까지 막으면 무너진 정부의 당이 나라 살림마저 붙든다는 소리를 듣는다며, 경제 법안은 따지되 막지는 말자고 했다. 한 초선 의원은 안철수와 다시 손을 잡자는 말까지 꺼냈다. 국민의당이 지금은 연합에 있어도 뿌리는 우리와 가깝다는 말이었다.

\\"패전의 당으로 남을지, 다음 정부를 준비하는 당이 될지는 이 회의에서 정해집니다.\\"

주호영의 말에 회의장은 한동안 조용했다. 그날 비대위가 정한 당론은 두 줄이었다. 차별금지법에는 반대한다. 전쟁 빚과 재건 예산은 국회에서 따지되 막지 않는다.

회의가 끝난 뒤 주호영은 안철수에게 전화를 걸었다. 안철수는 받지 않았고, 이튿날 국민의당 대변인은 연합을 떠날 생각이 없다고 발표했다. 주호영은 그 발표를 보고 비대위원들에게 오래 걸리지 않을 것이라고 말했다.'''
with open(W+'localisation/korean/TFRKPHN_ppp_l_korean.yml','a',encoding='utf-8',newline='\n') as f:
    f.write(' tfrkphn.7833.t:0 "남은 야당"\n tfrkphn.7833.d:0 "%s"\n tfrkphn.7833.a:0 "국회가 막아선다."\n'%D2.replace('\n','\\n'))
    f.write(' tfrkphn.7834.t:0 "두 줄의 당론"\n tfrkphn.7834.d:0 "%s"\n tfrkphn.7834.a:0 "야당이 자리를 잡았다."\n'%D3.replace('\n','\\n'))
with open(W+'events/TFRKPHN_ppp_events.txt','a',encoding='utf-8',newline='\n') as f:
    f.write('''# [안내] 조원진 줄기: 민주당 해산 뒤 국민의힘이 제1야당이 된다. 「앞에 섰던 사람들」(7132) 스무 날 뒤.
country_event = {
	id = tfrkphn.7833
	title = tfrkphn.7833.t
	desc = tfrkphn.7833.d
	picture = GFX_report_event_kor_party1
	is_triggered_only = yes
	option = {
		name = tfrkphn.7833.a
		add_political_power = -15
		set_country_flag = TFRKPHN_ppp_first_opp
	}
}
# [안내] 심상정 루트: 국민의힘 비상대책위원회의 첫 당론. 취임(TFRKPHN_sim_01) 사흘 뒤.
country_event = {
	id = tfrkphn.7834
	title = tfrkphn.7834.t
	desc = tfrkphn.7834.d
	picture = GFX_report_event_generic_read_write
	is_triggered_only = yes
	option = {
		name = tfrkphn.7834.a
		set_country_flag = TFRKPHN_ppp_sim_opp
	}
}
''')
p=W+'events/TFRKPHN_cho_events.txt'; s=open(p,encoding='utf-8-sig').read()
a="\t\thidden_effect = { country_event = { id = tfrkphn.7549 days = 60 } }"
if 'tfrkphn.7833' not in s:
    assert s.count(a)==1; i=s.index(a); j=s.index('\n',i); s=s[:j]+"\n\t\thidden_effect = { country_event = { id = tfrkphn.7833 days = 20 } }\t# 국민의힘 제1야당 (tools/ppp)"+s[j:]; open(p,'w',encoding='utf-8',newline='').write(s)
p=W+'common/national_focus/TFRKPHN_sim_focus.txt'; s=open(p,encoding='utf-8-sig').read()
a="\t\t\tcountry_event = { id = tfrkphn.7119 days = 1 }\n"
if 'tfrkphn.7834' not in s:
    assert s.count(a)==1; s=s.replace(a,a+"\t\t\tcountry_event = { id = tfrkphn.7834 days = 4 }\t# 국민의힘 비대위 (tools/ppp)\n"); open(p,'w',encoding='utf-8',newline='').write(s)
print(len(D2.replace('\n','')),len(D3.replace('\n','')),'자')
