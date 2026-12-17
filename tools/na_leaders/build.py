# [안내] 국회 탭 정당 설명에 당을 이끄는 사람의 얼굴과 소개 (2026-12-16 사용자 "1순위부터, 이참에 민주당이나 국힘도 쓰자").
# 민주당 이재명, 국민의힘 이준석, 헌정회복연대 김무성, 민주계 무소속 연대 김부겸, 우리공화당 조원진(우원식 정부에서는 황교안).
# 툴팁 안 초상은 신민당(허영) 설명과 같은 방식(빈 줄 8개, 그림, 빈 줄 9개).
# TFRKPHN_NA_desc 정의 글(orp_build.py 가 만든 파일)을 고쳐 새 키를 가리키게 한다. orp_build.py 를 다시 돌리면 이 파일도 다시 돌릴 것.
import sys,re
sys.path.insert(0,'/home/claude/work/tools/woo_le26')
from _loc import load
W='/home/claude/work/'
L=load()
BAN=['아니라','다만','그날 밤','·','…','—','「','」']
def bio(name,born,school,career):
    s='§Y%s§!\\n'%name
    if born: s+='§Y출생:§! %s\\n'%born
    if school: s+='§Y학력:§! %s\\n'%school
    return s+'§Y이력:§!\\n'+career
def take(key,name):
    t=L[key]; t=t[:t.index('§Y지금은:§!')]; t=re.sub(r'^£\S+ ','',t)
    first,rest=t.split('\\n',1); assert name in first
    rest=rest.rstrip()
    while rest.endswith('\\n') or rest.endswith('\\n \\n') : rest=rest[:-2].rstrip()
    rest=re.sub(r'(\\\\n)? ?$','',rest)
    return '§Y%s§!\\n'%name+rest
P={'ljm':('gfx/leaders/KOR/KOR_lee_jae_myung_president.png',bio('이재명','1963년, 경상북도 안동','중앙대학교 법학과',
   '소년공으로 공장에서 일하다 검정고시로 대학에 갔습니다. 사법시험에\\n합격해 인권 변호사로 일했고, 2010년 성남시장에 당선돼 재선했습니다.\\n2018년 경기도지사가 됐고, 2022년 대선에 민주당 후보로 나섰다가\\n졌습니다. 그해 여름 당 대표가 됐습니다.')),
 'ljs':('gfx/leaders/KOR/KOR_lee_jun_seok.png',bio('이준석','1985년, 서울','서울과학고등학교, 하버드대학교 컴퓨터과학과 경제학',
   '2011년 스물여섯 살에 한나라당 비상대책위원이 되며 정치에\\n들어섰습니다. 2021년 국민의힘 전당대회에서 이겨 헌정사 처음으로\\n30대 제1야당 대표가 됐습니다.')),
 'kms':('gfx/leaders/KOR/TFRKPHN_kms.png',bio('김무성','1951년, 부산','한양대학교 경영학과',
   '상도동계에서 정치를 배웠습니다. 1996년 부산 남구에서 처음 국회의원에\\n당선된 뒤 여섯 번 당선됐고, 2014년부터 두 해 가까이 새누리당\\n대표를 지냈습니다. 2016년 탄핵에 힘을 보탰고 2020년 국회를\\n떠났습니다. 평생 내각제를 주장해 왔습니다.')),
 'kbg':('gfx/leaders/KOR/KOR_kim_bu_gyeom.png',take('TFRKPHN_le_bio_o3','김부겸')),
 'cwj':('gfx/leaders/KOR/TFRKPHN_cho_won_jin_new.png',bio('조원진','','한국외국어대학교 정치외교학과',
   '대우그룹에서 중국 사업을 맡았고, 1987년 통일민주당 창당에\\n발기인으로 참여했습니다. 2008년 대구 달서병에서 처음 국회의원에\\n당선된 뒤 내리 세 번 당선됐고, 새누리당 원내수석부대표와 최고위원을\\n지냈습니다. 2017년 대한애국당을 만들어 대표가 됐고, 당은 뒤에\\n우리공화당으로 이름을 바꿨습니다.')),
 'hka':('gfx/leaders/KOR/KOR_hwang_kyo_ahn.png',bio('황교안','1957년, 서울','경기고등학교, 성균관대학교 법학과',
   '1981년 사법시험에 합격해 공안 검사로 오래 일했습니다. 2013년\\n법무부 장관, 2015년 국무총리가 됐고, 2016년 대통령 권한대행을\\n맡았습니다. 2019년 자유한국당 대표를 지냈고, 조원진이 물러난 뒤\\n우리공화당을 이끕니다.'))}
