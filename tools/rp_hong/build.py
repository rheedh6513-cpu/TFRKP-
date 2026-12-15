# [안내] 본편 「개혁신당 창당」(korea.353)이 홍준표 루트에서도 뜬다 (본편 윤석열 길 깃발 KOR_yoon_path를 홍준표 루트가 함께 쓰기 때문).
# 홍준표 루트(TFRKP_HN_PPP_hong)에서는 윤석열과의 갈등 대신 이 세계의 창당 글을 보여 준다 (2026-12-15).
W='/home/claude/work/'
p=W+'events/TFR_events_KOR.txt'; s=open(p,encoding='utf-8-sig').read()
a='''	id = korea.353
	title = korea.353.t
	desc = korea.353.desc
'''
b='''	id = korea.353
	title = korea.353.t
	desc = { text = korea.353.desc_hong trigger = { has_country_flag = TFRKP_HN_PPP_hong } }	# 홍준표 루트 (tools/rp_hong)
	desc = { text = korea.353.desc trigger = { NOT = { has_country_flag = TFRKP_HN_PPP_hong } } }
'''
if 'desc_hong' not in s:
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w',encoding='utf-8',newline='').write(s)
D='''국민의힘에서 공천 시험 결과에 불복한 첫 탈당이 일어났습니다.

이준석 대표가 내건 공천 시험에서 떨어진 수도권 소장파 의원 몇 명과, 홍준표 정부가 당의 목소리를 듣지 않는다고 불만을 키워 온 청년 당원들이 천하람 변호사를 중심으로 새 당을 만들었습니다. 당 이름은 개혁신당입니다. 창당 선언문은 대통령 한 사람에게 쏠린 보수 정당을 바꾸겠다는 문장으로 시작했습니다.

홍준표 대통령은 창당을 묻는 기자들에게 나갈 사람은 나가라고 짧게 답했습니다. 이준석 대표는 시험은 다음 공천 때 다시 볼 수 있다며, 탈당한 의원들의 지역구에 곧바로 새 후보를 내겠다고 밝혔습니다. 당 대표가 만든 공천 규칙이 당을 쪼갰다는 비판이 국민의힘 중진들 사이에서 나왔지만, 이준석은 규칙을 거두지 않았습니다.

개혁신당의 원내 의석은 몇 석에 그쳤습니다. 그래도 창당 첫 주에 나온 여론조사에서 개혁신당은 수도권 이십 대 지지율로 민주당을 앞섰고, 천하람은 첫 원내대표로 뽑혔습니다.'''
assert len(D.replace('\n',''))>=450, len(D.replace('\n',''))
for bad in ['아니라','다만','그날 밤','나란히','서랍','간판','것이었다','뿐이었다']: assert bad not in D,bad
open(W+'localisation/korean/TFRKPHN_rp_hong_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write('l_korean:\n # [안내] 홍준표 루트의 개혁신당 창당 글 (tools/rp_hong)\n korea.353.desc_hong:0 "%s"\n'%D.replace('"','\\"').replace('\n','\\n'))
print(len(D.replace('\n','')))
