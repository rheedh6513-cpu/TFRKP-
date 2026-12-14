# 8200호대 전기 기관차 (지멘스 유로스프린터 계열). 텍스처는 따로 한 장을 쓴다.
import sys; sys.path.insert(0,'/home/claude/trainfx')
from kit import *
atl2=Image.new('RGBA',(AT,AT),(40,42,46,255)); d=ImageDraw.Draw(atl2)
R=dict(side=(0,0,1024,140),roof=(0,140,1024,220),front=(0,230,180,400),bogie=(0,410,512,470),dark=(520,410,600,470),grey=(610,410,680,470),
       blue=(690,410,760,470),copper=(770,410,840,470),lgrey=(850,410,920,470),skirt=(200,230,420,290),tank=(200,300,420,360))
W=(238,238,234); BL=(30,84,190); RD=(226,58,50); GL=(26,36,50); DG=(70,74,80)
def rect(r,c): d.rectangle([r[0],r[1],r[2]-1,r[3]-1],fill=c)
def sub(r,a,b,c2,e,c): d.rectangle([r[0]+(r[2]-r[0])*a,r[1]+(r[3]-r[1])*b,r[0]+(r[2]-r[0])*c2-1,r[1]+(r[3]-r[1])*e-1],fill=c)
def poly(r,pts,c): d.polygon([(r[0]+(r[2]-r[0])*a,r[1]+(r[3]-r[1])*b) for a,b in pts],fill=c)
r=R['side']; rect(r,W); sub(r,0,0,1,0.135,DG)
sub(r,0.10,0.135,0.90,0.26,BL)                               # 지붕 아래 파란 띠
sub(r,0,0.80,1,1,BL)                                          # 아래 파란 띠
for u0,sg in ((0.0,1),(1.0,-1)):                              # 양 끝 운전실: 비스듬한 빨강
    poly(r,[(u0,0.135),(u0+sg*0.125,0.135),(u0+sg*0.06,0.62),(u0,0.62)],RD)
    a,b=sorted((u0+sg*0.045,u0+sg*0.078)); d.rounded_rectangle([r[0]+1024*a,r[1]+140*0.27,r[0]+1024*b,r[1]+140*0.47],radius=3,fill=GL)   # 옆 창
    a,b=sorted((u0+sg*0.105,u0+sg*0.108)); sub(r,a,0.24,b,0.80,(190,190,186)); a,b=sorted((u0+sg*0.135,u0+sg*0.138)); sub(r,a,0.24,b,0.80,(190,190,186))   # 출입문 선
for u in (0.20,0.27,0.66,0.73): sub(r,u,0.155,u+0.05,0.24,(20,50,130))   # 통풍 그릴
for u in (0.16,0.84): sub(r,u-0.001,0.26,u+0.001,0.80,(206,206,202))
r=R['roof']; rect(r,(74,78,84))
for u0,u1 in ((0.0,0.058),(0.942,1.0)):                       # 양 끝의 비스듬한 앞 유리
    sub(r,u0,0,u1,1,RD); sub(r,u0+0.004 if u0==0 else u0+0.004,0.10,u1-0.004,0.90,GL); sub(r,(u0+u1)/2-0.001,0.48,(u0+u1)/2+0.03 if False else (u0+u1)/2+0.001,0.52,GL)
sub(r,0.058,0,0.10,1,(60,64,70)); sub(r,0.90,0,0.942,1,(60,64,70))
for u in (0.30,0.45,0.60): sub(r,u,0.2,u+0.08,0.8,(96,100,106))
r=R['front']; rect(r,BL); sub(r,0,0,1,0.30,RD); sub(r,0,0.30,1,0.66,W)
sub(r,0.44,0.08,0.56,0.24,(250,240,200)); sub(r,0.40,0.05,0.60,0.27,(160,30,28)); sub(r,0.45,0.09,0.55,0.23,(250,240,200))    # 가운데 전조등
for a in (0.08,0.70): sub(r,a,0.50,a+0.22,0.64,(214,40,40)); sub(r,a+0.03,0.52,a+0.09,0.62,(250,240,200)); sub(r,a+0.13,0.52,a+0.19,0.62,(250,230,220))
sub(r,0.36,0.72,0.64,0.98,(30,30,34))
r=R['bogie']; rect(r,(52,54,58))
for cx in (0.2,0.8):
    x=r[0]+512*cx; y=r[1]+34; d.ellipse([x-27,y-27,x+27,y+27],fill=(92,94,98)); d.ellipse([x-18,y-18,x+18,y+18],fill=(60,62,66)); d.ellipse([x-5,y-5,x+5,y+5],fill=(140,142,146))
