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
y='l_korean:\n # [안내] 국회 탭 정당 설명의 당 지도자 (tools/na_leaders/build.py)\n'+''.join(' %s:0 "%s"\n'%(k,v) for k,v in loc.items())
open(W+'localisation/korean/TFRKPHN_na_leaders_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write(y)
g='spriteTypes = {\n'+''.join('\tspriteType = {\n\t\tname = "GFX_TFRKPHN_nl_%s"\n\t\ttexturefile = "%s"\n\t\tlegacy_lazy_load = no\n\t}\n'%(k,f) for k,(f,b) in P.items())+'}\n'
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
