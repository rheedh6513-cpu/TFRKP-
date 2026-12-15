# [안내] 우원식 지방선거 후보 소개 (2026-12-16 사용자 "이력도 함께").
# 결정 탭에 누를 수 없는 소개 결정 셋을 둔다: 수도권, 영남, 양 끝의 지도부. 마우스를 올리면 출생, 학력, 이력, 지금은.
# 기존 지방선거 후보 소개에서 출생~이력을 가져오고, 지금은 칸만 이 판에 맞게 새로 쓴다. 새 인물은 직접 쓴다(검색 확인).
# build.py 가 끝에서 이 파일을 실행한다.
import re,sys
sys.path.insert(0,'/home/claude/work/tools/woo_le26')
from _loc import load
W='/home/claude/work/'
L=load()
BAN=['아니라','다만','그날 밤','나란히','서랍','간판','것이었다','뿐이었다','계엄','윤석열','—','–','「','」','×','·','…']
PC={'연대':'헌정회복연대','민주계':'민주계 무소속','제3지대':'개혁신당','우공':'우리공화당','민노':'민주노동당'}
def take(key,name,party,now):
    t=L[key]
    i=t.index('§Y지금은:§!')
    body=t[:i]
    body=re.sub(r'^£\S+ ','',body)
    first,rest=body.split('\\n',1)
    assert name in first,(key,first)
    return '§Y%s§!  %s\\n%s§Y이 선거에서:§!\\n%s'%(name,PC[party],rest,now)
def new(name,party,born,school,career,now):
    s='§Y%s§!  %s\\n'%(name,PC[party])
    if born: s+='§Y출생:§! %s\\n'%born
    if school: s+='§Y학력:§!\\n%s\\n'%school
    s+='§Y이력:§!\\n%s\\n \\n§Y이 선거에서:§!\\n%s'%(career,now)
    return s
B={}
B['oh']=take('TFRKPHN_l6_bio_g1','오세훈','연대','헌정회복연대의 서울시장 후보입니다. 지금 이 자리를 맡고 있고,\\n정원오와의 단일화 협상이 걸려 있습니다.')
B['jwo']=take('TFRKPHN_l6_bio_o1','정원오','민주계','민주당이 해산되어 당명 없이 민주계 무소속으로\\n서울시장에 나섰습니다.')
B['kjc']=new('김정철','제3지대','1976년 10월 2일, 전라남도 여수','고려대학교 법학과, 같은 대학원 법학 박사',
 '신림동 고시학원에서 형사법 강사로 일하다 사법시험에 합격했습니다.\\n금융사기 피해자를 대리하는 변호사로 이숨투자자문 사건과\\n라임펀드 사건을 맡았습니다. 개혁신당 수석대변인과\\n법률자문위원장을 거쳐 최고위원이 됐습니다.',
 '개혁신당의 서울시장 후보입니다. 연정과의 단일화를\\n끝까지 거부하고 있습니다.')
B['kyg']=new('권영국','민노','1963년 8월 15일, 강원도 태백','포항제철공업고등학교, 서울대학교 금속공학과',
 '사법시험에 합격한 뒤 민변 노동위원장과 민주노총 초대\\n법률원장을 지냈습니다. 구의역 사고 진상조사단장과 세월호 참사\\n조사 특위위원장을 맡으며 거리의 변호사로 불렸습니다.',
 '정의당이 연정에 남자 탈당해 민주노동당으로 건너갔고,\\n서울시장에 나섰습니다.')
B['yhj']=take('TFRKPHN_l6_bio_g9','양향자','연대','헌정회복연대의 경기지사 후보입니다.')
B['cma']=take('TFRKPHN_l6_bio_o9','추미애','민주계','민주계 무소속으로 경기지사에 나섰습니다.')
B['kjy']=new('김재연','민노','1980년 10월 30일, 대구','한국외국어대학교',
 '한국외대 총학생회장을 지냈습니다. 2012년 통합진보당\\n비례대표로 제19대 국회의원에 당선됐고, 2014년 헌법재판소의 당\\n해산 결정으로 의원직을 잃었습니다. 2020년 진보당 첫 대표가\\n됐고 2022년 대선에 나섰습니다.',
 '민주노동당의 경기지사 후보입니다.')
