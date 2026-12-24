"""김진태 「청와대의 힘겨루기」 그림. 본편 러시아 「크렘린의 탑들」 느낌 (2026-12-25 사용자 "본편 러시아 느낌나게").
왼쪽은 크렘린식 첨탑(실로비키), 오른쪽은 유리 고층 건물(올리가르히). 불 켜진 높이가 영향력이고 1~21번 프레임이 0~100%다.
python3 -B tools/kjt_balance/build.py  (pip: cairocffi, numpy, pillow). gui 좌표는 interface/TFRKPHN_kjt_balance.gui.
실사 사진: tools/kjt_balance/real/ 에 아래 이름으로 넣고 다시 돌리면 그림 대신 쓴다. 없는 것은 그린 그림을 쓴다.
  tower_sec.png, tower_biz.png (초록 #00B140 배경의 탑), photo_sec.png, photo_biz.png (칸 사진), bg.png (바탕)"""
import math, os, random
import cairocffi as C, numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,'..','..')
O=os.path.join(R,'gfx/interface/TFRKPHN_kjt_balance/TFRKPHN_kjb_')
GOLD=(.80,.63,.32); GOLD2=(.97,.84,.52); W,HH=500,210; TW,TH=42,172
def real(n):
    p=os.path.join(H,'real',n+'.png'); return Image.open(p).convert('RGB') if os.path.exists(p) else None
def cover(im,w,h):
    k=max(w/im.width,h/im.height); im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
    x,y=(im.width-w)//2,(im.height-h)//2; return im.crop((x,y,x+w,y+h))
