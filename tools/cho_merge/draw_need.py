# 조원진 트리 계통도에 아직 그림이 없는 칸을 빨갛게 표시한다 (tools/cho_merge/draw_need.py 출력파일)
import re,glob,sys
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/work/'
out=sys.argv[1]
loc={}
for f in sorted(glob.glob(R+'localisation/korean/*.yml'))+sorted(glob.glob(R+'localisation/korean/replace/*.yml')):
    for l in open(f,encoding='utf-8-sig',errors='replace'):
        m=re.match(r'\s*(TFRKPHN_cho_\w+|tfrkphn\.75\d\d\.t):\d*\s*"(.*)"',l)
        if m: loc[m.group(1)]=m.group(2)
def parse(p):
    raw=open(R+p,encoding='utf-8-sig').read(); F={}
    for m in re.finditer(r'\n\tfocus\s*=\s*\{',raw):
        i=m.end();d=1
        while d: d+=(raw[i]=='{')-(raw[i]=='}'); i+=1
        b=re.sub(r'#[^\n]*','',raw[m.end():i]); fid=re.search(r'\bid\s*=\s*(\S+)',b).group(1)
        F[fid]=dict(x=int(re.search(r'\bx\s*=\s*(-?\d+)',b).group(1)),y=int(re.search(r'\by\s*=\s*(-?\d+)',b).group(1)),
          rel=(re.search(r'relative_position_id\s*=\s*(\S+)',b) or [None,None])[1],
          pre=[re.findall(r'focus\s*=\s*(\S+)',x) for x in re.findall(r'prerequisite\s*=\s*\{([^}]*)\}',b)],
          mx=re.findall(r'focus\s*=\s*(\S+)',' '.join(re.findall(r'mutually_exclusive\s*=\s*\{([^}]*)\}',b))),
          own='TFRKPHN_cho_f' in re.search(r'icon\s*=\s*(\S+)',b).group(1))
    def ab(k,seen=()):
        v=F[k]
        if v['rel'] and v['rel'] in F and k not in seen:
            px,py=ab(v['rel'],seen+(k,)); return px+v['x'],py+v['y']
        return v['x'],v['y']
    for k in F: F[k]['ax'],F[k]['ay']=ab(k)
    return F
A=parse('common/national_focus/TFRKPHN_cho_focus.txt'); B=parse('common/national_focus/TFRKPHN_cho_won_jin_focus.txt')
EV=[('7517','토요일의 등록'),('7518','안보 생중계'),('7519','준비된 나라'),('7520','탱크 없는 아침'),('7521','만 원의 행렬'),('7522','이백만 명의 서명'),('7523','천막의 법안'),('7524','자원봉사자 명부')]
CW,CH,BW,BH=124,92,116,58
def size(F):
    xs=[v['ax'] for v in F.values()]; ys=[v['ay'] for v in F.values()]
    return min(xs),max(xs),min(ys),max(ys)
ax0,ax1,ay0,ay1=size(A); bx0,bx1,by0,by1=size(B)
W=max((ax1-ax0+1)*CW,(bx1-bx0+1)*CW+900)+40
HA=(ay1-ay0+1)*CH; HB=(by1-by0+1)*CH
H=120+HA+70+max(HB,8*30+10)+30
im=Image.new('RGB',(W,H),(30,32,36)); dr=ImageDraw.Draw(im)
reg=[p for p in glob.glob('/usr/share/fonts/opentype/noto/NotoSansCJK-*.ttc') if 'Regular' in p or 'Medium' in p][0]
fnt=ImageFont.truetype(reg,13,index=1); tf=ImageFont.truetype(reg,28,index=1); lf=ImageFont.truetype(reg,17,index=1); sf=ImageFont.truetype(reg,12,index=1); hf=ImageFont.truetype(reg,21,index=1)
def draw(F,x0,y0,ox,oy):
    pos=lambda k:(ox+(F[k]['ax']-x0)*CW+CW//2, oy+(F[k]['ay']-y0)*CH+BH//2)
    for k,v in F.items():
        cx,cy=pos(k)
        for g in v['pre']:
            for p in g:
                if p in F:
                    px,py=pos(p); my=cy-BH//2-14; col=(150,150,150) if len(g)==1 else (90,140,200)
                    dr.line([(px,py+BH//2),(px,my),(cx,my),(cx,cy-BH//2)],fill=col,width=2)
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
        dr.text((cx,cy+BH//2-9),re.sub('TFRKPHN_cho_(won_jin_)?','',k),font=sf,fill=(255,230,150) if need else (130,150,130),anchor='mm')
    return n
na=draw(A,ax0,ay0,20,120)
oy=120+HA+70
dr.text((20,oy-40),'옛 조원진 트리 (패전 뒤 비상 통치)',font=hf,fill=(240,220,150))
nb=draw(B,bx0,by0,20,oy)
ex=(bx1-bx0+1)*CW+120
dr.text((ex,oy-40),'사건 그림 8개 (지금은 본편 정당 그림)',font=hf,fill=(240,220,150))
for i,(n,t) in enumerate(EV):
    dr.rounded_rectangle([ex,oy+i*30,ex+420,oy+i*30+25],5,fill=(175,45,45),outline=(255,225,120))
    dr.text((ex+12,oy+i*30+1),'%s  %s'%(n,t),font=lf,fill=(255,255,255))
dr.text((20,18),'조원진 루트: 채워야 할 그림 (중점 %d개 + 사건 8개)'%(na+nb),font=tf,fill=(240,220,150))
lx=20
for col,t in [((175,45,45),'그림 필요 (칸 아래 글자가 번호)'),((48,78,52),'그림 있음')]:
    dr.rectangle([lx,66,lx+24,84],fill=col); dr.text((lx+32,62),t,font=lf,fill=(230,230,230)); lx+=dr.textlength(t,font=lf)+80
dr.text((lx,62),'중점 아이콘 170x150 투명 바탕, 사건 그림은 가로형',font=lf,fill=(170,170,170))
im.save(out); print(im.size,na,nb)