B['phj']=take('TFRKPHN_l6_bio_g2','박형준','연대','헌정회복연대의 부산시장 후보입니다. 지금 이 자리를 맡고 있습니다.')
B['jjs']=take('TFRKPHN_le_bio_o2','전재수','민주계','민주계 무소속으로 부산시장에 나섰습니다. 박형준과 표가 갈리면\\n우리공화당이 그 틈을 노립니다.')
B['ckh']=take('TFRKPHN_le_bio_g3','추경호','연대','헌정회복연대의 대구시장 후보입니다. 보수 표를 유영하와\\n나눠 가져야 합니다.')
B['kbg']=take('TFRKPHN_le_bio_o3','김부겸','민주계','민주계 무소속으로 대구시장에 나섰습니다. 보수 표가 둘로\\n갈리기를 기다립니다.')
B['yyh']=take('TFRKPHN_jl_bio_a3','유영하','우공','우리공화당의 대구시장 후보입니다. 황교안과 서청원이\\n그의 유세를 이끕니다.')
B['lcw']=take('TFRKPHN_l6_bio_g15','이철우','연대','헌정회복연대의 경북지사 후보로 3선에 도전합니다. 우리공화당으로\\n옮긴 김재원과 맞붙습니다.')
B['kjw']=take('TFRKPHN_le_bio_g15','김재원','우공','패전 뒤 탈당 행렬을 따라 우리공화당으로 옮겼고,\\n경북지사 후보로 이철우와 맞붙습니다.')
B['yjo']=new('윤종오','민노','1963년, 경상남도 합천','',
 '현대자동차 울산공장에서 일하며 1987년 노동자 대투쟁에\\n뛰어들었고, 현대자동차 노동조합 대의원을 지냈습니다. 울산\\n시의원을 거쳐 2010년 민주노동당 후보로 울산 북구청장에\\n당선됐습니다. 2016년 울산 북구에서 무소속으로 제20대\\n국회의원에 당선됐습니다.',
 '민주노동당 공동대표이자 울산시장 후보입니다.')
B['hka']=new('황교안','우공','1957년, 서울','경기고등학교, 성균관대학교 법학과',
 '1981년 사법시험에 합격해 공안 검사로 오래 일했습니다. 2013년\\n법무부 장관, 2015년 국무총리가 됐고, 2016년 대통령 권한대행을\\n맡았습니다. 2019년 자유한국당 대표를 지냈습니다.',
 '우리공화당 상임선거대책위원장입니다. 대구 서문시장에서\\n첫 유세를 시작했습니다.')
B['scw']=new('서청원','우공','1943년 4월 3일, 충청남도 천원군(지금의 천안)','중앙대학교 정치외교학과',
 '조선일보 기자를 거쳐 1981년 국회에 들어왔고, 김영삼 총재의\\n비서실장을 지냈습니다. 한나라당 대표를 지냈고 2008년 친박연대를\\n만들어 열네 석을 얻었습니다. 여덟 번 당선된 최다선 의원입니다.',
 '우리공화당 상임고문입니다. 대구와 경북 유세장에서 옛 친박\\n지지층을 불러 모읍니다.')
B['lby']=new('이백윤','민노','1977년 5월 25일, 서울','중앙대학교 (제적)',
 '학생운동으로 대학에서 제적된 뒤 동희오토 사내하청 노동자로\\n일하며 금속노조 동희오토사내하청지회장을 지냈습니다. 사회변혁\\n노동자당 충남도당 위원장을 거쳐 2022년 노동당 대선 후보로\\n나섰고, 노동당 대표를 지냈습니다.',
 '민주노동당 공동대표입니다. 노동당 계열을 이끌고 창당\\n대회에 왔습니다.')
G={'cap':('후보 소개: 서울과 경기',['oh','jwo','kjc','kyg','yhj','cma','kjy']),
   'yn':('후보 소개: 영남',['phj','jjs','ckh','kbg','yyh','lcw','kjw','yjo']),
   'ends':('후보 소개: 양 끝의 지도부',['hka','scw','lby'])}
for v in B.values():
    for b in BAN: assert b not in v,(b,v[:20])
loc={}
for g,(n,ks) in G.items():
    loc['TFRKPHN_woo_le_info_%s'%g]=n
    loc['TFRKPHN_woo_le_info_%s_desc'%g]='\\n\\n'.join(B[k] for k in ks)
loc['TFRKPHN_woo_le_info_tt']='후보 소개입니다. 누르는 결정이 아닙니다.'
y='l_korean:\n # [안내] 우원식 지방선거 후보 소개 (tools/woo_le26/bios.py)\n'+''.join(' %s:0 "%s"\n'%(k,v) for k,v in loc.items())
open(W+'localisation/korean/TFRKPHN_woo_le26_bios_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write(y)
p=W+'common/decisions/TFRKPHN_woo_le26_decisions.txt'
s=open(p,encoding='utf-8').read()
if 'TFRKPHN_woo_le_info_cap' not in s:
    blk=''.join('''	TFRKPHN_woo_le_info_%s = {
		icon = generic_research
		available = { custom_trigger_tooltip = { tooltip = TFRKPHN_woo_le_info_tt always = no } }
		ai_will_do = { factor = 0 }
	}
'''%g for g in G)
    s=s.rstrip()
    assert s.endswith('}')
    s=s[:-1]+blk+'}\n'
    open(p,'w',encoding='utf-8',newline='\n').write(s)
print('bios', {g:len(loc['TFRKPHN_woo_le_info_%s_desc'%g]) for g in G})
