# [안내] 내각제 국회(삼김) 정당 지도자 얼굴 (2026-12-16 사용자 "그래", 4순위).
# 1) 국회 패널의 정당 줄 툴팁(TFRKPHN_parl_t_legN_tt)에 지도자 얼굴과 소개를 붙인다. 원래 글은 그대로 두고 z24 replace 파일로 덮는다.
# 2) 「첫 번째 총선」(7133) 선택지에 네 당 지도자의 작은 얼굴 한 줄.
# 진보 계열: 민주노동당이 섰으면(TFRKPHN_woo_dlp) 윤종오·이백윤, 아니면 심상정. 신민당 허영, 헌정회복연대 김무성, 우리공화당 황교안.
import re,os,sys
sys.path.insert(0,'/home/claude/work/tools/woo_le26')
from _loc import load
from PIL import Image
W='/home/claude/work/'
L=load()
KP='/tmp/claude-0/-home-claude/055f542b-8f03-5118-8c48-a2ad76f47cfc/scratchpad/kpl/leaders/KOR/'
BAN=['아니라','다만','그날 밤','·','…','—','「','」']
def bio(name,role,career): return '§Y%s§!  %s\\n'%(name,role)+career.replace('\n','\\n')
B={'yjo':('gfx/leaders/KOR/KOR_yoon_jong_o.png',KP+'KOR_yoon_jong_o.png',bio('윤종오','민주노동당 공동대표','현대자동차 노동자 출신으로 울산 북구청장과 국회의원을 지냈습니다.')),
 'lby':('gfx/leaders/KOR/KOR_lee_baek_yoon.png',KP+'KOR_lee_baek_yoon.png',bio('이백윤','민주노동당 공동대표','동희오토 사내하청 노동자 출신으로 노동당 대표를 지냈습니다.')),
 'sim':('gfx/leaders/KOR/KOR_sim_sang_jung.png',KP+'KOR_sim_sang_jung.png',bio('심상정','진보 계열','구로공단 노동운동가 출신으로 정의당 대표를 지냈습니다.')),
 'heo':('gfx/leaders/KOR/TFRKPHN_heo_young.png',W+'gfx/leaders/KOR/TFRKPHN_heo_young.png',bio('허영','신민당 대표','원로 헌법학자로 초대 헌법재판연구원장을 지냈습니다. 어느 김씨\n쪽에도 속하지 않고 두 김씨의 당을 묶습니다.')),
 'kms':('gfx/leaders/KOR/TFRKPHN_kms.png',W+'gfx/leaders/KOR/TFRKPHN_kms.png',bio('김무성','헌정회복연대','여섯 번 국회의원에 당선됐고 새누리당 대표를 지냈습니다. 평생\n내각제를 주장해 온 사람입니다.')),
 'hka':('gfx/leaders/KOR/KOR_hwang_kyo_ahn.png',KP+'KOR_hwang_kyo_ahn.png',bio('황교안','우리공화당','국무총리와 대통령 권한대행을 지냈고, 조원진이 물러난 뒤\n우리공화당을 이끕니다.'))}
for k,(g,f,b) in B.items():
    for x in BAN: assert x not in b,(k,x)
