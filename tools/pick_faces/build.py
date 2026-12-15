# [안내] 사람을 고르는 사건의 선택지 툴팁에 얼굴과 소개 (2026-12-16 사용자 "그래", 2순위).
# 7028 안철수·심상정 단일화(선택지마다 그 사람), 7063 신민당 김부겸·김동연, 7734 여당 후계 김진태·김문수, 7660 국민의힘 경선 이인제·오세훈.
# 툴팁 안 초상은 국회 탭과 같은 방식(빈 줄 8개, 그림, 빈 줄 9개). 경력은 모드와 본편의 인물 소개에서 줄였다.
import re
W='/home/claude/work/'
BAN=['아니라','다만','그날 밤','·','…','—','「','」']
def bio(name,born,school,career):
    s='§Y%s§!\\n'%name
    if born: s+='§Y출생:§! %s\\n'%born
    if school: s+='§Y학력:§! %s\\n'%school
    return s+'§Y이력:§!\\n'+career.replace('\n','\\n')
F={'ahn':('gfx/leaders/KOR/TFRKPHN_ahn_cheol_soo.png',bio('안철수','1962년, 부산','서울대학교 의과대학','의사였다가 컴퓨터 백신을 만들어 무료로 나눠 주며 이름을 알렸고,\n1995년 안철수연구소를 세웠습니다. 2013년 서울 노원병 보궐선거로\n국회에 들어갔고, 2016년 국민의당을 만들어 총선에서 서른여덟 석을\n얻었습니다. 2017년 대선에서 3위를 했습니다.')),
 'sim':('gfx/leaders/KOR/KOR_sim_sang_jung.png',bio('심상정','1959년, 경기도 파주','서울대학교 역사교육과','대학을 나와 구로공단에서 노동운동을 했습니다. 2004년 민주노동당\n비례대표로 국회에 들어갔고, 고양 덕양갑에서 세 번 당선됐습니다.\n정의당 대표를 지냈고 두 번 대통령 선거에 나섰습니다.')),
 'kbg':('gfx/leaders/KOR/KOR_kim_bu_gyeom.png',bio('김부겸','1958년, 경상북도 상주','서울대학교 정치학과','경기 군포에서 세 번 국회의원이 된 뒤, 대구에서 두 번 떨어지고\n세 번째에 대구 수성갑에서 당선됐습니다. 행정안전부 장관을 거쳐\n2021년 국무총리에 올랐습니다. 지역 균형을 당의 둘째 강령으로\n넣었습니다.')),
 'kdy':('gfx/leaders/KOR/TFRKPHN_kdy.png',bio('김동연','1957년, 충청북도 음성','','상업고등학교를 나와 은행에 다니며 야간 대학을 마치고 행정고시와\n입법고시에 합격했습니다. 국무조정실장과 아주대학교 총장을 거쳐\n2017년 경제부총리가 됐고, 2022년 경기도지사에 당선됐습니다.\n나랏빚 상환을 당의 첫 강령으로 넣었습니다.')),
 'kjt':('gfx/leaders/KOR/TFRKPHN_kim_jin_tae.png',bio('김진태','1964년, 강원도 춘천','서울대학교 법과대학','검사로 일하며 원주지청장을 지냈고, 2012년 춘천에서 국회의원에\n당선돼 재선했습니다. 2022년 강원도지사가 된 뒤 조원진 정부의\n내무부 장관으로 경찰과 지방 행정을 맡았습니다.')),
 'kms':('gfx/leaders/KOR/KOR_kim_moon_soo.png',bio('김문수','1951년, 경상북도 영천','서울대학교 경영학과','1970년대와 80년대 공단에 들어가 노동운동을 하다 옥살이를\n했습니다. 1990년대 보수 정당으로 옮겨 부천에서 세 번 국회의원에\n당선됐고, 2006년부터 두 번 경기도지사를 지냈습니다.')),
 'lij':('gfx/leaders/KOR/TFRKPHN_lee_in_je.png',bio('이인제','1948년, 충청남도 논산','서울대학교 법과대학','판사와 노동 변호사로 일하다 1988년 국회에 들어갔습니다. 김영삼\n정부의 첫 노동부 장관으로 고용보험을 도입했고, 1995년 첫 민선\n경기도지사가 됐습니다. 1997년 대선에서 3위를 했고 여섯 번\n국회의원에 당선됐습니다. 홍준표 정부의 국무총리입니다.')),
 'oh':('gfx/leaders/KOR/TFRKPHN_oh_se_hoon.png',bio('오세훈','1961년, 서울','고려대학교 법학과','변호사로 일하다 2000년 서울 강남을에서 국회의원에 당선됐습니다.\n2006년 서울시장에 당선돼 재선했고, 2011년 무상급식 주민투표\n뒤 물러났다가 2021년 보궐선거로 다시 서울시장이 됐습니다.'))}
