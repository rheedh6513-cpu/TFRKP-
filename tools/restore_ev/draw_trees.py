import re,glob,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
R='/home/claude/work/'
loc={}
for f in sorted(glob.glob(R+'localisation/korean/*.yml'))+sorted(glob.glob(R+'localisation/korean/replace/*.yml')):
    if 'TFRKP_HN_l' in f or '_my_' in f: continue
    for l in open(f,encoding='utf-8-sig',errors='replace'):
        m=re.match(r'\s*(TFRKPHN_\w+):\d*\s*"(.*)"',l)
        if m: loc[m.group(1)]=m.group(2)
def parse(raw):
    F={}
    for m in re.finditer(r'\n\tfocus\s*=\s*\{',raw):
        i=m.end();d=1
        while d: d+=(raw[i]=='{')-(raw[i]=='}'); i+=1
        rb=raw[m.end():i]; b=re.sub(r'#[^\n]*','',rb); fid=re.search(r'\bid\s*=\s*(\S+)',b).group(1)
        rel=re.search(r'relative_position_id\s*=\s*(\S+)',b)
        F[fid]=dict(x=int(re.search(r'\bx\s*=\s*(-?\d+)',b).group(1)),y=int(re.search(r'\by\s*=\s*(-?\d+)',b).group(1)),rel=rel.group(1) if rel else None,
          pre=[re.findall(r'focus\s*=\s*(\S+)',x) for x in re.findall(r'prerequisite\s*=\s*\{([^}]*)\}',b)],
          mx=re.findall(r'focus\s*=\s*(\S+)',' '.join(re.findall(r'mutually_exclusive\s*=\s*\{([^}]*)\}',b))),
          cost=float(re.search(r'\bcost\s*=\s*([\d.]+)',b).group(1)) if re.search(r'\bcost\s*=\s*([\d.]+)',b) else 0,
          ev='tools/restore_ev' in rb)
    for k,v in F.items():
        r=v['rel'];seen=0
        while r and r in F and seen<20: v['x']+=F[r]['x']; v['y']+=F[r]['y']; r=F[r]['rel']; seen+=1
    return F
reg=[p for p in glob.glob('/usr/share/fonts/opentype/noto/NotoSansCJK-*.ttc') if 'Regular' in p or 'Medium' in p][0]
fnt=ImageFont.truetype(reg,17,index=1); tf=ImageFont.truetype(reg,30,index=1); lf=ImageFont.truetype(reg,18,index=1); sf=ImageFont.truetype(reg,14,index=1)
def draw(files,title,out):
    F={};OLD=set()
    for fn in files:
        p='common/national_focus/'+fn
        F.update(parse(open(R+p,encoding='utf-8-sig').read()))
        OLD|=set(parse(subprocess.run(['git','-C',R,'show','570e690:'+p],capture_output=True,text=True).stdout))
    xs=[v['x'] for v in F.values()]; ys=[v['y'] for v in F.values()]; x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
    CW,CH,BW,BH=170,110,158,66
    im=Image.new('RGB',((x1-x0+1)*CW+40,(y1-y0+1)*CH+130),(30,32,36)); dr=ImageDraw.Draw(im)
    pos=lambda k:(20+(F[k]['x']-x0)*CW+CW//2, 120+(F[k]['y']-y0)*CH+BH//2)
    for k,v in F.items():
        cx,cy=pos(k)
        for g in v['pre']:
            for p in g:
                if p in F:
                    px,py=pos(p); my=cy-BH//2-12; col=(150,150,150) if len(g)==1 else (90,140,200)
                    dr.line([(px,py+BH//2),(px,my),(cx,my),(cx,cy-BH//2)],fill=col,width=2)
        for o in v['mx']:
            if o in F and o>k: dr.line([pos(k),pos(o)],fill=(200,60,60),width=2)
    for k,v in F.items():
        cx,cy=pos(k); new=k not in OLD
        fill=(150,110,30) if new else (55,75,100)
        dr.rounded_rectangle([cx-BW//2,cy-BH//2,cx+BW//2,cy+BH//2],7,fill=fill,outline=(255,220,120) if v['ev'] else (150,150,150),width=3 if v['ev'] else 1)
        name=loc.get(k,k);lines=[];cur=''
        for ch in name:
            if dr.textlength(cur+ch,font=fnt)>BW-10: lines.append(cur);cur=ch
            else: cur+=ch
        lines.append(cur);lines=lines[:2]
        for i,l in enumerate(lines): dr.text((cx,cy-(len(lines)-1)*10+i*20-6),l,font=fnt,fill='white',anchor='mm')
        dr.text((cx,cy+BH//2-10),'%d일'%round(v['cost']*7)+('  사건' if v['ev'] else ''),font=sf,fill=(230,220,190),anchor='mm')
    dr.text((20,18),title,font=tf,fill=(240,220,150))
    lx=20;ly=66
    for col,t in [((55,75,100),'원래 있던 칸'),((150,110,30),'되살린 칸'),((255,220,120),'노란 테두리 = 새 사건'),((90,140,200),'파란 선 = 여럿 중 하나'),((200,60,60),'빨간 선 = 택일')]:
        dr.rectangle([lx,ly,lx+22,ly+18],fill=col); dr.text((lx+28,ly-2),t,font=lf,fill=(230,230,230)); lx+=dr.textlength(t,font=lf)+70
    im.save(out); print(out,im.size,len(F))
for fs,t,o in [(['TFRKPHN_woo_init_focus.txt'],'우원식 초기 트리','woo_init'),(['TFRKPHN_woo_focus.txt'],'우원식 트리','woo'),(['TFRKPHN_kbg_focus.txt'],'김부겸 트리','kbg'),(['TFRKPHN_kdy_focus.txt'],'김동연 트리','kdy'),(['TFRKPHN_kms_focus.txt'],'김무성 트리','kms')]:
    draw(fs,t,'/tmp/trees/%s.png'%o)
