# 아무 중점 트리나: 그림 없는 칸을 빨갛게 표시한 계통도. python3 draw_need2.py 중점파일 제목 출력파일
import re,glob,sys
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/work/'
src,title,out=sys.argv[1:4]
sys.path.insert(0,R+'tools/woo_le26')
from _loc import load
loc=load()
raw=open(R+src,encoding='utf-8-sig').read(); F={}
for m in re.finditer(r'\n\tfocus\s*=\s*\{',raw):
    i=m.end();d=1
    while d: d+=(raw[i]=='{')-(raw[i]=='}'); i+=1
    b=re.sub(r'#[^\n]*','',raw[m.end():i]); fid=re.search(r'\bid\s*=\s*(\S+)',b).group(1)
    F[fid]=dict(x=int(re.search(r'\bx\s*=\s*(-?\d+)',b).group(1)),y=int(re.search(r'\by\s*=\s*(-?\d+)',b).group(1)),
      rel=(re.search(r'relative_position_id\s*=\s*(\S+)',b) or [None,None])[1],
      pre=[re.findall(r'focus\s*=\s*(\S+)',x) for x in re.findall(r'prerequisite\s*=\s*\{([^}]*)\}',b)],
      mx=re.findall(r'focus\s*=\s*(\S+)',' '.join(re.findall(r'mutually_exclusive\s*=\s*\{([^}]*)\}',b))),
      own='TFRKP' in re.search(r'icon\s*=\s*(\S+)',b).group(1))
def ab(k,seen=()):
    v=F[k]
    if v['rel'] and v['rel'] in F and k not in seen:
        px,py=ab(v['rel'],seen+(k,)); return px+v['x'],py+v['y']
    return v['x'],v['y']
for k in F: F[k]['ax'],F[k]['ay']=ab(k)
short=lambda k:re.sub(r'^TFRKP_?HN_(hong_|[a-z0-9]+?_)?','',k) if False else re.sub(r'^TFRKP_?HN_','',k).replace('hong_','')
CW,CH,BW,BH=124,92,116,58
xs=[v['ax'] for v in F.values()]; ys=[v['ay'] for v in F.values()]; x0,y0=min(xs),min(ys)
W=(max(xs)-x0+1)*CW+40; H=(max(ys)-y0+1)*CH+140
im=Image.new('RGB',(W,H),(30,32,36)); dr=ImageDraw.Draw(im)
reg=[p for p in glob.glob('/usr/share/fonts/opentype/noto/NotoSansCJK-*.ttc') if 'Regular' in p or 'Medium' in p][0]
fnt=ImageFont.truetype(reg,13,index=1); tf=ImageFont.truetype(reg,28,index=1); lf=ImageFont.truetype(reg,17,index=1); sf=ImageFont.truetype(reg,12,index=1)
pos=lambda k:(20+(F[k]['ax']-x0)*CW+CW//2, 120+(F[k]['ay']-y0)*CH+BH//2)
for k,v in F.items():
    cx,cy=pos(k)
    for g in v['pre']:
        for p in g:
            if p in F:
                px,py=pos(p); my=cy-BH//2-14
                dr.line([(px,py+BH//2),(px,my),(cx,my),(cx,cy-BH//2)],fill=(150,150,150) if len(g)==1 else (90,140,200),width=2)
    for o in v['mx']:
        if o in F and o>k: dr.line([pos(k),pos(o)],fill=(120,60,60),width=2)
n=0
for k,v in F.items():
    cx,cy=pos(k); need=not v['own']; n+=need
    dr.rounded_rectangle([cx-BW//2,cy-BH//2,cx+BW//2,cy+BH//2],6,fill=(175,45,45) if need else (48,78,52),outline=(255,225,120) if need else (110,120,110),width=3 if need else 1)
    name=loc.get(k,k); lines=[];cur=''
    for ch in name:
        if dr.textlength(cur+ch,font=fnt)>BW-8: lines.append(cur);cur=ch
        else: cur+=ch
    lines.append(cur); lines=lines[:2]
    for i,l in enumerate(lines): dr.text((cx,cy-10-(len(lines)-1)*8+i*16),l,font=fnt,fill=(255,255,255) if need else (190,200,190),anchor='mm')
    dr.text((cx,cy+BH//2-9),short(k),font=sf,fill=(255,230,150) if need else (130,150,130),anchor='mm')
dr.text((20,18),'%s: 채워야 할 중점 그림 %d칸'%(title,n),font=tf,fill=(240,220,150))
lx=20
for col,t in [((175,45,45),'그림 필요 (칸 아래 글자가 번호)'),((48,78,52),'그림 있음')]:
    dr.rectangle([lx,66,lx+24,84],fill=col); dr.text((lx+32,62),t,font=lf,fill=(230,230,230)); lx+=dr.textlength(t,font=lf)+80
im.save(out); print(im.size,n)