for k,(f,b) in F.items():
    for x in BAN: assert x not in b,(k,x)
PAD='\\n'*8; PAD2='\\n'*9
def tt(title,ks):
    return '§Y%s§!'%title+PAD+'   '+'   '.join('£GFX_TFRKPHN_pf_%s'%k for k in ks)+PAD2+'\\n \\n'.join(F[k][1] for k in ks)
LOC={'TFRKPHN_pick_7028_ahn':tt('단일 후보: 안철수',['ahn']),'TFRKPHN_pick_7028_sim':tt('단일 후보: 심상정',['sim']),
     'TFRKPHN_pick_7063':tt('신민당 후보를 다투는 두 사람',['kbg','kdy']),'TFRKPHN_pick_7734':tt('여당 후계를 다투는 두 사람',['kjt','kms']),
     'TFRKPHN_pick_7660':tt('국민의힘 대선 후보를 다투는 두 사람',['lij','oh'])}
y='l_korean:\n # [안내] 사람을 고르는 사건의 얼굴과 소개 (tools/pick_faces/build.py)\n'+''.join(' %s:0 "%s"\n'%(k,v) for k,v in LOC.items())
open(W+'localisation/korean/TFRKPHN_pick_faces_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write(y)
g='spriteTypes = {\n'+''.join('\tspriteType = {\n\t\tname = "GFX_TFRKPHN_pf_%s"\n\t\ttexturefile = "%s"\n\t\tlegacy_lazy_load = no\n\t}\n'%(k,f) for k,(f,b) in F.items())+'}\n'
open(W+'interface/TFRKPHN_pick_faces.gfx','w',encoding='utf-8',newline='\n').write(g)
def edit(p,pairs):
    raw=open(W+p,'rb').read(); bom=raw[:3]==b'\xef\xbb\xbf'; s=raw.decode('utf-8-sig'); crlf='\r\n' in s; s=s.replace('\r\n','\n')
    for opt,key in pairs:
        if key in s: continue
        a='\t\tname = %s\n'%opt
        assert s.count(a)==1,(p,opt)
        s=s.replace(a,a+'\t\tcustom_effect_tooltip = %s\t# tools/pick_faces\n'%key)
    open(W+p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+(s.replace('\n','\r\n') if crlf else s).encode())
edit('events/TFRKPHN_impeach_events.txt',[('tfrkphn.7028.ahn','TFRKPHN_pick_7028_ahn'),('tfrkphn.7028.sim','TFRKPHN_pick_7028_sim')])
edit('events/TFRKPHN_samkim_events.txt',[('tfrkphn.7063.a','TFRKPHN_pick_7063')])
edit('events/TFRKPHN_heir_scale_events.txt',[('tfrkphn.7734.a','TFRKPHN_pick_7734')])
edit('events/TFRKPHN_hong_succ_events.txt',[('tfrkphn.7660.a','TFRKPHN_pick_7660')])
print('ok')
