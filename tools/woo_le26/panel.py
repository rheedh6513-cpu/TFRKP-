# [안내] 우원식 지방선거 결정 탭 위 패널 (2026-12-16 사용자 "3파전 있잖음 그거처럼").
# 지역별 후보 초상(52x70)과 이름, 정당 띠. 초상에 마우스를 올리면 TFRKPHN_wb_<id> 소개가 뜬다.
# 배경(지역 이름, 후보 이름, 정당 띠)은 그림에 굽고, 초상만 iconType 으로 놓아 툴팁을 단다.
# bios.py 가 끝에서 실행한다.
import os
from PIL import Image, ImageDraw, ImageFont
W='/home/claude/work/'
KP='/tmp/claude-0/-home-claude/055f542b-8f03-5118-8c48-a2ad76f47cfc/scratchpad/kpl/leaders/KOR/'
LD=W+'gfx/leaders/KOR/'
OUT=W+'gfx/interface/gui/TFRKPHN_woo_le/'
os.makedirs(OUT,exist_ok=True)
FB=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',13,index=1)
FT=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',17,index=1)
FR=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',14,index=1)
COL={'연대':(40,34,130),'민주계':(196,48,40),'제3지대':(236,120,20),'우공':(0,167,60),'민노':(225,170,0)}
SRC={'oh':(LD+'TFRKPHN_oh_se_hoon.png','오세훈','연대'),'jwo':(KP+'KOR_chong_won_oh.png','정원오','민주계'),
 'kjc':(LD+'TFRKPHN_kim_jung_cheol.png','김정철','제3지대'),'kyg':(KP+'KOR_kwon_young_gook.png','권영국','민노'),
 'yhj':(LD+'TFRKPHN_yang_hyang_ja.png','양향자','연대'),'cma':(KP+'KOR_chu_mi_ae.png','추미애','민주계'),'kjy':(KP+'KOR_kim_jae_yeon.png','김재연','민노'),
 'phj':(LD+'TFRKPHN_park_hyeong_joon.png','박형준','연대'),'jjs':(LD+'TFRKPHN_chun_jae_soo.png','전재수','민주계'),
 'ckh':(LD+'TFRKPHN_choo_kyung_ho.png','추경호','연대'),'kbg':(KP+'KOR_kim_bu_gyeom.png','김부겸','민주계'),'yyh':(LD+'TFRKPHN_yoo_young_ha.png','유영하','우공'),
 'yjo':(KP+'KOR_yoon_jong_o.png','윤종오','민노'),'lcw':(LD+'TFRKPHN_lee_cheol_woo.png','이철우','연대'),'kjw':(LD+'TFRKPHN_kim_jae_won.png','김재원','우공'),
 'hka':(KP+'KOR_hwang_kyo_ahn.png','황교안','우공'),'scw':(LD+'TFRKPHN_seo_cheong_won.png','서청원','우공'),'lby':(KP+'KOR_lee_baek_yoon.png','이백윤','민노')}
ROWS=[[('서울',['oh','jwo','kjc','kyg']),('경기',['yhj','cma','kjy'])],
      [('부산',['phj','jjs']),('대구',['ckh','kbg','yyh']),('울산',['yjo'])],
      [('경북',['lcw','kjw']),('양 끝의 지도부',['hka','scw','lby'])]]
PW,PH=52,70; CELL=58; ROWH=116; TOP=40
BW,BH=484,TOP+ROWH*len(ROWS)+26
bg=Image.new('RGB',(BW,BH),(30,31,34)); d=ImageDraw.Draw(bg)
for y in range(BH):
    c=int(34+10*y/BH); d.line([(0,y),(BW,y)],fill=(c,c,c+4))