sub(r,0.25,0.25,0.75,0.6,(72,74,78))
rect(R['dark'],(34,36,40)); rect(R['grey'],(120,124,128)); rect(R['blue'],BL); rect(R['copper'],(150,96,60)); rect(R['lgrey'],(190,192,194))
rect(R['skirt'],BL); sub(R['skirt'],0,0.8,1,1,(20,60,150)); rect(R['tank'],(84,86,90)); sub(R['tank'],0.1,0.2,0.45,0.8,(104,106,110)); sub(R['tank'],0.55,0.2,0.9,0.8,(104,106,110))

# --- 벌크 시멘트 화차 (회색 원통 탱크, 위 통로와 난간, 해치 넷, 사다리)
R.update(cem=(0,480,1024,700),cemend=(0,710,120,830),plat=(130,710,330,760),frame2=(340,710,700,740),yel=(710,710,770,760))
CG=(150,152,156)
r=R['cem']; rect(r,CG)
import random; random.seed(7)
for i in range(400):                                             # 때와 얼룩
    x=r[0]+random.random()*1024; y=r[1]+random.random()*220; c=random.randint(132,166); d.rectangle([x,y,x+random.randint(6,40),y+random.randint(1,3)],fill=(c,c+2,c+6))
for u in (0.04,0.15,0.27,0.39,0.5,0.61,0.73,0.85,0.96): sub(r,u-0.003,0,u+0.003,1,(118,120,124)); sub(r,u+0.003,0,u+0.005,1,(176,178,182))   # 둘레 이음 테
sub(r,0,0.47,1,0.53,(132,134,138))                               # 바닥 쪽 그늘 (둘레의 맨 아래)
for v0 in (0.18,0.78):                                           # 양 옆의 검은 표찰 (글자 대신 흰 줄)
    sub(r,0.42,v0,0.58,v0+0.045,(24,24,26)); sub(r,0.435,v0+0.012,0.565,v0+0.032,(214,214,210))
    for j in range(7): sub(r,0.44+j*0.018,v0+0.012,0.444+j*0.018,v0+0.032,(24,24,26))
    sub(r,0.70,v0-0.01,0.76,v0+0.055,(24,24,26)); 
    for j in range(3): sub(r,0.708,v0+j*0.018,0.752,v0+0.008+j*0.018,(200,200,196))
    sub(r,0.10,v0,0.17,v0+0.04,(24,24,26)); sub(r,0.108,v0+0.01,0.162,v0+0.03,(214,214,210))