for k,(f,b) in P.items():
    for x in BAN: assert x not in b,(k,x)
PAD='\\n'*8; PAD2='\\n'*9
def block(k): return '\\n§W------------§!\\n§Y당을 이끄는 사람§!'+PAD+'   £GFX_TFRKPHN_nl_%s'%k+PAD2+P[k][1]
loc={}
loc['TFRKPHN_NA_dp_full']='[GetNatAsmPartyDesc]'+block('ljm')
loc['TFRKPHN_NA_ppp_full']='[GetNatAsmPartyDesc]'+block('ljs')
loc['TFRKPHN_NA_hjr_full']=L['TFRKPHN_NA_hjr_desc']+'\\n'+block('kms')
loc['TFRKPHN_NA_ind_full']=L['TFRKPHN_NA_ind_desc']+'\\n'+block('kbg')
loc['TFRKPHN_NA_orp_full_cho']=L['TFRKPHN_NA_orp_desc']+'\\n'+block('cwj')
loc['TFRKPHN_NA_orp_full_hka']=L['TFRKPHN_NA_orp_desc']+'\\n'+block('hka')

# ---- 실제 역사의 이전 당 대표들 (2026-12-16 사용자 "실제 역사에서 그 이전 당대표들도, 당 대표가 바뀌면 지도자도 바뀌게")
# 게임은 2020.1.1에 시작한다. 날짜로 고른다. 2022년 3월 대선부터는 이 모드의 역사(홍준표 정부)라 이준석, 이재명이 계속 이끈다.
# 초상이 없는 사람(이해찬, 김태년, 윤호중, 박지현, 김종인, 심재철)은 그림 없이 소개만. 그림이 오면 PIC 에 넣고 다시 돌린다.
H={
 'lhc':('gfx/leaders/KOR/TFRKPHN_lee_hae_chan.png',bio('이해찬','1952년, 충청남도 청양','서울대학교 사회학과','1974년 민청학련 사건으로 옥고를 치렀습니다. 1988년 서울 관악을에서\n처음 국회의원에 당선된 뒤 일곱 번 당선됐고, 교육부 장관과\n국무총리를 지냈습니다. 2018년 민주당 대표가 됐습니다.')),
 'lny':('gfx/leaders/KOR/TFRKPHN_lee_nak_yon.png',bio('이낙연','1952년, 전라남도 영광','서울대학교 법학과','동아일보 기자로 일하다 2000년 국회의원에 처음 당선됐고, 다섯 번\n당선됐습니다. 2014년 전라남도지사, 2017년 국무총리가 됐고,\n2020년 8월 민주당 대표가 됐습니다.')),
 'ktn':('gfx/leaders/KOR/TFRKPHN_kim_tae_nyeon.png',bio('김태년','1964년, 전라남도 순천','','경기 성남 수정에서 세 번 국회의원에 당선됐고, 2020년 원내대표가\n됐습니다. 이낙연이 대선 경선을 위해 물러나자 당 대표 직무를\n대행했습니다.')),
 'syg':('gfx/leaders/KOR/KOR_song_young_gill_president.png',bio('송영길','1963년, 전라남도 고흥','연세대학교 경영학과','인천 계양을에서 다섯 번 국회의원에 당선됐고, 2010년 인천시장이\n됐습니다. 2021년 5월 민주당 대표가 됐습니다.')),
 'yhj':('gfx/leaders/KOR/TFRKPHN_yun_ho_jung.png',bio('윤호중','1963년, 경기도 가평','서울대학교 철학과','경기 구리에서 네 번 국회의원에 당선됐고, 2021년 원내대표가\n됐습니다. 2022년 대선에서 진 뒤 공동비상대책위원장을 맡았습니다.')),
 'pjh':('gfx/leaders/KOR/TFRKPHN_park_ji_hyun.png',bio('박지현','1996년','','대학생 시절 텔레그램 성착취 사건을 처음 세상에 알린 추적단\n불꽃의 활동가입니다. 2022년 스물여섯 살에 공동비상대책위원장을\n맡았습니다.')),
 'wsh':('gfx/leaders/KOR/TFRKPHN_woo_sang_ho.png',bio('우상호','1962년, 강원도 철원','연세대학교 국어국문학과','1987년 연세대 총학생회장으로 6월 항쟁에 섰습니다. 서울 서대문갑에서\n네 번 국회의원에 당선됐고, 2016년 원내대표를 지냈습니다. 2022년\n6월 비상대책위원장을 맡았습니다.')),
 'hka2':('gfx/leaders/KOR/KOR_hwang_kyo_ahn.png',bio('황교안','1957년, 서울','경기고등학교, 성균관대학교 법학과','공안 검사로 오래 일했고 법무부 장관과 국무총리를 지냈으며, 2016년\n대통령 권한대행을 맡았습니다. 2019년 자유한국당 대표가 됐고,\n2020년 2월 미래통합당을 출범시켰습니다.')),
 'sjc':('gfx/leaders/KOR/TFRKPHN_shim_jae_chul.png',bio('심재철','1958년, 광주','서울대학교 국어국문학과','1980년 서울대 총학생회장으로 서울의 봄을 이끌었습니다. MBC 기자를\n거쳐 경기 안양 동안을에서 다섯 번 국회의원에 당선됐고, 국회부의장과\n원내대표를 지냈습니다. 총선 패배 뒤 대표 권한대행을 맡았습니다.')),
 'jhy':('gfx/leaders/KOR/KOR_joo_ho_young.png',bio('주호영','1960년, 경상북도 울진','영남대학교 법학과','판사로 일하다 2004년 대구 수성을에서 처음 국회의원에 당선됐고,\n다섯 번 당선됐습니다. 특임장관을 지냈고, 원내대표로서 대표\n권한대행을 맡았습니다.')),
 'yhh':('gfx/leaders/KOR/TFRKPHN_yoon_han_hong.png',bio('윤한홍','','','행정고시로 공직에 들어와 서울시청에서 열여덟 해, 청와대에서 다섯 해를\n일했습니다. 홍준표 경남지사 아래서 행정부지사를 지낸 대표적인\n친홍계입니다. 2016년 창원 마산회원에서 국회의원에 당선된 뒤 내리\n세 번 당선됐습니다.\n§Y지금은:§! 이인제 정부에서 국민의힘을 이끌며 홍준표 정부의 노선을\n지킵니다.')),
 'ysm':('gfx/leaders/KOR/TFRKPHN_yoo_seong_min.png',bio('유승민','1958년, 대구','서울대학교 경제학과, 미국 위스콘신대학교 경제학 박사','한국개발연구원 연구위원을 거쳐 2004년 국회에 들어왔고, 대구 동을에서\n네 번 당선됐습니다. 2015년 새누리당 원내대표를 지냈고, 2017년\n바른정당 대선 후보로 나섰습니다. 보수 개혁파의 맏형입니다.\n§Y지금은:§! 오세훈 정부에서 소장파를 이끌고 국민의힘 대표가 됐습니다.')),
 'jcr':('gfx/leaders/KOR/KOR_jeong_chung_rae.png',bio('정청래','1965년, 충청남도 금산','건국대학교 산업공학과','1989년 주한 미국대사관저 점거 농성으로 옥고를 치렀습니다. 2004년 서울\n마포을에서 처음 국회의원에 당선된 뒤 네 번 당선됐습니다. 2016년\n공천에서 배제되고도 당을 떠나지 않았습니다.')),
 'kmsk':('gfx/leaders/KOR/KOR_kim_min_seok.png',bio('김민석','1964년, 서울','서울대학교 사회학과','서울대 총학생회장으로 학생운동을 이끌다 옥고를 치렀습니다. 1996년\n서른두 살에 서울 영등포을에서 국회의원에 당선됐고, 2002년 서울시장\n선거에 나섰습니다. 2020년 같은 지역구에서 다시 국회에 들어왔습니다.')),
 'kji':('gfx/leaders/KOR/TFRKPHN_kim_chong_in.png',bio('김종인','1940년, 서울','독일 뮌스터대학교 경제학 박사','비례대표로 다섯 번 국회의원이 됐고, 보건사회부 장관과 청와대\n경제수석을 지냈습니다. 1987년 헌법의 경제민주화 조항을 만들었습니다.\n2016년 민주당 비상대책위원회 대표를 지냈고, 2020년 6월 미래통합당\n비상대책위원장이 됐습니다.')),
}
for k,(f,b) in H.items():
    for x in BAN: assert x not in b,(k,x)
    P[k]=(f,b.replace('\n','\\n'))