def keyed(im):                                                         # 초록 배경을 지우고 탑만 칸에 맞춘다
    a=np.asarray(im,np.float32); r,g,b=a[...,0],a[...,1],a[...,2]; m=np.maximum(r,b)
    al=1-np.clip((g-m-12)/50,0,1); a[...,1]=np.minimum(g,m+6)
    o=Image.fromarray(np.dstack([a,al*255]).astype(np.uint8),'RGBA'); ys,xs=np.where(al>.5); o=o.crop((int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1))
    k=min(TW/o.width,TH/o.height); o=o.resize((max(1,round(o.width*k)),max(1,round(o.height*k))),Image.LANCZOS)
    f=Image.new('RGBA',(TW,TH)); f.paste(o,((TW-o.width)//2,TH-o.height)); return f
def dim(im):                                                           # 불 꺼진 탑
    a=np.asarray(im,np.float32).copy(); g=a[...,:3].mean(-1,keepdims=True); a[...,:3]=(g*.8+a[...,:3]*.2)*.34+np.array([14,10,12]); return Image.fromarray(a.clip(0,255).astype(np.uint8),'RGBA')
def surf(w,h):
    s=C.ImageSurface(C.FORMAT_ARGB32,w,h); return s,C.Context(s)
def pil(s):
    a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(s.get_height(),s.get_width(),4).astype(np.float32)
    al=a[...,3:4]; rgb=np.where(al>0,a[...,2::-1]*255/np.maximum(al,1),0)
    return Image.fromarray(np.dstack([np.clip(rgb,0,255),al]).round().astype(np.uint8),'RGBA')
def poly(c,p):
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path()
def star(c,x,y,r):
    poly(c,[(x+math.sin(i*math.pi/5)*(r if i%2==0 else r*.4),y-math.cos(i*math.pi/5)*(r if i%2==0 else r*.4)) for i in range(10)])
def duo(im,lo,mid,hi):
    g=np.asarray(im.convert('L'),np.float32)/255; g=np.clip((g-.06)/.50,0,1)[...,None]
    lo,mid,hi=[np.array(v,np.float32) for v in (lo,mid,hi)]
    return Image.fromarray(np.where(g<.5,lo+(mid-lo)*g*2,mid+(hi-mid)*(g*2-1)).astype(np.uint8),'RGB')
def frame(c,x,y,w,h,col,col2):
    c.set_line_width(3); c.set_source_rgb(.05,.02,.02); c.rectangle(x+.5,y+.5,w-1,h-1); c.stroke()
    c.set_line_width(1.6); c.set_source_rgb(*col); c.rectangle(x+1.8,y+1.8,w-3.6,h-3.6); c.stroke()
    c.set_line_width(.8); c.set_source_rgba(*col2,.55); c.rectangle(x+4.5,y+4.5,w-9,h-9); c.stroke()
    for cx,cy in ((x+2,y+2),(x+w-2,y+2),(x+2,y+h-2),(x+w-2,y+h-2)):
        poly(c,[(cx,cy-4.5),(cx+4.5,cy),(cx,cy+4.5),(cx-4.5,cy)]); c.set_source_rgb(*col2); c.fill_preserve(); c.set_source_rgb(.2,.08,.03); c.set_line_width(.7); c.stroke()

# ---- 탑 ----
def kremlin(c):
    m=TW/2
    c.rectangle(m-17,132,34,40)                                        # 문루
    for i in range(5): c.rectangle(m-17+i*7.4,127,4.4,6)
    c.rectangle(m-12.5,82,25,50)                                       # 몸체
    for i in range(4): poly(c,[(m-12.5+i*6.8,83),(m-10.2+i*6.8,76),(m-7.9+i*6.8,83)])
    c.rectangle(m-9,60,18,24)                                          # 시계
    poly(c,[(m-10.5,61),(m+10.5,61),(m+8,57),(m-8,57)])
    c.rectangle(m-6,47,12,11)
    poly(c,[(m-7.5,48),(m+7.5,48),(m+1.1,16),(m-1.1,16)])              # 첨탑
    c.rectangle(m-.6,10,1.2,8)
def glass(c):
    m=TW/2
    c.rectangle(m-17,120,34,52); c.rectangle(m-13,70,26,52); poly(c,[(m-9,71),(m-9,34),(m+9,26),(m+9,71)]); c.rectangle(m+5.2,8,1.3,22)
def tower(shape,lit,base,top,win):
    s,c=surf(TW,TH); shape(c)
    g=C.LinearGradient(0,0,TW,0)
    if lit:
        g.add_color_stop_rgb(0,*[v*.45 for v in base]); g.add_color_stop_rgb(.45,*base); g.add_color_stop_rgb(1,*[v*.38 for v in base])
    else: g.add_color_stop_rgb(0,.10,.075,.085); g.add_color_stop_rgb(.45,.19,.15,.16); g.add_color_stop_rgb(1,.08,.06,.07)
    c.set_source(g); c.fill_preserve(); c.set_line_width(.9); c.set_source_rgba(*(top if lit else (.42,.34,.32)),.9); c.stroke()
    wc=win if lit else (.05,.03,.04); m=TW/2; c.set_source_rgb(*wc)
    if shape is kremlin:
        c.new_path(); c.move_to(m-5,172); c.line_to(m-5,152); c.arc(m,152,5,math.pi,0); c.line_to(m+5,172); c.close_path(); c.fill()
        for y in (92,104,116):
            for x in (m-7,m,m+7): c.new_sub_path(); c.move_to(x-1.5,y+6); c.line_to(x-1.5,y+1.5); c.arc(x,y+1.5,1.5,math.pi,0); c.line_to(x+1.5,y+6); c.close_path()
        c.fill(); c.arc(m,71,6.2,0,7); c.fill()
        c.set_source_rgb(*((.35,.05,.05) if lit else (.25,.2,.2))); c.set_line_width(1.1); c.move_to(m,71); c.line_to(m,66.5); c.move_to(m,71); c.line_to(m+3.2,73); c.stroke()
        for x in (m-3,m+1.2): c.rectangle(x,50,1.8,6)
        c.set_source_rgb(*wc); c.fill(); star(c,m,6.5,6.2); c.set_source_rgb(*((1,.22,.16) if lit else (.30,.17,.17))); c.fill_preserve(); c.set_line_width(.7); c.set_source_rgb(*((1,.75,.5) if lit else (.42,.3,.3))); c.stroke()
    else:
        rnd=random.Random(7)
        for y0,y1,x0,x1 in ((124,168,m-14.5,m+15),(74,117,m-10.5,m+11),(38,68,m-6.6,m+7)):
            y=y0
            while y<y1:
                x=x0
                while x<x1:
                    c.set_source_rgba(*wc,(1 if rnd.random()<.72 else .25) if lit else 1); c.rectangle(x,y,2.6,3); c.fill(); x+=4.2
                y+=5
        c.arc(m+5.8,8,2.4,0,7); c.set_source_rgb(*((1,.9,.55) if lit else (.3,.25,.2))); c.fill()
    return pil(s)
def strip(name,shape,base,top,win):
    t=real('tower_'+name)
    on=keyed(t) if t else tower(shape,1,base,top,win); off=dim(on) if t else tower(shape,0,base,top,win); st=Image.new('RGBA',(TW*21,TH))
    for i in range(21):
        f=off.copy(); y=round(TH*(1-i/20))
        if i:
            f.paste(on.crop((0,y,TW,TH)),(0,y))
            if i<20:                                                   # 높이를 읽는 선
                a=np.asarray(off.split()[3])[min(y,TH-1)]; xs=np.where(a>40)[0]
                if len(xs): f.paste((255,236,170,255),(int(xs[0]),y,int(xs[-1])+1,min(TH,y+2)))
        st.paste(f,(TW*i,0))
    st.save(O+name+'.png')

# ---- 바탕 ----
def board():
    s,c=surf(W,HH); BG=real('bg'); c.rectangle(0,0,W,HH); g=C.LinearGradient(0,0,0,HH)
    for t,v in ((0,(.10,.015,.03)),(.55,(.33,.045,.055)),(1,(.09,.015,.02))): g.add_color_stop_rgb(t,*v)
    c.set_source(g); c.fill()
    for i in range(28):                                                # 뒤에서 뻗는 빛살
        a=math.pi+i*math.pi/28; poly(c,[(250,150),(250+420*math.cos(a),150+420*math.sin(a)),(250+420*math.cos(a+math.pi/56),150+420*math.sin(a+math.pi/56))])
    c.set_source_rgba(.95,.25,.15,.13); c.fill()
    c.set_source_rgb(.115,.022,.028); c.rectangle(0,158,W,52); c.fill()  # 제비꼬리 성벽
    for x in range(-2,W,13): poly(c,[(x,160),(x,147),(x+4.5,151.5),(x+9,147),(x+9,160)])
    c.fill(); c.set_source_rgba(.55,.14,.10,.35); c.set_line_width(.6)
    for j,y in enumerate(range(163,180,5)):
        c.move_to(0,y); c.line_to(W,y)
        for x in range((j%2)*6,W,12): c.move_to(x,y); c.line_to(x,y+5)
    c.stroke()
    if BG:                                                             # 실사 바탕 위에 붉은 막을 얹는다
        a=np.asarray(cover(BG,W,HH),np.float32); a=a*.72+np.array([38,2,4]); q=np.dstack([a[...,::-1],np.full((HH,W),255)]).clip(0,255).astype(np.uint8)
        q=bytearray(q.tobytes()); c.set_source_surface(C.ImageSurface.create_for_data(q,C.FORMAT_ARGB32,W,HH,W*4)); c.paint()
    rnd=random.Random(3)
    for _ in range(150): c.arc(rnd.uniform(0,W),rnd.uniform(38,178),rnd.choice((.5,.7,1.0)),0,7); c.set_source_rgba(1,.95,.92,rnd.uniform(.15,.6)); c.fill()
    for y,h in ((3,35),(179,28)):                                      # 위아래 띠
        g=C.LinearGradient(0,y,0,y+h); g.add_color_stop_rgb(0,.36,.035,.045); g.add_color_stop_rgb(.5,.24,.02,.03); g.add_color_stop_rgb(1,.13,.012,.02)
        c.rectangle(48,y,404,h); c.set_source(g); c.fill(); frame(c,48,y,404,h,GOLD,GOLD2)
    for x,d in ((26,1),(474,-1)):                                      # 0 25 50 75 100% 눈금
        for k in range(5):
            y=6+TH*(1-k/4); y=min(max(y,7),177); o=x-d*24; c.move_to(o,y); c.line_to(o+d*(6 if k==2 else 3.5),y); c.set_line_width(1.8 if k==2 else 1); c.set_source_rgb(*(GOLD2 if k==2 else GOLD)); c.stroke()
    for x,v in ((26,(.36,.07,.07)),(474,(.27,.19,.08))):              # 탑 받침
        for w,y,h in ((37,178,9),(42,187,21)): c.rectangle(x-w/2,y,w,h); c.set_source_rgb(*v); c.fill_preserve(); c.set_line_width(.9); c.set_source_rgba(*GOLD,.6); c.stroke()
    c.set_line_width(2); c.set_source_rgb(*GOLD); c.rectangle(1,1,W-2,HH-2); c.stroke()
    b=pil(s)
    # 가운데 초상: 보라 배경을 붉은 배경으로
    p=np.asarray(Image.open(os.path.join(R,'gfx/leaders/KOR/TFRKPHN_kim_jin_tae.png')).convert('RGB'),np.float32)
    r,gg,bl=p[...,0],p[...,1],p[...,2]; k=np.clip((bl-gg-22)/22,0,1)*np.clip((bl-r-2)/12,0,1); k=k[...,None]
    yy,xx=np.mgrid[0:p.shape[0],0:p.shape[1]]; d=np.hypot((xx-78)/110,(yy-80)/120)[...,None]
    bg=np.clip(1.15-d,.25,1)*np.array([150,24,26],np.float32); q=Image.fromarray(np.clip(p*(1-k)+bg*k,0,255).astype(np.uint8)).crop((7,0,149,210)).resize((88,130),Image.LANCZOS)
    b.paste(q,(206,43)); s2,c=surf(W,HH); frame(c,204,41,92,134,GOLD,GOLD2)
    poly(c,[(250,34.5),(257,41.5),(250,48.5),(243,41.5)]); c.set_source_rgb(*GOLD2); c.fill_preserve(); c.set_source_rgb(.2,.08,.03); c.set_line_width(1); c.stroke()
    g=C.LinearGradient(0,132,0,174); g.add_color_stop_rgba(0,.1,0,0,0); g.add_color_stop_rgba(1,.1,0,0,.85); c.rectangle(207,132,86,40); c.set_source(g); c.fill()
    b.alpha_composite(pil(s2))
    for n,x in (('sec',48),('biz',299)): b.alpha_composite(photo(n,0),(x,42))
    t=Image.new('RGBA',(W,HH)); s3,c=surf(W,HH)                        # 태극
    c.translate(65,20.5); c.rotate(math.radians(33)); c.arc(0,0,10.5,0,7); c.set_source_rgb(*GOLD); c.fill()
    c.arc(0,0,9,math.pi,0); c.set_source_rgb(.80,.17,.23); c.fill(); c.arc(0,0,9,0,math.pi); c.set_source_rgb(.0,.28,.63); c.fill()
    c.arc(-4.5,0,4.5,0,7); c.set_source_rgb(.80,.17,.23); c.fill(); c.arc(4.5,0,4.5,0,7); c.set_source_rgb(.0,.28,.63); c.fill()
    b.alpha_composite(pil(s3)); b.save(O+'board.png')
def photo(n,on):
    R_=real('photo_'+n)
    im=cover(R_,149,108) if R_ else Image.open(os.path.join(H,'src',n+'_photo.png')).convert('RGB').crop((5,5,148,97)).resize((149,108),Image.LANCZOS)
    pal={('sec',1):((24,3,5),(170,24,26),(255,170,120)),('biz',1):((26,14,3),(170,112,28),(255,228,150))}.get((n,on),((16,7,9),(74,44,46),(150,112,104)))
    a=np.asarray(duo(im,*pal),np.float32)
    if R_: s_=np.asarray(im,np.float32); a=s_*.8+a*.2 if on else s_.mean(-1,keepdims=True)*.5+np.array([8,2,3])   # 실사는 원래 색을 살린다
    z=np.zeros((128,149,3),np.float32)+np.array(pal[0])
    m=np.clip((108-np.arange(108))/38,0,1)[:,None,None]; z[:108]=a*m+z[:108]*(1-m)
    top=np.clip(np.arange(128)/34,0.25,1)[:,None,None]; z*=top                       # 이름과 숫자가 읽히게 위를 어둡게
    z*=(1-.42*np.exp(-((np.arange(128)-76)/20.)**2))[:,None,None]            # 숫자 뒤
    o=Image.new('RGBA',(153,132)); o.paste(Image.fromarray(z.clip(0,255).astype(np.uint8)),(2,2)); s,c=surf(153,132)
    col=GOLD if on else (.40,.30,.24); frame(c,0,0,153,132,GOLD2 if on else col,GOLD2 if on else (.5,.4,.32))
    c.move_to(14,101.5); c.line_to(139,101.5); c.set_line_width(1); c.set_source_rgb(*col); c.stroke(); o.alpha_composite(pil(s)); return o
strip('sec',kremlin,(.80,.13,.12),(1,.62,.42),(1,.86,.50)); strip('biz',glass,(.52,.36,.12),(1,.86,.5),(1,.93,.62))
photo('sec',1).save(O+'sec_photo.png'); photo('biz',1).save(O+'biz_photo.png'); board()
