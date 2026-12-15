# [안내] 신민당을 민주당 색으로 (2026-12-15 사용자 "신민당은 민주당 색 써").
# KP 국회 화면: 신민당은 1번 칸(민주당 막대, 0 0.305 0.635)을 쓰므로 이미 파랑.
# 의원내각제 국회 화면(TFRKPHN_parl): 점 그림의 칸 번호(1부터)는 진보 2·6, 신민당 3·7, 헌정회복연대 4·8, 우리공화당 5·9 (연정이면 +4).
#   신민당 3(빨강)·7(연한 빨강)을 민주당 파랑으로, 겹치지 않게 헌정회복연대 4(남색)·8을 국민의힘 빨강으로 바꾼다. 범례 leg2·leg3 와 범례 글자색도 맞춘다.
from PIL import Image
import re
W='/home/claude/work/'
G=W+'gfx/interface/gui/TFRKPHN_parl/'
BLUE=(0,78,162); LBLUE=(120,160,215); RED=(230,30,43); LRED=(240,150,150)
def recolor(im,box,rgb):
    px=im.load()
    for x in range(box[0],box[2]):
        for y in range(box[1],box[3]):
            r,g,b,a=px[x,y]
            if a>0: px[x,y]=(rgb[0],rgb[1],rgb[2],a)
im=Image.open(G+'dot.png').convert('RGBA')
recolor(im,(20,0,30,10),BLUE); recolor(im,(60,0,70,10),LBLUE)   # 신민당 (칸 3, 7)
recolor(im,(30,0,40,10),RED); recolor(im,(70,0,80,10),LRED)     # 헌정회복연대 (칸 4, 8)
im.save(G+'dot.png')
for f,c in (('leg2.png',BLUE),('leg3.png',RED)):
    lg=Image.open(G+f).convert('RGBA'); recolor(lg,(0,0)+lg.size,c); lg.save(G+f)
p=W+'localisation/korean/TFRKPHN_parl_l_korean.yml'; s=open(p,encoding='utf-8-sig').read()
s=s.replace('TFRKPHN_parl_t_leg2:0 "§R신민당§!','TFRKPHN_parl_t_leg2:0 "§B신민당§!').replace('TFRKPHN_parl_t_leg3:0 "§B헌정회복연대§!','TFRKPHN_parl_t_leg3:0 "§R헌정회복연대§!')
s=s.replace('TFRKPHN_parl_t_leg2_tt:0 "§R신민당§!','TFRKPHN_parl_t_leg2_tt:0 "§B신민당§!').replace('TFRKPHN_parl_t_leg3_tt:0 "§B헌정회복연대§!','TFRKPHN_parl_t_leg3_tt:0 "§R헌정회복연대§!')
s=s.replace('§R신민당 [?TFRKPHN_parl_s2|0]§!, §B헌정회복연대','§B신민당 [?TFRKPHN_parl_s2|0]§!, §R헌정회복연대')
open(p,'w',encoding='utf-8-sig',newline='\n').write(s)
import glob
for q in glob.glob(W+'localisation/korean/replace/*_TFRKPHN_heo_young_l_korean.yml'):
    t=open(q,encoding='utf-8-sig').read(); t=t.replace('"§R신민당§!','"§B신민당§!'); open(q,'w',encoding='utf-8-sig',newline='\n').write(t)
print('ok')