def blockm(ks,title='당을 이끄는 사람'):
    pics=[k for k in ks if P[k][0]]
    s='\\n§W------------§!\\n§Y%s§!'%title
    if pics: s+=PAD+'   '+'   '.join('£GFX_TFRKPHN_nl_%s'%k for k in pics)+PAD2
    else: s+='\\n'
    return s+'\\n \\n'.join(P[k][1] for k in ks)
DPT=[('2020.8.29',['lhc'],'당을 이끄는 사람'),('2021.3.9',['lny'],'당을 이끄는 사람'),('2021.5.2',['ktn'],'당 대표 직무대행'),('2022.3.11',['syg'],'당을 이끄는 사람'),
     ('2022.6.10',['yhj','pjh'],'공동비상대책위원장'),('2022.8.28',['wsh'],'비상대책위원장'),(None,['ljm'],'당을 이끄는 사람')]
PPT=[('2020.4.16',['hka2'],'당을 이끄는 사람'),('2020.5.8',['sjc'],'당 대표 권한대행'),('2020.6.1',['jhy'],'당 대표 권한대행'),('2021.4.8',['kji'],'비상대책위원장'),
     ('2021.6.11',['jhy'],'당 대표 권한대행'),(None,['ljs'],'당을 이끄는 사람')]