rect(R['cemend'],CG); d.ellipse([R['cemend'][0]+20,R['cemend'][1]+20,R['cemend'][0]+100,R['cemend'][1]+100],outline=(120,122,126),width=3)
r=R['plat']; rect(r,(124,126,130))
for i in range(40): sub(r,i/40,0,i/40+0.008,1,(96,98,102))
rect(R['frame2'],(110,112,116)); sub(R['frame2'],0,0,1,0.2,(140,142,146)); rect(R['yel'],(190,192,196))
def cement():
    m=Mesh(); m.atl=atl2; DK=R['dark']; G=R['grey']; LG=R['yel']; FR=R['frame2']; cy=0.335; rr_=0.165
    # 탱크: 끝이 둥글게 오므라든 원통
    m.cyl([(-1.42,0.05),(-1.39,0.105),(-1.34,0.145),(-1.27,rr_),(-0.09,rr_),(-0.02,0.145),(0.03,0.105),(0.06,0.05)],cy,R['cem'],n=16,capf=R['cemend'],capb=R['cemend'])
    # 차대: 가운데 보, 양 끝 발판, 받침
    m.box(-0.05,0.05,0.115,0.17,-1.48,0.10,FR,FR,FR)
    for z0,z1 in ((-1.48,-1.30),(-0.08,0.10)): m.box(-0.17,0.17,0.135,0.165,z0,z1,FR,R['plat'],FR)
    for z in (-1.20,-0.70,-0.16):
        for x0,x1 in ((-0.16,-0.06),(0.06,0.16)): m.box(x0,x1,0.14,0.26,z-0.025,z+0.025,FR)
    # 위 통로와 난간
    m.box(-0.07,0.07,0.50,0.508,-1.30,-0.06,R['plat'],R['plat'],R['plat'])
    for x in (-0.07,0.07):
        m.box(x-0.004,x+0.004,0.565,0.572,-1.30,-0.06,LG)
        for i in range(8):
            z=-1.30+1.24*i/7; m.box(x-0.004,x+0.004,0.508,0.57,z-0.004,z+0.004,LG)
    for z in (-1.30,-0.06): m.box(-0.07,0.07,0.565,0.572,z-0.004,z+0.004,LG)
    # 해치 넷
    for z in (-1.12,-0.82,-0.52,-0.22):
        m.cyl([(0,0),(0,0)],0,R['cem']) if False else None
        m.box(-0.035,0.035,0.50,0.535,z-0.035,z+0.035,G,G,G); m.box(-0.04,0.04,0.535,0.542,z-0.04,z+0.04,DK)
    # 사다리 (한쪽 끝 양옆), 끝 발판 난간
    for x in (-0.168,0.168):
        for zz in (-1.235,-1.205): m.box(x-0.004,x+0.004,0.165,0.50,zz-0.004,zz+0.004,LG)
        for j in range(8): y=0.19+j*0.04; m.box(x-0.004,x+0.004,y,y+0.006,-1.235,-1.205,LG)
    for z0,z1 in ((-1.48,-1.31),(-0.07,0.10)):
        for x in (-0.168,0.168):
            m.box(x-0.004,x+0.004,0.25,0.257,z0,z1,LG); m.box(x-0.004,x+0.004,0.165,0.255,z0,z0+0.008,LG); m.box(x-0.004,x+0.004,0.165,0.255,z1-0.008,z1,LG)
    # 하역 배관
    m.box(-0.02,0.02,0.10,0.14,-0.78,-0.62,G); m.box(-0.012,0.012,0.12,0.18,-0.71,-0.69,G)
    for z in (-1.17,-0.21): m.box(-0.155,0.155,0.0,0.115,z-0.21,z+0.21,R['bogie'],DK,DK)
    m.box(-0.03,0.03,0.07,0.11,-1.52,-1.45,DK); m.box(-0.03,0.03,0.07,0.11,0.07,0.14,DK)
    return m
# --- 소화물차 (택배·우편 수송 객차형 화차). 회사 이름과 로고는 넣지 않는다.
R.update(pc_side=(0,840,1024,960),pc_roof=(0,962,1024,1000),pc_end=(780,710,900,830),ubox2=(910,710,1020,740))
PR=(214,44,40); PW=(236,236,232); PO=(240,150,40); PT=(206,170,120)
r=R['pc_side']; rect(r,PW); sub(r,0,0,1,0.20,PR)                       # 지붕 쪽은 빨강
sub(r,0.56,0.20,1,1,PR); sub(r,0,0.20,0.06,1,PR)                        # 오른쪽 절반과 왼쪽 끝은 빨강
for i,(c,w) in enumerate(((PO,0.022),(PW,0.012),(PO,0.016),(PW,0.010))):  # 주황·흰 사선 띠
    x=0.50+i*0.018; poly(r,[(x+0.06,0.20),(x+0.06+w,0.20),(x+w,1.0),(x,1.0)],c)
poly(r,[(0.472,0.20),(0.56,0.20),(0.50,1.0),(0.412,1.0)],PW)
for i,(c,w) in enumerate(((PO,0.022),(PW,0.012),(PO,0.016))):
    x=0.492+i*0.02; poly(r,[(x+0.066,0.20),(x+0.066+w,0.20),(x+w,1.0),(x,1.0)],c)
sub(r,0.56,0.20,0.60,1,PR) if False else None
for (x0,y0,x1,y1) in ((0.08,0.30,0.20,0.92),(0.17,0.62,0.26,0.92),(0.20,0.50,0.30,0.92)):   # 상자 그림 (무늬 없음)
    sub(r,x0,y0,x1,y1,PT); d.rectangle([r[0]+1024*x0,r[1]+120*y0,r[0]+1024*x1,r[1]+120*y1],outline=(90,70,40))
    sub(r,x0,y0+(y1-y0)*0.55,x1,y0+(y1-y0)*0.62,PO)
def door(u,w=0.07):
    x0=r[0]+1024*u; x1=x0+1024*w; d.rounded_rectangle([x0,r[1]+120*0.30,x1,r[1]+120*0.94],radius=4,outline=(120,120,118),width=2)
    d.rounded_rectangle([x0+1024*w*0.30,r[1]+120*0.36,x0+1024*w*0.70,r[1]+120*0.60],radius=5,fill=GL)
