# [안내] 홍준표 트리 중점 아이콘 붙이기: python3 tools/hong_icon_put.py 그림폴더 (파일 이름 앞부분이 번호, 예 b03_01_승리의날.png)
# 투명 여백을 잘라 170x150 칸에 꽉 차게 맞추고, interface/TFRKPHN_hong_focus_icons.gfx 에 등록, 중점 icon 을 바꾼다.
import sys,re,glob,os
from PIL import Image
R='/home/claude/work/'
src=sys.argv[1]
G=R+'interface/TFRKPHN_hong_focus_icons.gfx'
sp={}
if os.path.exists(G):
    for m in re.finditer(r'name = "(\S+)" texturefile = "(\S+)"',open(G,encoding='utf-8').read()): sp[m.group(1)]=m.group(2)
p=R+'common/national_focus/TFRKPHN_hong_focus.txt'; raw=open(p,'rb').read(); s=raw.decode('utf-8-sig')
done=[];miss=[]
for f in sorted(glob.glob(src+'/*.png')):
    b=os.path.basename(f); n=re.match(r'(b\d\d_\d\d)',b).group(1)
    im=Image.open(f).convert('RGBA'); a=im.getchannel('A')
    if a.getextrema()[0]<255: im=im.crop(a.getbbox())
    im.thumbnail((170,150),Image.LANCZOS)
    if im.width<160 and im.height<142:
        sc=min(170/im.width,150/im.height); im=im.resize((round(im.width*sc),round(im.height*sc)),Image.LANCZOS)
    c=Image.new('RGBA',(170,150),(0,0,0,0)); c.alpha_composite(im,((170-im.width)//2,(150-im.height)//2))
    tex='gfx/interface/goals/TFRKPHN_hong_f_%s.png'%n; c.save(R+tex)
    nm='GFX_focus_TFRKPHN_hong_f_%s'%n; sp[nm]=tex
    m=re.search(r'(id = TFRKPHN_hong_%s\b.*?icon = )(\S+)'%n,s,re.S)
    if not m: miss.append(n); continue
    s=s[:m.start(2)]+nm+s[m.end(2):]; done.append(n)
open(p,'wb').write((b'\xef\xbb\xbf' if raw.startswith(b'\xef\xbb\xbf') else b'')+s.encode('utf-8'))
open(G,'w',encoding='utf-8',newline='\n').write('spriteTypes = {\n'+''.join('\tspriteType = { name = "%s" texturefile = "%s" }\n'%kv for kv in sorted(sp.items()))+'}\n')
print('붙임',len(done),'못 찾음',miss)