SLX='# [안내] 국회 탭 민주당계, 보수정당 칸의 당 지도자를 날짜로 고른다. tools/na_leaders/build.py 가 만든다.\n'
for nm,T in (('dp',DPT),('ppp',PPT)):
    SLX+='defined_text = {\n\tname = TFRKPHN_NA_%s_lead\n'%nm
    if nm=='dp':
        SLX+='\ttext = { trigger = { has_country_flag = TFRKPHN_dp_ldr_kmsk } localization_key = TFRKPHN_NA_dp_lead_kmsk }\t# 야당 참패 뒤 대표 교체 (tools/dp_ldr)\n'
        SLX+='\ttext = { trigger = { has_country_flag = TFRKPHN_dp_ldr_jcr } localization_key = TFRKPHN_NA_dp_lead_jcr }\n'
        loc['TFRKPHN_NA_dp_lead_kmsk']=blockm(['kmsk']); loc['TFRKPHN_NA_dp_lead_jcr']=blockm(['jcr'])
    if nm=='ppp':
        loc['TFRKPHN_NA_ppp_lead_yhh']=blockm(['yhh'],'당을 이끄는 사람 (친홍계)'); loc['TFRKPHN_NA_ppp_lead_ysm']=blockm(['ysm'],'당을 이끄는 사람 (소장파)')
        SLX+='\ttext = { trigger = { has_country_flag = TFRKPHN_ppp_ldr_yhh } localization_key = TFRKPHN_NA_ppp_lead_yhh }\t# 경선 중 대표 선출 (tfrkphn.7906)\n'
        SLX+='\ttext = { trigger = { has_country_flag = TFRKPHN_ppp_ldr_ysm } localization_key = TFRKPHN_NA_ppp_lead_ysm }\n'
        SLX+='\ttext = { trigger = { has_country_flag = TFRKPHN_successor_lee_in_je } localization_key = TFRKPHN_NA_ppp_lead_yhh }\t# 이인제 당선이면 친홍계\n'
        SLX+='\ttext = { trigger = { has_country_flag = TFRKPHN_successor_oh_se_hoon } localization_key = TFRKPHN_NA_ppp_lead_ysm }\t# 오세훈 당선이면 소장파\n'
    for i,(d,ks,ti) in enumerate(T):
        key='TFRKPHN_NA_%s_lead%d'%(nm,i); loc[key]=blockm(ks,ti)
        SLX+='\ttext = { %slocalization_key = %s }\n'%(('trigger = { date < %s } '%d) if d else '',key)
    SLX+='}\n'