SD=W+'gfx/interface/TFRKPHN_pick_small/'; os.makedirs(SD,exist_ok=True)
for k,(g,f,b) in B.items(): Image.open(f).convert('RGB').resize((78,105),Image.LANCZOS).save(SD+'parl_%s.png'%k)
PAD='\\n'*8; PAD2='\\n'*9; SP3='\\n'*4; SP4='\\n'*5
def big(ks): return '\\n§W------------§!\\n§Y당을 이끄는 사람§!'+PAD+'   '+'   '.join('£GFX_TFRKPHN_plf_%s'%k for k in ks)+PAD2+'\\n \\n'.join(B[k][2] for k in ks)
loc={}
loc['TFRKPHN_parl_t_leg1_tt']=L['TFRKPHN_parl_t_leg1_tt']+'[TFRKPHN_parl_lead1]'
loc['TFRKPHN_parl_lead1_dlp']=big(['yjo','lby']); loc['TFRKPHN_parl_lead1_sim']=big(['sim'])
loc['TFRKPHN_parl_t_leg2_tt']=L['TFRKPHN_parl_t_leg2_tt']+big(['heo'])
loc['TFRKPHN_parl_t_leg3_tt']=L['TFRKPHN_parl_t_leg3_tt']+big(['kms'])
loc['TFRKPHN_parl_t_leg4_tt']=L['TFRKPHN_parl_t_leg4_tt']+big(['hka'])
row=lambda ks: SP3+'  '+' '.join('£GFX_TFRKPHN_pls_%s'%k for k in ks)+SP4
loc['TFRKPHN_parl_7133_a']='§Y각 당을 이끄는 사람들§![TFRKPHN_parl_7133_row]'
loc['TFRKPHN_parl_7133_row_dlp']=row(['yjo','heo','kms','hka'])+'§W진보 계열§! 윤종오, 이백윤   §R신민당§! 허영   §B헌정회복연대§! 김무성   §G우리공화당§! 황교안'
loc['TFRKPHN_parl_7133_row_sim']=row(['sim','heo','kms','hka'])+'§W진보 계열§! 심상정   §R신민당§! 허영   §B헌정회복연대§! 김무성   §G우리공화당§! 황교안'
y='l_korean:\n # [안내] 내각제 국회 정당 지도자 얼굴 (tools/parl_faces/build.py). 원래 툴팁을 덮어쓴다.\n'+''.join(' %s:0 "%s"\n'%(k,v) for k,v in loc.items())
open(W+'localisation/korean/replace/zzzzzzzzzzzzzzzzzzzzzzzz_TFRKPHN_zzparl_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write(y)
sl='''# [안내] 내각제 국회 진보 계열 지도자. tools/parl_faces/build.py 가 만든다.
defined_text = {
	name = TFRKPHN_parl_lead1
	text = { trigger = { has_country_flag = TFRKPHN_woo_dlp } localization_key = TFRKPHN_parl_lead1_dlp }
	text = { localization_key = TFRKPHN_parl_lead1_sim }
}
defined_text = {
	name = TFRKPHN_parl_7133_row
	text = { trigger = { has_country_flag = TFRKPHN_woo_dlp } localization_key = TFRKPHN_parl_7133_row_dlp }
	text = { localization_key = TFRKPHN_parl_7133_row_sim }
}
'''
open(W+'common/scripted_localisation/TFRKPHN_parl_faces_scripted_loc.txt','w',encoding='utf-8',newline='\n').write(sl)
g='spriteTypes = {\n'
for k,(gp,f,b) in B.items():
    g+='\tspriteType = {\n\t\tname = "GFX_TFRKPHN_plf_%s"\n\t\ttexturefile = "%s"\n\t\tlegacy_lazy_load = no\n\t}\n'%(k,gp)
    g+='\tspriteType = {\n\t\tname = "GFX_TFRKPHN_pls_%s"\n\t\ttexturefile = "gfx/interface/TFRKPHN_pick_small/parl_%s.png"\n\t\tlegacy_lazy_load = no\n\t}\n'%(k,k)
g+='}\n'
open(W+'interface/TFRKPHN_parl_faces.gfx','w',encoding='utf-8',newline='\n').write(g)
p=W+'events/TFRKPHN_parl_events.txt'
raw=open(p,'rb').read(); bom=raw[:3]==b'\xef\xbb\xbf'; s=raw.decode('utf-8-sig'); crlf='\r\n' in s; s=s.replace('\r\n','\n')
a='\t\tname = tfrkphn.7133.a\n'
if 'TFRKPHN_parl_7133_a' not in s:
    assert s.count(a)==1
    s=s.replace(a,a+'\t\tcustom_effect_tooltip = TFRKPHN_parl_7133_a\t# tools/parl_faces\n')
    open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+(s.replace('\n','\r\n') if crlf else s).encode())
print('ok')