door(0.30); door(0.72)
d.rounded_rectangle([r[0]+1024*0.585,r[1]+120*0.34,r[0]+1024*0.625,r[1]+120*0.46],radius=4,fill=GL); d.rounded_rectangle([r[0]+1024*0.86,r[1]+120*0.38,r[0]+1024*0.885,r[1]+120*0.50],radius=3,fill=GL)
for j in range(4): sub(r,0.012,0.40+j*0.12,0.045,0.415+j*0.12,(150,30,28))     # 끝 사다리 발판
sub(r,0,0.94,1,1,(96,96,96))
r=R['pc_roof']; rect(r,PR); sub(r,0.06,0,0.532,1,PW)                 # 옆면 무늬가 지붕 위로 이어진다
for i,(c,w) in enumerate(((PO,0.022),(PW,0.012),(PO,0.016),(PW,0.010))):
    x=0.558+i*0.02; sub(r,x,0,x+w,1,c)
for i in range(50): sub(r,i/50,0,i/50+0.002,1,(206,206,202) if 0.06<=i/50<0.53 else (190,36,34))
r=R['pc_end']; rect(r,PR); sub(r,0.32,0.18,0.68,0.95,(150,30,28)); sub(r,0.08,0.80,0.16,0.86,(250,220,200)); sub(r,0.84,0.80,0.92,0.86,(250,220,200))
r=R['ubox2']; rect(r,(70,70,72)); sub(r,0.05,0.15,0.45,0.85,(90,90,92)); sub(r,0.55,0.15,0.95,0.85,(90,90,92))
def parcel():
    m=Mesh(); m.atl=atl2; B=(.185,.13,.44,.52); DK=R['dark']
    m.loft([(-1.47,)+B,(0.09,)+B],R['pc_side'],R['pc_roof'],DK,(-1.47,0.09,0.13,0.52),capf=R['pc_end'],capb=R['pc_end'],arc=7)
    m.box(-0.175,0.175,0.105,0.13,-1.45,0.07,(4,950,1020,958),DK,DK)
    m.box(-0.07,0.07,0.515,0.555,-0.45,-0.25,(700,964,1000,996),(700,964,1000,996),(700,964,1000,996))      # 지붕 통풍기
    m.box(-0.03,0.03,0.515,0.53,-1.13,-1.07,(100,964,400,996)); m.box(-0.03,0.03,0.515,0.53,-0.23,-0.17,(700,964,1000,996))
    for z,sg in ((0.09,1),(-1.47,-1)): m.box(-0.07,0.07,0.14,0.46,min(z,z+sg*0.025),max(z,z+sg*0.025),DK)
    for z0,z1 in ((-0.98,-0.78),(-0.72,-0.50)): m.box(-0.15,0.15,0.035,0.105,z0,z1,R['ubox2'],DK,R['ubox2'])
    for zc in (-0.94,-0.29):                                                                         # 문 아래 발판
        for x in (-0.195,0.175): m.box(x,x+0.02,0.075,0.09,zc-0.07,zc+0.07,R['grey'])
    for z in (-1.19,-0.19): m.box(-0.155,0.155,0.0,0.115,z-0.20,z+0.20,R['bogie'],DK,DK)
    m.box(-0.03,0.03,0.07,0.11,-1.52,-1.45,DK); m.box(-0.03,0.03,0.07,0.11,0.07,0.14,DK)
    G=R['grey']; LG=R['lgrey']; RDK=(4,964,50,996)
    for sx in (-1,1):
        x=sx*0.186
        # 미닫이문: 위아래 문 레일, 문틀 돌출, 손잡이 봉
        for zc in (-0.92,-0.265):
            m.box(min(x,x+sx*0.006),max(x,x+sx*0.006),0.435,0.443,zc-0.11,zc+0.11,G); m.box(min(x,x+sx*0.006),max(x,x+sx*0.006),0.150,0.158,zc-0.11,zc+0.11,G)
            for dz in (-0.062,0.062): m.box(min(x,x+sx*0.004),max(x,x+sx*0.004),0.16,0.435,zc+dz-0.004,zc+dz+0.004,LG)
            m.box(min(x,x+sx*0.008),max(x,x+sx*0.008),0.25,0.33,zc+0.075,zc+0.081,LG)
        # 빗물받이와 아랫단 띠
        m.box(min(x,x+sx*0.004),max(x,x+sx*0.004),0.442,0.448,-1.46,0.08,LG)
        # 끝 사다리와 손잡이
        for zz in (-1.43,-1.39): m.box(min(x,x+sx*0.006),max(x,x+sx*0.006),0.14,0.44,zz-0.003,zz+0.003,LG)
        for j in range(7): y=0.17+j*0.04; m.box(min(x,x+sx*0.006),max(x,x+sx*0.006),y,y+0.005,-1.43,-1.39,LG)
        m.box(min(x,x+sx*0.006),max(x,x+sx*0.006),0.22,0.36,0.045,0.051,LG)
    # 지붕: 가로 보강대, 통풍기 여럿, 안테나
    for i in range(9):
        z=-1.38+i*0.17; m.box(-0.12,0.12,0.512,0.518,z-0.006,z+0.006,(700,964,1000,996) if z>-0.60 else (100,964,400,996))
    for z in (-0.95,-0.70): m.box(-0.025,0.025,0.518,0.54,z-0.04,z+0.04,(100,964,400,996))
    m.box(-0.004,0.004,0.52,0.58,-0.06,-0.052,LG)
    # 양 끝: 통로 테두리, 꼬리등, 손잡이, 제동 핸들
    for z,sg in ((0.09,1),(-1.47,-1)):
        zz=z+sg*0.026
        for xx in (-0.075,0.069): m.box(xx,xx+0.006,0.14,0.46,min(zz,zz+sg*0.004),max(zz,zz+sg*0.004),LG)
        for xx in (-0.15,0.12): m.box(xx,xx+0.03,0.19,0.215,min(z,z+sg*0.006),max(z,z+sg*0.006),(4,712,20,728) if False else R['copper'])
        for xx in (-0.165,0.159): m.box(xx,xx+0.006,0.22,0.40,min(z,z+sg*0.01),max(z,z+sg*0.01),LG)
    # 바닥 밑: 공기통 둘, 제동통, 축전지 상자, 배관
    for x0 in (-0.14,0.06): m.cyl([(-0.46,0.028),(-0.30,0.028)],0.07,(612,412,678,468),n=8,capf=R['grey'],capb=R['grey']) if x0<0 else None
    m.box(0.05,0.14,0.04,0.10,-0.46,-0.32,R['ubox2'],DK,R['ubox2']); m.box(-0.012,0.012,0.085,0.10,-1.0,-0.3,G)
    m.box(-0.14,-0.08,0.04,0.10,-1.02,-0.86,R['ubox2'],DK,R['ubox2'])
    # 대차 세부: 옆 틀과 스프링
    for zc in (-1.19,-0.19):
        for sx in (-1,1):
            x=sx*0.158; m.box(min(x,x+sx*0.006),max(x,x+sx*0.006),0.045,0.075,zc-0.17,zc+0.17,G)
            for dz in (-0.03,0.03): m.box(min(x,x+sx*0.008),max(x,x+sx*0.008),0.075,0.105,zc+dz-0.012,zc+dz+0.012,LG)
    return m