open(W+'common/scripted_localisation/TFRKPHN_na_leaders_scripted_loc.txt','w',encoding='utf-8',newline='\n').write(SLX)
loc['TFRKPHN_NA_dp_full']='[GetNatAsmPartyDesc][TFRKPHN_NA_dp_lead]'
loc['TFRKPHN_NA_ppp_full']='[GetNatAsmPartyDesc][TFRKPHN_NA_ppp_lead]'
y='l_korean:\n # [안내] 국회 탭 정당 설명의 당 지도자 (tools/na_leaders/build.py)\n'+''.join(' %s:0 "%s"\n'%(k,v) for k,v in loc.items())
open(W+'localisation/korean/TFRKPHN_na_leaders_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write(y)
g='spriteTypes = {\n'+''.join('\tspriteType = {\n\t\tname = "GFX_TFRKPHN_nl_%s"\n\t\ttexturefile = "%s"\n\t\tlegacy_lazy_load = no\n\t}\n'%(k,f) for k,(f,b) in P.items() if f)+'}\n'
open(W+'interface/TFRKPHN_na_leaders.gfx','w',encoding='utf-8',newline='\n').write(g)
p=W+'common/scripted_localisation/TFRKPHN_natasm_orp_scripted_localisation.txt'
raw=open(p,'rb').read(); bom=raw[:3]==b'\xef\xbb\xbf'; s=raw.decode('utf-8-sig'); crlf='\r\n' in s; s=s.replace('\r\n','\n')
if 'TFRKPHN_NA_dp_full' not in s:
    i=s.index('\tname = TFRKPHN_NA_desc\n'); j=s.index('\n}\n',i)
    blk=s[i:j]
    b2=blk.replace('localization_key = TFRKPHN_NA_hjr_desc }','localization_key = TFRKPHN_NA_hjr_full }')
    b2=b2.replace('localization_key = TFRKPHN_NA_ind_desc }','localization_key = TFRKPHN_NA_ind_full }')
    b2=b2.replace('\ttext = { trigger = { check_variable = { KOR_NatAsm_faction = 6 } } localization_key = TFRKPHN_NA_orp_desc }',
        '\ttext = { trigger = { check_variable = { KOR_NatAsm_faction = 6 } has_country_flag = TFRKPHN_woo_pres } localization_key = TFRKPHN_NA_orp_full_hka }\n\ttext = { trigger = { check_variable = { KOR_NatAsm_faction = 6 } } localization_key = TFRKPHN_NA_orp_full_cho }')
    b2=b2.replace('\ttext = { localization_key = TFRKPHN_NA_kp_desc }',
        '\ttext = { trigger = { check_variable = { KOR_NatAsm_faction = 1 } NOT = { check_variable = { NA_show_DPK = 3 } } } localization_key = TFRKPHN_NA_dp_full }	# tools/na_leaders\n\ttext = { trigger = { check_variable = { KOR_NatAsm_faction = 2 } } localization_key = TFRKPHN_NA_ppp_full }\n\ttext = { localization_key = TFRKPHN_NA_kp_desc }')
    assert b2.count('_full')==6,b2.count('_full')
    s=s.replace(blk,b2)
    open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+(s.replace('\n','\r\n') if crlf else s).encode())
print('ok')
