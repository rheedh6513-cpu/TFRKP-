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
E8=e8200()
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
