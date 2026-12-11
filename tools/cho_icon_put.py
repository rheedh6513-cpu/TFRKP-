# [안내] 사용자가 준 그림을 조원진 중점 아이콘으로 붙인다: python3 tools/cho_icon_put.py 그림경로 중점번호(예 18)
import sys, re
from PIL import Image
R='/home/claude/work/'
src, n = sys.argv[1], sys.argv[2]
im=Image.open(src).convert('RGBA'); a=im.getchannel('A')
if a.getextrema()[0]<255: im=im.crop(a.getbbox())
im.thumbnail((170,150),Image.LANCZOS)
c=Image.new('RGBA',(170,150),(0,0,0,0)); c.alpha_composite(im,((170-im.width)//2,(150-im.height)//2))
c.save(R+'gfx/interface/goals/TFRKPHN_cho_f%s.png'%n)
bg=Image.new('RGBA',(170,150),(55,58,64,255)); bg.alpha_composite(c); bg.resize((340,300)).save('/home/claude/out/check_f%s.png'%n)
g=R+'interface/TFRKPHN_cho_focus_icons.gfx'; gs=open(g,encoding='utf-8').read()
if 'GFX_focus_TFRKPHN_cho_f%s"'%n not in gs:
    gs=gs.rstrip()[:-1].rstrip()+'\n\tspriteType = { name = "GFX_focus_TFRKPHN_cho_f%s" texturefile = "gfx/interface/goals/TFRKPHN_cho_f%s.png" }\n}\n'%(n,n); open(g,'w',encoding='utf-8').write(gs)
p=R+'common/national_focus/TFRKPHN_cho_focus.txt'; raw=open(p,'rb').read(); s=raw.decode('utf-8-sig')
m=re.search(r'(id = TFRKPHN_cho_%s\b.*?icon = )(\S+)'%n,s,re.S)
print('이전 아이콘', m.group(2), '크기', im.size)
s=s[:m.start(2)]+'GFX_focus_TFRKPHN_cho_f%s'%n+s[m.end(2):]
open(p,'wb').write((b'\xef\xbb\xbf' if raw.startswith(b'\xef\xbb\xbf') else b'')+s.encode('utf-8'))
