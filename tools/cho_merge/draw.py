# 조원진 트리 계통도 그림 (tools/cho_merge/draw.py 출력파일 제목)
import re,glob,sys
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/work/'
out=sys.argv[1]; title=sys.argv[2]
loc={}
for f in sorted(glob.glob(R+'localisation/korean/*.yml'))+sorted(glob.glob(R+'localisation/korean/replace/*.yml')):
    for l in open(f,encoding='utf-8-sig',errors='replace'):
        m=re.match(r'\s*(TFRKPHN_cho_\w+):\d*\s*"(.*)"',l)
        if m: loc[m.group(1)]=m.group(2)
raw=open(R+'common/national_focus/TFRKPHN_cho_focus.txt',encoding='utf-8').read()
F={}
for m in re.finditer(r'\n\tfocus\s*=\s*\{',raw):
    i=m.end();d=1
    while d: d+=(raw[i]=='{')-(raw[i]=='}'); i+=1
    rb=raw[m.end():i]; b=re.sub(r'#[^\n]*','',rb); fid=re.search(r'\bid\s*=\s*(\S+)',b).group(1)
    F[fid]=dict(x=int(re.search(r'\bx\s*=\s*(-?\d+)',b).group(1)),y=int(re.search(r'\by\s*=\s*(-?\d+)',b).group(1)),
      pre=[re.findall(r'focus\s*=\s*(\S+)',x) for x in re.findall(r'prerequisite\s*=\s*\{([^}]*)\}',b)],
      mx=re.findall(r'focus\s*=\s*(\S+)',' '.join(re.findall(r'mutually_exclusive\s*=\s*\{([^}]*)\}',b))),
      icon='GFX_focus' in b, merged=len(re.findall(r'# 통합',rb)))
xs=[v['x'] for v in F.values()]; ys=[v['y'] for v in F.values()]; x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
CW,CH,BW,BH=118,84,110,50
W=(x1-x0+1)*CW+40; H=(y1-y0+1)*CH+110
im=Image.new('RGB',(W,H),(30,32,36)); dr=ImageDraw.Draw(im)
reg=[p for p in glob.glob('/usr/share/fonts/opentype/noto/NotoSansCJK-*.ttc') if 'Regular' in p or 'Medium' in p][0]
fnt=ImageFont.truetype(reg,13,index=1); tf=ImageFont.truetype(reg,26,index=1); lf=ImageFont.truetype(reg,16,index=1); sf=ImageFont.truetype(reg,11,index=1)
pos=lambda k:(20+(F[k]['x']-x0)*CW+CW//2, 90+(F[k]['y']-y0)*CH+BH//2)
for k,v in F.items():
    cx,cy=pos(k)
    for g in v['pre']:
        for p in g:
            if p in F:
                px,py=pos(p); my=cy-BH//2-12; col=(150,150,150) if len(g)==1 else (90,140,200)
                dr.line([(px,py+BH//2),(px,my),(cx,my),(cx,cy-BH//2)],fill=col,width=2)
    for o in v['mx']:
        if o in F and o>k: a,b=pos(k),pos(o); dr.line([a,b],fill=(200,60,60),width=2)
for k,v in F.items():
    cx,cy=pos(k)
    fill=(60,110,60) if v['icon'] else ((170,110,30) if v['merged'] else (55,58,66))
    dr.rounded_rectangle([cx-BW//2,cy-BH//2,cx+BW//2,cy+BH//2],6,fill=fill,outline=(190,170,110))
    name=loc.get(k,k); lines=[];cur=''
    for chh in name:
        if dr.textlength(cur+chh,font=fnt)>BW-8: lines.append(cur);cur=chh
        else: cur+=chh
    lines.append(cur); lines=lines[:2]
    for i,l in enumerate(lines): dr.text((cx,cy-(len(lines)-1)*8+i*16-3),l,font=fnt,fill=(240,240,240),anchor='mm')
    if v['merged']: dr.text((cx+BW//2-3,cy+BH//2-2),'+%d'%v['merged'],font=sf,fill=(255,230,170),anchor='rd')
dr.text((20,20),title%len(F),font=tf,fill=(240,220,150))
lx=20;ly=58
for col,t in [((60,110,60),'아이콘 있음'),((170,110,30),'합쳐진 칸 (+n = 흡수한 칸 수)'),((55,58,66),'그대로'),((90,140,200),'파란 선 = 여럿 중 하나 선행'),((200,60,60),'빨간 선 = 택일')]:
    dr.rectangle([lx,ly,lx+22,ly+16],fill=col); dr.text((lx+28,ly-2),t,font=lf,fill=(230,230,230)); lx+=dr.textlength(t,font=lf)+70
im.save(out); print(im.size,len(F))
