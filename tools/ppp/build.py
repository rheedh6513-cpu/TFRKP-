# 우원식 루트: 국민의힘이 간판을 내리고 헌정회복연대에 합류하는 사건(7832)과, 기존 글 세 편에 국민의힘 언급을 보탠다.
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
]
out=['l_korean:',' # [안내] 국민의힘이 헌정회복연대로 들어가는 과정 (2026-12-14). tools/ppp/build.py 가 만든다.']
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
open(W+'localisation/korean/TFRKPHN_ppp_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write('l_korean:\n # [안내] 국민의힘이 스스로 해산하는 사건 (2026-12-14). tools/ppp/build.py 가 만든다.\n tfrkphn.7832.t:0 "자진 해산"\n tfrkphn.7832.d:0 "%s"\n tfrkphn.7832.a:0 "이승만, 박정희, 노태우, 김영삼으로 이어지던 당이 스스로 해산한다."\n'%D1)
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