# --- 컨테이너 화차 (뼈대형 평판 화차 + 컨테이너). 회사 이름은 넣지 않는다.
CCOL=dict(blue=(36,84,170),red=(190,58,40),white=(222,222,214),orange=(226,120,40),green=(40,128,84),grey=(120,126,134))
for i,(cn,col) in enumerate(CCOL.items()):
    x0=430+(i%2)*297; y0=232+(i//2)*54; R['ct_'+cn]=(x0,y0,x0+250,y0+50); R['cp_'+cn]=(x0+254,y0,x0+270,y0+50); R['cd_'+cn]=(x0+274,y0,x0+290,y0+50)
    dk=tuple(int(c*0.74) for c in col); lt=tuple(min(255,int(c*1.14)) for c in col)
    r=R['ct_'+cn]; rect(r,col)
    for j in range(42): sub(r,j/42,0.06,j/42+0.010,0.94,dk); sub(r,j/42+0.010,0.06,j/42+0.014,0.94,lt)
    sub(r,0,0,1,0.06,lt); sub(r,0,0.94,1,1,dk)
    rect(R['cp_'+cn],col); rect(R['cd_'+cn],dk)
R.update(sill=(0,1002,400,1022),hole=(410,1002,700,1022))
r=R['sill']; rect(r,(58,60,64)); sub(r,0,0,1,0.15,(84,86,90))
r=R['hole']; rect(r,(58,60,64))
for j in range(9): d.ellipse([r[0]+12+j*31,r[1]+4,r[0]+28+j*31,r[1]+16],fill=(22,22,24))
def container(m,z0,z1,cn):
    T=R['ct_'+cn]; P=R['cp_'+cn]; D=R['cd_'+cn]; LG=R['lgrey']; x=0.165; y0,y1=0.175,0.515
    m.box(-x,x,y0,y1,z0,z1,T,T,P)
    for sx in (-1,1):                                            # 네 모서리 기둥과 위아래 틀
        for z in (z0,z1-0.012): m.box(min(sx*x,sx*(x+0.004)),max(sx*x,sx*(x+0.004)),y0,y1,z,z+0.012,D)
        m.box(min(sx*x,sx*(x+0.003)),max(sx*x,sx*(x+0.003)),y0,y0+0.012,z0,z1,D); m.box(min(sx*x,sx*(x+0.003)),max(sx*x,sx*(x+0.003)),y1-0.012,y1,z0,z1,D)
    for z in (z0-0.002,z1-0.012):                                # 모서리 쇠 (위 네 귀)
        for xx in (-x-0.002,x-0.014): m.box(xx,xx+0.016,y1-0.004,y1+0.006,z,z+0.014,R['dark'])
    # 뒤쪽 끝의 문: 가운데 이음, 잠금 봉 넷, 손잡이
    zd=z0-0.004
    m.box(-0.003,0.003,y0+0.01,y1-0.01,zd,z0,D)
    for xx in (-0.115,-0.045,0.045,0.115):
        m.box(xx-0.004,xx+0.004,y0+0.005,y1-0.005,zd-0.002,z0,LG); m.box(xx-0.012,xx+0.012,y0+0.12,y0+0.132,zd-0.004,z0,LG)
    for yy in (y0+0.06,y0+0.17,y0+0.28):
        for xx in (-x+0.004,x-0.012): m.box(xx,xx+0.008,yy,yy+0.02,zd,z0,D)    # 경첩
def flatcar(m,z0=-1.48,z1=0.10):
    DK=R['dark']; S=R['sill']; H=R['hole']; G=R['grey']; LG=R['lgrey']
    m.box(-0.045,0.045,0.105,0.17,z0,z1,S,S,S)                                  # 가운데 보
    for sx in (-1,1):
        x=sx*0.165; m.box(min(x,x-sx*0.02),max(x,x-sx*0.02),0.125,0.17,z0+0.02,z1-0.02,H,S,S)   # 구멍 뚫린 옆 보
    n=9
    for i in range(n):
        z=z0+0.06+(z1-z0-0.12)*i/(n-1); m.box(-0.165,0.165,0.14,0.165,z-0.012,z+0.012,S)        # 가로 보
    for z in (z0+0.02,z1-0.06): m.box(-0.17,0.17,0.15,0.172,z,z+0.04,S,R['plat'],S)            # 끝 보
    for z in (z0+0.185,(z0+z1)/2-0.02,(z0+z1)/2+0.02,z1-0.185):                                 # 컨테이너 고정 받침
        for xx in (-0.168,0.148): m.box(xx,xx+0.02,0.17,0.178,z-0.012,z+0.012,LG)
    # 한쪽 끝: 제동 핸들과 난간, 발판
    m.box(0.13,0.136,0.172,0.30,z0+0.03,z0+0.036,LG); m.box(0.105,0.16,0.27,0.325,z0+0.024,z0+0.030,G)
    for xx in (-0.17,0.164): m.box(xx,xx+0.006,0.172,0.26,z0+0.022,z0+0.028,LG)
    m.box(-0.17,0.17,0.255,0.261,z0+0.022,z0+0.028,LG)
    for sx in (-1,1):
        for z in (z0+0.02,z1-0.07): m.box(min(sx*0.17,sx*0.19),max(sx*0.17,sx*0.19),0.07,0.082,z,z+0.05,G)
    m.box(-0.008,0.008,0.085,0.10,z0+0.3,z1-0.3,G)                                               # 제동 배관
    return m
def bogie_d(m,zc,ln=0.42):
    DK=R['dark']; G=R['grey']; LG=R['lgrey']
    m.box(-0.155,0.155,0.0,0.115,zc-ln/2,zc+ln/2,R['bogie'],DK,DK)
    for sx in (-1,1):
        x=sx*0.158; m.box(min(x,x+sx*0.006),max(x,x+sx*0.006),0.045,0.075,zc-ln/2+0.03,zc+ln/2-0.03,G)
        for dz in (-0.03,0.03): m.box(min(x,x+sx*0.008),max(x,x+sx*0.008),0.075,0.105,zc+dz-0.012,zc+dz+0.012,LG)
def cwagon(load):
    # load: [(z0,z1,색)]
    m=Mesh(); m.atl=atl2; flatcar(m)
    for z0,z1,cn in load: container(m,z0,z1,cn)
    bogie_d(m,-1.19); bogie_d(m,-0.19)
    m.box(-0.03,0.03,0.07,0.11,-1.52,-1.45,R['dark']); m.box(-0.03,0.03,0.07,0.11,0.07,0.14,R['dark']); return m
def cshort(cn):
    m=Mesh(); m.atl=atl2; flatcar(m,-0.70,0.10); container(m,-0.61,0.01,cn); bogie_d(m,-0.52,0.26); bogie_d(m,-0.08,0.26)
    m.box(-0.03,0.03,0.07,0.11,-0.74,-0.67,R['dark']); m.box(-0.03,0.03,0.07,0.11,0.07,0.14,R['dark']); return m
def e8200():
    m=Mesh(); m.atl=atl2; B=(.182,.13,.45,.50); DK=R['dark']; G=R['grey']; LG=R['lgrey']; CU=R['copper']
    # 양 끝이 비스듬히 깎인 상자 차체 (앞 유리는 지붕 텍스처 쪽에 그려져 있다)
    m.loft([(-1.85,.176,.13,.33,.345),(-1.73,)+B,(0.11,)+B,(0.23,.176,.13,.33,.345)],R['side'],R['roof'],DK,(-1.85,0.23,0.13,0.50),capf=R['front'],capb=R['front'],arc=3)
    for z0,z1 in ((0.17,0.25),(-1.87,-1.79)): m.box(-0.17,0.17,0.035,0.13,z0,z1,R['skirt'],DK,R['skirt'])     # 앞뒤 스커트
    for z in (-1.42,-0.20): m.box(-0.155,0.155,0.0,0.115,z-0.24,z+0.24,R['bogie'],DK,DK)                     # 2축 대차 둘
    m.box(-0.14,0.14,0.03,0.125,-1.08,-0.54,R['tank'],DK,R['tank'])                                           # 변압기 상자
    # 지붕: 팬터그래프 둘, 애자, 기기 상자
    for zc,sg in ((-1.35,1),(-0.27,-1)):
        m.box(-0.07,0.07,0.50,0.512,zc-0.10,zc+0.10,G)                      # 받침
        for x in (-0.06,0.06): m.box(x-0.008,x+0.008,0.512,0.535,zc-0.09,zc-0.07,CU); m.box(x-0.008,x+0.008,0.512,0.535,zc+0.07,zc+0.09,CU)   # 애자
        # 한 팔 팬터그래프: 아래 팔, 위 팔, 집전판
        za,zb=zc+sg*0.09,zc-sg*0.03
        for i in range(6):
            t0,t1=i/6,(i+1)/6; z0=za+(zb-za)*t0; z1=za+(zb-za)*t1; y0=0.535+0.04*t0; y1=0.535+0.04*t1
            m.box(-0.006,0.006,min(y0,y1),max(y0,y1)+0.006,min(z0,z1),max(z0,z1),LG)
        for i in range(6):
            t0,t1=i/6,(i+1)/6; z0=zb+(za-zb)*0.9*t0; z1=zb+(za-zb)*0.9*t1; y0=0.575+0.045*t0; y1=0.575+0.045*t1
            m.box(-0.005,0.005,min(y0,y1),max(y0,y1)+0.005,min(z0,z1),max(z0,z1),LG)
        zt=zb+(za-zb)*0.9; m.box(-0.10,0.10,0.62,0.628,zt-0.012,zt+0.012,DK)
    for z0,z1 in ((-1.05,-0.90),(-0.86,-0.62)): m.box(-0.09,0.09,0.50,0.525,z0,z1,G,LG,G)
    m.box(-0.004,0.004,0.535,0.54,-1.26,-0.36,CU)                                                             # 지붕 모선
    for z in (0.20,-1.82):                                                                                     # 경적
        m.box(-0.11,-0.09,0.35,0.365,z-0.02,z+0.02,LG)
    for zb_,zf in ((-1.87,0.25),): m.box(-0.03,0.03,0.07,0.11,zb_-0.03,zb_+0.04,DK); m.box(-0.03,0.03,0.07,0.11,zf-0.04,zf+0.03,DK)
    return m
E8=e8200(); CEM=cement(); PAR=parcel()
C40=cwagon([(-1.30,-0.08,'red')]); C20=cwagon([(-1.30,-0.71,'blue'),(-0.67,-0.08,'white')]); C20B=cwagon([(-1.30,-0.71,'orange'),(-0.67,-0.08,'grey')]); CSH=cshort('green')
if __name__=='__main__':
    from build import V,atl
    for m in V.values(): m.atl=atl
    render([(E8,np.array([0,0,0.]))],atl2,'pv_e1.png',W=1200,H=470,az=36,el=16)
    render([(E8,np.array([0,0,0.]))],atl2,'pv_e2.png',W=1200,H=470,az=145,el=32)
    render([(E8,np.array([0,0,0.])),(V['coach'],np.array([0,0,-2.14])),(V['coach'],np.array([0,0,-3.76])),(V['cargo'],np.array([0,0,-5.38]))],atl2,'pv_e3.png',az=62,el=22)
    ims=[Image.open(x) for x in ('pv_e1.png','pv_e2.png')]+[Image.open('pv_e3.png').resize((1200,448))]
    c=Image.new('RGB',(1200,sum(i.height for i in ims)+12),(20,20,20));y=0
    for i in ims: c.paste(i,(0,y)); y+=i.height+6
    c.save('/home/claude/out/기차_8200호대.png'); print(len(E8.P)//3)
    render([(CEM,np.array([0,0,0.]))],atl2,'pv_t1.png',W=1300,H=480,az=62,el=14)
    render([(CEM,np.array([0,0,0.]))],atl2,'pv_t2.png',W=1300,H=480,az=125,el=34)
    render([(V['diesel'],np.array([0,0,0.])),(V['short'],np.array([0,0,-2.14])),(CEM,np.array([0,0,-2.94])),(CEM,np.array([0,0,-4.56])),(V['cargo'],np.array([0,0,-6.18]))],atl2,'pv_t3.png',az=62,el=22)
    ims=[Image.open(x) for x in ('pv_t1.png','pv_t2.png')]+[Image.open('pv_t3.png').resize((1300,485))]
    c=Image.new('RGB',(1300,sum(i.height for i in ims)+12),(20,20,20));y=0
    for i in ims: c.paste(i,(0,y)); y+=i.height+6
    c.save('/home/claude/out/기차_시멘트화차.png'); print(len(CEM.P)//3)
    render([(PAR,np.array([0,0,0.]))],atl2,'pv_p1.png',W=1300,H=440,az=70,el=12)
    render([(PAR,np.array([0,0,0.]))],atl2,'pv_p2.png',W=1300,H=440,az=125,el=30)
    render([(E8,np.array([0,0,0.])),(V['short'],np.array([0,0,-2.14])),(PAR,np.array([0,0,-2.94])),(V['coach'],np.array([0,0,-4.56])),(CEM,np.array([0,0,-6.18])),(V['cargo'],np.array([0,0,-7.80]))],atl2,'pv_p3.png',az=62,el=22)
    ims=[Image.open(x) for x in ('pv_p1.png','pv_p2.png')]+[Image.open('pv_p3.png').resize((1300,485))]
    c=Image.new('RGB',(1300,sum(i.height for i in ims)+12),(20,20,20));y=0
    for i in ims: c.paste(i,(0,y)); y+=i.height+6
    c.save('/home/claude/out/기차_소화물차.png'); print(len(PAR.P)//3)
    render([(C20,np.array([0,0,0.]))],atl2,'pv_k1.png',W=1300,H=470,az=62,el=14)
    render([(C40,np.array([0,0,0.]))],atl2,'pv_k2.png',W=1300,H=470,az=128,el=30)
    render([(V['diesel'],np.array([0,0,0.])),(CSH,np.array([0,0,-2.14])),(C40,np.array([0,0,-2.94])),(C20,np.array([0,0,-4.56])),(CEM,np.array([0,0,-6.18])),(C20B,np.array([0,0,-7.80]))],atl2,'pv_k3.png',az=62,el=22)
    ims=[Image.open(x) for x in ('pv_k1.png','pv_k2.png')]+[Image.open('pv_k3.png').resize((1300,485))]
    c=Image.new('RGB',(1300,sum(i.height for i in ims)+12),(20,20,20));y=0
    for i in ims: c.paste(i,(0,y)); y+=i.height+6
    c.save('/home/claude/out/기차_컨테이너화차.png'); print(len(C20.P)//3,len(C40.P)//3)
