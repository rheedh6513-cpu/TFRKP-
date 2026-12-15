# [안내] 우원식 지방선거 사건 그림: 후보 초상을 나란히 놓은 대진 그림 (500x250). 초상은 우리 모드와 본편 KP 초상.
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W='/home/claude/work/'
KP='/tmp/claude-0/-home-claude/055f542b-8f03-5118-8c48-a2ad76f47cfc/scratchpad/kpl/leaders/KOR/'
L=W+'gfx/leaders/KOR/'
F=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',17,index=1)
f2=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',12,index=1)
COL={'연대':(40,34,130),'민주계':(196,48,40),'제3지대':(236,120,20),'우공':(150,20,30),'민노':(225,170,0)}
def pic(out, people):
    im=Image.new('RGB',(500,250)); d=ImageDraw.Draw(im)
    for y in range(250):
        c=int(28+22*y/250); d.line([(0,y),(500,y)],fill=(c,c-4,c+6))
    n=len(people); pw=min(int(156*0.9),(500-(n+1)*8)//n); ph=int(pw*210/156); gap=(500-n*pw)//(n+1)
    for i,(f,name,party) in enumerate(people):
        p=Image.open(f).convert('RGB').resize((pw,ph),Image.LANCZOS)
        x=gap+i*(pw+gap); y=max(8,(250-ph-40)//2)
        im.paste(p,(x,y))
        d.rectangle([x,y+ph-4,x+pw,y+ph+40],fill=COL[party])
        d.text((x+pw//2,y+ph+10),name,font=F,fill=(255,255,255),anchor='mm')
        lab={'연대':'헌정회복연대','민주계':'민주계 무소속','제3지대':'개혁신당','우공':'우리공화당','민노':'민주노동당'}[party]
        d.text((x+pw//2,y+ph+29),lab,font=f2,fill=(245,240,230),anchor='mm')
    im.save(W+'gfx/event_pictures/'+out)
pic('TFRKPHN_woo_le_seoul.png',[(L+'TFRKPHN_oh_se_hoon.png','오세훈','연대'),(KP+'KOR_chong_won_oh.png','정원오','민주계'),(L+'TFRKPHN_kim_jung_cheol.png','김정철','제3지대'),(KP+'KOR_kwon_young_gook.png','권영국','민노')])
pic('TFRKPHN_woo_le_orp.png',[(KP+'KOR_hwang_kyo_ahn.png','황교안','우공'),(L+'TFRKPHN_seo_cheong_won.png','서청원','우공'),(L+'TFRKPHN_yoo_young_ha.png','유영하','우공'),(L+'TFRKPHN_kim_jae_won.png','김재원','우공')])
pic('TFRKPHN_woo_le_dlp.png',[(KP+'KOR_yoon_jong_o.png','윤종오','민노'),(KP+'KOR_lee_baek_yoon.png','이백윤','민노'),(KP+'KOR_kwon_young_gook.png','권영국','민노'),(KP+'KOR_kim_jae_yeon.png','김재연','민노')])
g='spriteTypes = {\n'+''.join('\tspriteType = { name = "GFX_TFRKPHN_woo_le_%s" texturefile = "gfx/event_pictures/TFRKPHN_woo_le_%s.png" }\n'%(k,k) for k in ('seoul','orp','dlp'))+'}\n'
open(W+'interface/TFRKPHN_woo_le26_pics.gfx','w',encoding='utf-8',newline='\n').write(g)
print('ok')
