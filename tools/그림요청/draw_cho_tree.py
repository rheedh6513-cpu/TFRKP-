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
      icon='GFX_focus' in b, merged=0)
CW,CH,BW,BH=150,150,140,58
ux=sorted({v['x'] for v in F.values()}); MAP={}; c=ux[0]
for i,u in enumerate(ux):
    if i: c+=min(u-ux[i-1],2)
    MAP[u]=c
for v in F.values(): v['x']=MAP[v['x']]
OCC={}
for k,v in F.items(): OCC.setdefault((v['x'],v['y']),[]).append(k)
for grp in OCC.values():
    for i,k in enumerate(sorted(grp)): F[k]['si']=i
MS={}
for (x,y),g in OCC.items(): MS[y]=max(MS.get(y,1),len(g))
YO={};acc=0
for y in sorted(MS):
    YO[y]=acc; acc+=MS[y]*(BH+8)+60
xs=[v['x'] for v in F.values()]; ys=[v['y'] for v in F.values()]; x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
CW,CH,BW,BH=150,150,140,58

W=(x1-x0+1)*CW+40; H=acc+140
im=Image.new('RGB',(W,H),(30,32,36)); dr=ImageDraw.Draw(im)
reg=[p for p in glob.glob('/usr/share/fonts/opentype/noto/NotoSansCJK-*.ttc') if 'Regular' in p or 'Medium' in p][0]
fnt=ImageFont.truetype(reg,17,index=1); tf=ImageFont.truetype(reg,26,index=1); lf=ImageFont.truetype(reg,16,index=1); sf=ImageFont.truetype(reg,16,index=1)
pos=lambda k:(20+(F[k]['x']-x0)*CW+CW//2, 100+YO[F[k]['y']]+BH//2+F[k]['si']*(BH+8))
for k,v in F.items():
    cx,cy=pos(k)
    for g in v['pre']:
        for p in g:
            if p in F:
                px,py=pos(p); my=cy-BH//2-12; col=(150,150,150) if len(g)==1 else (90,140,200)
                dr.line([(px,py+BH//2),(px,my),(cx,my),(cx,cy-BH//2)],fill=col,width=2)
    for o in v['mx']:
        if o in F and o>k: a,b=pos(k),pos(o); dr.line([a,b],fill=(200,60,60),width=2)
import json
REM=json.load(open('/tmp/cho_rem.json'))
DONE={'17','22','26','24','23','25','t1','t3','q1','q6','q4','q8','27','kl0','ef0','eh1','kl1','eh3','eh4','kl2','eh5','eh6','eh0','pp0','eh2','pp1','pp2','ef1','ef2','ef3','ef4','ef5','ef6','k21','k23','m1','m3','m2','m5','m4','m6','k24','k25','k26','r2','r3','r4','r5','r6','r7','r8','k27','kd0','ka0','kh0','km0','kf0','ky0','kh1','kd1'}
NUM={'TFRKPHN_cho_'+r[1]:r[0] for r in REM if r[1] not in DONE}
for k,v in F.items():
    cx,cy=pos(k)
    fill=(150,70,40) if k in NUM else (60,110,60)
    dr.rounded_rectangle([cx-BW//2,cy-BH//2,cx+BW//2,cy+BH//2],6,fill=fill,outline=(190,170,110))
    name=loc.get(k,k); lines=[];cur=''
    for chh in name:
        if dr.textlength(cur+chh,font=fnt)>BW-8: lines.append(cur);cur=chh
        else: cur+=chh
    lines.append(cur); lines=lines[:2]
    for i,l in enumerate(lines): dr.text((cx,cy-(len(lines)-1)*10+i*20+2),l,font=fnt,fill=(240,240,240),anchor='mm')
    if k in NUM: dr.text((cx-BW//2+3,cy-BH//2+1),str(NUM[k]),font=sf,fill=(255,230,120),anchor='lt')
dr.text((20,20),title%len(F),font=tf,fill=(240,220,150))
lx=20;ly=58
for col,t in [((60,110,60),'아이콘 있음'),((150,70,40),'아이콘 필요 (왼쪽 위 번호)'),((90,140,200),'파란 선 = 여럿 중 하나 선행'),((200,60,60),'빨간 선 = 택일'),((30,32,36),'세로로 붙은 칸 = 같은 자리를 갈래마다 다르게 쓰는 중점')]:
    dr.rectangle([lx,ly,lx+22,ly+16],fill=col); dr.text((lx+28,ly-2),t,font=lf,fill=(230,230,230)); lx+=dr.textlength(t,font=lf)+70
im.save(out); print(im.size,len(F))