d.rectangle([0,0,BW-1,BH-1],outline=(120,110,80))
d.text((12,10),'아홉 번째 지방선거 주요 후보',font=FT,fill=(235,215,160))
d.text((BW-12,14),'초상에 마우스를 올리면 소개',font=FB,fill=(160,160,150),anchor='ra')
pos={}
for r,row in enumerate(ROWS):
    y0=TOP+r*ROWH; x=12
    for label,ids in row:
        d.text((x,y0),label,font=FR,fill=(235,215,160))
        for i,k in enumerate(ids):
            cx=x+i*CELL; py=y0+20
            pos[k]=(cx,py)
            f,n,pt=SRC[k]
            d.rectangle([cx-1,py-1,cx+PW,py+PH],outline=(90,90,90))
            d.rectangle([cx,py+PH+1,cx+PW-1,py+PH+5],fill=COL[pt])
            d.text((cx+PW//2,py+PH+14),n,font=FB,fill=(235,235,225),anchor='mm')
            Image.open(f).convert('RGB').resize((PW,PH),Image.LANCZOS).save(OUT+'f_%s.png'%k)
        x+=len(ids)*CELL+18
    d.line([(10,y0+ROWH-1),(BW-10,y0+ROWH-1)],fill=(70,70,70))
# 범례
lx=12; ly=BH-20
for pt,nm in (('연대','헌정회복연대'),('민주계','민주계 무소속'),('제3지대','개혁신당'),('우공','우리공화당'),('민노','민주노동당')):
    d.rectangle([lx,ly+3,lx+10,ly+13],fill=COL[pt]); d.text((lx+14,ly),nm,font=FB,fill=(200,200,190)); lx+=14+FB.getlength(nm)+14
bg.save(OUT+'bg.png')
g='spriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_woo_le_bg" texturefile = "gfx/interface/gui/TFRKPHN_woo_le/bg.png" }\n'
g+=''.join('\tspriteType = { name = "GFX_TFRKPHN_woo_le_f_%s" texturefile = "gfx/interface/gui/TFRKPHN_woo_le/f_%s.png" }\n'%(k,k) for k in SRC)+'}\n'
open(W+'interface/TFRKPHN_woo_le_panel.gfx','w',encoding='utf-8',newline='\n').write(g)
gui='''# [안내] 우원식 지방선거 결정 탭 위 후보 패널. tools/woo_le26/panel.py 가 만든다.
guiTypes = {
	containerWindowType = {
		name = "TFRKPHN_woo_le_container"
		size = { width = 100%%%% height = %d }
		containerWindowType = {
			name = "TFRKPHN_woo_le_panel"
			position = { x = 0 y = 0 }
			size = { width = 500 height = %d }
			clipping = yes
			background = { name = "background" spriteType = "GFX_tiled_decisions_bg_small" alwaystransparent = yes }
			iconType = { name = "TFRKPHN_woo_le_bgi" position = { x = 8 y = 6 } spriteType = "GFX_TFRKPHN_woo_le_bg" alwaystransparent = yes }
'''%(BH+14,BH+12)
for k,(x,y) in pos.items():
    gui+='\t\t\ticonType = { name = "TFRKPHN_woo_le_f_%s" position = { x = %d y = %d } spriteType = "GFX_TFRKPHN_woo_le_f_%s" pdx_tooltip = "TFRKPHN_wb_%s" }\n'%(k,x+8,y+6,k,k)
gui+='\t\t}\n\t}\n}\n'
open(W+'interface/TFRKPHN_woo_le_panel.gui','w',encoding='utf-8',newline='\n').write(gui)
sg='''# [안내] 우원식 지방선거 결정 탭 위 후보 패널. tools/woo_le26/panel.py 가 만든다.
scripted_gui = {
	TFRKPHN_woo_le_gui = {
		context_type = decision_category
		window_name = TFRKPHN_woo_le_container
	}
}
'''
open(W+'common/scripted_guis/TFRKPHN_woo_le_scripted_guis.txt','w',encoding='utf-8',newline='\n').write(sg)
# 결정 탭에 패널을 붙인다
p=W+'common/decisions/categories/TFRKPHN_woo_le26_decision_categories.txt'
s=open(p,encoding='utf-8').read()
if 'scripted_gui' not in s:
    s=s.replace('\tpriority = 213\n','\tpriority = 213\n\tscripted_gui = TFRKPHN_woo_le_gui\n',1)
    open(p,'w',encoding='utf-8',newline='\n').write(s)
print('panel',BW,BH,len(pos))
