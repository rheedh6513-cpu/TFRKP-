# 부산항 컨테이너 부두 (지도 장식물). 단위는 랜드마크와 같다 (지도에서 0.08배).
# 원점은 부두의 육지 쪽 가운데, 바다는 -z 쪽 (원본 항구 모델과 같은 방향).
import sys,random; sys.path.insert(0,'/home/claude/trainfx')
from kit import *
random.seed(11)
A=Image.new('RGBA',(AT,AT),(60,62,66,255)); d=ImageDraw.Draw(A)
R=dict(apron=(0,0,512,300),quay=(0,304,512,340),cside=(0,344,768,472),ctop=(0,476,768,572),hull=(0,576,768,640),deck=(0,644,400,700),
       sup=(404,644,768,700),red=(520,0,600,60),redd=(604,0,684,60),yel=(688,0,768,60),blu=(772,0,852,60),grey=(856,0,936,60),dark=(940,0,1020,60),
       wh=(520,64,600,124),lamp=(604,64,684,124),roofb=(520,130,768,200),wall=(520,204,768,300),glass=(772,64,852,124),water=(856,64,936,124),
       house=(772,130,1020,200),fender=(772,204,1020,240),truck=(772,244,900,300),funnel=(904,244,1020,300))
def rect(r,c): d.rectangle([r[0],r[1],r[2]-1,r[3]-1],fill=c)
def sub(r,a,b,c2,e,c): d.rectangle([r[0]+(r[2]-r[0])*a,r[1]+(r[3]-r[1])*b,r[0]+(r[2]-r[0])*c2-1,r[1]+(r[3]-r[1])*e-1],fill=c)
PAL=[(170,52,40),(36,84,160),(210,120,40),(40,120,84),(200,196,186),(120,126,134),(150,40,44),(60,110,170),(196,160,60),(96,50,44),(30,60,110),(180,80,40)]
# 부두 바닥: 콘크리트, 크레인 레일, 차선, 야적 칸
r=R['apron']; rect(r,(112,112,108))
for i in range(900):
    x=r[0]+random.random()*512; y=r[1]+random.random()*300; c=random.randint(96,126); d.rectangle([x,y,x+random.randint(4,30),y+random.randint(1,4)],fill=(c,c,c-4))
for v in (0.05,0.19): sub(r,0,v,1,v+0.008,(60,58,56))                                  # 크레인 레일 (바다 쪽)
for i in range(26): sub(r,i/26+0.005,0.25,i/26+0.03,0.258,(206,196,120))                 # 노란 차선
for v in (0.33,0.52,0.71): sub(r,0.02,v,0.98,v+0.006,(220,220,210))
for i in range(13): sub(r,0.02+i*0.08,0.33,0.024+i*0.08,0.90,(200,200,190))
sub(r,0,0.92,1,1,(96,98,96))
r=R['quay']; rect(r,(86,86,84))
for i in range(40): sub(r,i/40,0,i/40+0.004,1,(66,66,64))
sub(r,0,0.7,1,1,(52,60,56))
r=R['fender']; rect(r,(30,30,32))
for i in range(12): sub(r,i/12+0.01,0.1,i/12+0.07,0.9,(52,52,54))
# 컨테이너 더미: 옆면 12x4칸, 윗면 12x3칸
def cgrid(reg,nx,ny,top=False):
    r=R[reg]; W=(r[2]-r[0])/nx; H=(r[3]-r[1])/ny
    for i in range(nx):
        for j in range(ny):
            c=random.choice(PAL); x0=r[0]+i*W; y0=r[1]+j*H; d.rectangle([x0,y0,x0+W-1,y0+H-1],fill=c)
            dk=tuple(int(v*0.72) for v in c)
            if top:
                for k in range(6): d.rectangle([x0+2+k*(W-4)/6,y0+1,x0+3+k*(W-4)/6,y0+H-2],fill=dk)
            else:
                for k in range(10): d.rectangle([x0+2+k*(W-4)/10,y0+2,x0+3+k*(W-4)/10,y0+H-3],fill=dk)
            d.rectangle([x0,y0,x0+W-1,y0+H-1],outline=(34,34,36))
cgrid('cside',12,4); cgrid('ctop',12,3,True)
r=R['hull']; rect(r,(30,40,58)); sub(r,0,0.72,1,1,(140,40,36)); sub(r,0,0.68,1,0.72,(210,210,200)); sub(r,0,0,1,0.08,(52,62,80))
for i in range(60): sub(r,i/60,0.1,i/60+0.002,0.66,(24,32,48))
r=R['deck']; rect(r,(96,60,50))
for i in range(20): sub(r,i/20,0,i/20+0.004,1,(70,44,38))
r=R['sup']; rect(r,(226,226,220))
for j in range(4):
    for i in range(16): sub(r,0.03+i*0.06,0.12+j*0.2,0.07+i*0.06,0.22+j*0.2,(40,56,76))
for k,c in (('red',(196,60,40)),('redd',(150,44,32)),('yel',(214,170,40)),('blu',(40,90,170)),('grey',(128,130,134)),('dark',(36,38,42)),('wh',(224,224,218)),('lamp',(250,244,200)),('glass',(40,60,84)),('water',(40,70,84))):
    rect(R[k],c)
r=R['roofb']; rect(r,(60,104,160))
for i in range(40): sub(r,i/40,0,i/40+0.006,1,(46,84,134))
r=R['wall']; rect(r,(196,196,188))
for i in range(10): sub(r,0.04+i*0.095,0.25,0.10+i*0.095,0.55,(50,64,84))
sub(r,0,0.85,1,1,(150,150,144)); sub(r,0.44,0.6,0.56,1,(90,92,96))
r=R['house']; rect(r,(206,206,198)); sub(r,0.05,0.2,0.95,0.45,(44,60,80)); sub(r,0,0.9,1,1,(150,44,32))
r=R['truck']; rect(r,(60,90,150)); sub(r,0,0,0.3,1,(220,220,214)); sub(r,0.05,0.15,0.25,0.5,(40,56,76))
r=R['funnel']; rect(r,(196,60,40)); sub(r,0,0,1,0.25,(30,30,32)); sub(r,0,0.5,1,0.62,(224,224,218))

def cblock(m,x0,z0,nx,nz,ny,L=2.4,Wd=1.0,H=1.0,y=0.8):
    # 컨테이너 nx개(길이 방향 x) x nz줄 x ny단
    x1=x0+nx*L; z1=z0+nz*Wd; y1=y+ny*H; r=R['cside']; cw=(r[2]-r[0])/12; ch=(r[3]-r[1])/4
    i0=random.randint(0,12-min(nx,12)); j0=random.randint(0,4-min(ny,4)); S=(r[0]+i0*cw,r[1]+j0*ch,r[0]+(i0+min(nx,12))*cw,r[1]+(j0+min(ny,4))*ch)
    i1=random.randint(0,12-min(nz,12)); E_=(r[0]+i1*cw,r[1]+j0*ch,r[0]+(i1+min(nz,12))*cw,r[1]+(j0+min(ny,4))*ch)
    t=R['ctop']; tw=(t[2]-t[0])/12; th=(t[3]-t[1])/3; i2=random.randint(0,12-min(nx,12)); T=(t[0]+i2*tw,t[1],t[0]+(i2+min(nx,12))*tw,t[1]+min(nz,3)*th)
    # box: side=±x면, front/end=±z면. 긴 면이 z면이므로 front/end에 S
    m.box(x0,x1,y,y1,z0,z1,E_,T,S,R['dark'],S)
def beam(m,p0,p1,t,rc):
    x0,y0,z0=p0; x1,y1,z1=p1; n=max(1,int(max(abs(x1-x0),abs(y1-y0),abs(z1-z0))/ (t*3))) if (abs(x1-x0)>1e-6)+(abs(y1-y0)>1e-6)+(abs(z1-z0)>1e-6)>1 else 1
    for i in range(n):
        a=[p0[k]+(p1[k]-p0[k])*i/n for k in range(3)]; b=[p0[k]+(p1[k]-p0[k])*(i+1)/n for k in range(3)]
        m.box(min(a[0],b[0])-t/2,max(a[0],b[0])+t/2,min(a[1],b[1])-t/2,max(a[1],b[1])+t/2,min(a[2],b[2])-t/2,max(a[2],b[2])+t/2,rc)
def gantry(m,x,col='red',boom_up=False):
    # 안벽 크레인: 다리 넷, 문형 보, 바다 쪽 붐과 육지 쪽 뒷팔, 기계실, 꼭대기 A형 틀과 당김줄, 트롤리
    C=R[col]; Dk=R['redd'] if col=='red' else R['dark']; G=R['grey']; y0=0.8; zs,zl=-10.6,-6.4; hw=1.7; yb=9.0
    for xx in (x-hw,x+hw):
        for zz in (zs,zl): m.box(xx-0.22,xx+0.22,y0,yb,zz-0.22,zz+0.22,C); m.box(xx-0.4,xx+0.4,y0,y0+0.35,zz-0.5,zz+0.5,R['dark'])
        beam(m,(xx,y0+3.2,zs),(xx,y0+3.2,zl),0.3,C); beam(m,(xx,yb,zs),(xx,yb,zl),0.36,C)
        beam(m,(xx,y0+3.2,zs),(xx,yb,zl),0.16,Dk)                                     # 가새
    for zz in (zs,zl): beam(m,(x-hw,yb,zz),(x+hw,yb,zz),0.36,C); beam(m,(x-hw,y0+3.2,zz),(x+hw,y0+3.2,zz),0.26,C)
    # 붐 (두 줄 거더)
    zb0,zb1=-19.5,-3.0
    for xx in (x-0.7,x+0.7):
        if boom_up:
            beam(m,(xx,yb+0.5,zl+3.4),(xx,yb+0.5,zs),0.34,C); beam(m,(xx,yb+0.5,zs),(xx,yb+8.2,zs-2.6),0.30,C)
        else:
            beam(m,(xx,yb+0.5,zb1),(xx,yb+0.5,zb0),0.34,C)
    for zz in ([-18.5,-15.5,-12.5,-8.5,-4.5] if not boom_up else [-8.5,-4.5]): beam(m,(x-0.7,yb+0.5,zz),(x+0.7,yb+0.5,zz),0.16,Dk)
    m.box(x-1.0,x+1.0,yb+0.7,yb+2.1,-6.2,-3.4,R['house'],G,R['house'])                    # 기계실
    # A형 틀과 당김줄
    for xx in (x-0.7,x+0.7):
        beam(m,(xx,yb+0.5,zs+0.4),(xx,yb+5.0,zs+1.4),0.2,C); beam(m,(xx,yb+0.5,zl),(xx,yb+5.0,zs+1.4),0.2,C)
        if not boom_up: beam(m,(xx,yb+5.0,zs+1.4),(xx,yb+0.6,-17.5),0.09,Dk); beam(m,(xx,yb+5.0,zs+1.4),(xx,yb+0.6,-13.8),0.09,Dk)
        beam(m,(xx,yb+5.0,zs+1.4),(xx,yb+0.6,-3.4),0.09,Dk)
    beam(m,(x-0.7,yb+5.0,zs+1.4),(x+0.7,yb+5.0,zs+1.4),0.2,C)
    if not boom_up:
        m.box(x-0.5,x+0.5,yb-0.1,yb+0.45,-15.2,-14.2,G); m.box(x-0.03,x+0.03,yb-3.0,yb-0.1,-14.73,-14.67,R['dark']); m.box(x-0.9,x+0.9,yb-3.2,yb-3.0,-15.0,-14.4,R['yel'])   # 트롤리, 줄, 스프레더
def rtg(m,x,z0,z1):
    Y=R['yel']; y0=0.8; h=5.2
    for zz in (z0,z1):
        for xx in (x-0.6,x+0.6): m.box(xx-0.12,xx+0.12,y0,y0+h,zz-0.12,zz+0.12,Y)
        beam(m,(x-0.6,y0+0.3,zz),(x+0.6,y0+0.3,zz),0.2,R['dark'])
    for xx in (x-0.6,x+0.6): beam(m,(xx,y0+h,z0),(xx,y0+h,z1),0.24,Y)
    m.box(x-0.5,x+0.5,y0+h-0.6,y0+h-0.1,(z0+z1)/2-0.5,(z0+z1)/2+0.5,R['grey'])
def light(m,x,z):
    m.box(x-0.07,x+0.07,0.8,9.5,z-0.07,z+0.07,R['grey']); m.box(x-0.5,x+0.5,9.5,9.75,z-0.2,z+0.2,R['dark'],R['dark'],R['dark'],R['lamp'])
def ship(m,x0,x1,zc):
    # 안벽에 붙은 컨테이너선. 뱃머리가 +x
    S=Mesh(); H=R['hull']; L=x1-x0
    secs=[(0,1.2,-0.8,1.6,2.0),(1.2,2.6,-0.8,1.8,2.0),(L*0.80,2.6,-0.8,1.8,2.0),(L*0.92,1.8,-0.8,2.0,2.3),(L,0.15,-0.2,2.3,2.6)]
    S.loft(secs,H,R['deck'],R['dark'],(0,L,-0.8,2.6),capf=R['dark'],capb=H,arc=2)
    for p,u,n in zip(S.P,S.U,S.N):
        m.P.append(np.array([x0+p[2],p[1],zc-p[0]])); m.U.append(u); m.N.append(np.array([n[2],n[1],-n[0]]))
    # 선교와 굴뚝 (뒤쪽), 갑판 위 컨테이너
    m.box(x0+2.6,x0+5.0,2.0,6.4,zc-2.2,zc+2.2,R['sup'],R['wh'],R['sup']); m.box(x0+2.4,x0+5.2,6.4,6.9,zc-2.6,zc+2.6,R['sup'],R['wh'],R['sup'])
    m.box(x0+1.0,x0+2.2,2.0,5.2,zc-0.7,zc+0.7,R['funnel'],R['dark'],R['funnel']); m.box(x0+3.7,x0+3.9,6.9,8.6,zc-0.08,zc+0.08,R['grey'])
    xs=x0+5.8
    while xs+2.4<x1-3.0:
        ny=random.choice([2,3,3,4]); 
        for j in range(4): cblock(m,xs,zc-2.0+j*1.0,1,1,max(1,ny-random.choice([0,0,1])),y=2.0)
        xs+=2.55
def rotm(rx,ry,rz):
    rx,ry,rz=[math.radians(v) for v in (rx,ry,rz)]
    X=np.array([[1,0,0],[0,math.cos(rx),-math.sin(rx)],[0,math.sin(rx),math.cos(rx)]]); Y=np.array([[math.cos(ry),0,math.sin(ry)],[0,1,0],[-math.sin(ry),0,math.cos(ry)]]); Z=np.array([[math.cos(rz),-math.sin(rz),0],[math.sin(rz),math.cos(rz),0],[0,0,1]])
    return Z@Y@X
def put(m,sub,rot=(0,0,0),t=(0,0,0),pivot=(0,0,0)):
    # 따로 만든 덩어리를 돌리고 옮겨서 붙인다
    M=rotm(*rot); pv=np.array(pivot,float); tv=np.array(t,float)
    for p,u,n in zip(sub.P,sub.U,sub.N): m.P.append(M@(np.array(p)-pv)+pv+tv); m.U.append(u); m.N.append(M@np.array(n))
def port(wreck=False):
    rnd=random.Random(11 if not wreck else 23); random.seed(11)
    m=Mesh(); m.atl=A; AP=R['apron']; DK=R['dark']
    m.box(-22,22,-2.5,0.8,-12,10,R['quay'],AP,R['quay'],DK,R['quay'])
    for i in range(14): xx=-21+i*3.2; m.box(xx,xx+0.9,-0.6,0.6,-12.35,-12.0,R['fender'])
    for i in range(12): xx=-20.5+i*3.7; m.box(xx,xx+0.35,0.8,1.15,-11.8,-11.45,DK)
    # 배: 부서진 판에서는 옆으로 기울어 반쯤 가라앉는다
    s=Mesh(); ship(s,-19.5,17.5,-15.2)
    if wreck: put(m,s,rot=(-24,0,3),t=(0,-1.9,-0.8),pivot=(0,0,-15.2))
    else: put(m,s)
    # 안벽 크레인: 부서진 판에서는 넘어지거나 꺾인다
    fall=[(0,0,0)]*5 if not wreck else [(-78,0,6),(0,0,0),(64,8,0),(-20,0,-70),(0,0,0)]
    for i,x in enumerate((-15.5,-7.5,0.5,8.5,16.5)):
        s=Mesh(); gantry(s,x,'red' if i%2==0 else 'blu',boom_up=(i==4))
        if wreck and i in (1,4):                                       # 서 있지만 붐이 떨어져 나간 것: 위쪽을 깎아 낸다
            keep=[k for k in range(0,len(s.P),3) if max(s.P[k][1],s.P[k+1][1],s.P[k+2][1])<9.6]
            s2=Mesh()
            for k in keep: s2.P+=s.P[k:k+3]; s2.U+=s.U[k:k+3]; s2.N+=s.N[k:k+3]
            s=s2
        put(m,s,rot=fall[i],pivot=(x,0.8,-8.5 if fall[i][0]<=0 else -8.5))
    # 야적장
    for bz in (-3.4,0.0,3.4):
        x=-20.5
        while x<12.5:
            nx=random.choice([2,3,3,4]); ny=random.choice([2,3,3,4,4])
            if x+nx*2.4>13.5: break
            if not wreck: cblock(m,x,bz,nx,3,ny)
            else:
                r_=rnd.random()
                if r_<0.35: cblock(m,x,bz,nx,3,1)                       # 무너져 한 단만 남음
                elif r_<0.6:
                    s=Mesh(); cblock(s,x,bz,nx,3,max(1,ny-1)); put(m,s,rot=(rnd.uniform(-10,10),rnd.uniform(-14,14),rnd.uniform(-8,8)),t=(0,-0.2,0),pivot=(x+nx*1.2,0.8,bz+1.5))
                # 나머지는 빈 터 (불탄 자리)
                else: m.box(x,x+nx*2.4,0.8,0.84,bz,bz+3,DK)
            x+=nx*2.4+0.5
    if wreck:                                                           # 흩어진 컨테이너와 잔해, 그을린 자국
        for k in range(46):
            s=Mesh(); cblock(s,0,0,1,1,1,y=0); x=rnd.uniform(-20,13); z=rnd.uniform(-10,9)
            put(m,s,rot=(rnd.choice([0,0,90,rnd.uniform(-30,30)]),rnd.uniform(0,180),rnd.uniform(-25,25)),t=(x,0.9+rnd.uniform(0,0.4),z))
        for k in range(30):
            x=rnd.uniform(-21,20); z=rnd.uniform(-11,9); w=rnd.uniform(1.0,3.5); m.box(x,x+w,0.8,0.83,z,z+rnd.uniform(1.0,3.0),DK)
        for k in range(40):
            x=rnd.uniform(-21,20); z=rnd.uniform(-11,9); s=Mesh(); s.box(-0.5,0.5,0,rnd.uniform(0.2,0.6),-0.3,0.3,R['grey'] if k%2 else R['redd']); put(m,s,rot=(rnd.uniform(-40,40),rnd.uniform(0,180),rnd.uniform(-40,40)),t=(x,0.85,z))
    for k,(x,bz) in enumerate(((-17.0,-3.4),(-4.0,0.0),(7.5,3.4),(-11.0,3.4),(3.0,-3.4))):
        s=Mesh(); rtg(s,x,bz-0.5,bz+3.5)
        if wreck: put(m,s,rot=[(0,0,80),(0,0,0),(-75,0,0),(0,0,-60),(15,0,25)][k],pivot=(x,0.8,bz+1.5))
        else: put(m,s)
    # 건물: 부서진 판에서는 지붕이 날아가고 벽만 남는다
    if not wreck:
        m.box(14.5,21.0,0.8,3.6,3.0,8.6,R['wall'],R['roofb'],R['wall']); m.box(14.2,21.3,3.6,3.9,2.7,8.9,R['roofb'],R['roofb'],R['roofb'])
        m.box(15.0,19.0,0.8,5.4,-2.6,1.4,R['wall'],R['grey'],R['wall']); m.box(16.2,17.8,5.4,6.6,-1.4,0.2,R['house'],R['grey'],R['house'])
        m.box(-21.5,-15.5,0.8,2.6,7.4,9.6,R['wall'],R['roofb'],R['wall'])
    else:
        m.box(14.5,21.0,0.8,2.2,3.0,3.3,R['wall']); m.box(14.5,14.8,0.8,3.0,3.0,8.6,R['wall']); m.box(14.5,21.0,0.8,1.4,8.3,8.6,R['wall']); m.box(14.8,20.7,0.8,0.9,3.3,8.3,DK)
        s=Mesh(); s.box(-3.4,3.4,0,0.3,-3.0,3.0,R['roofb']); put(m,s,rot=(18,10,-22),t=(18.5,1.4,5.6))
        m.box(15.0,19.0,0.8,2.6,-2.6,1.4,R['wall'],DK,R['wall']); m.box(15.0,16.4,2.6,4.4,-2.6,-0.8,R['wall'],DK,R['wall'])
        m.box(-21.5,-15.5,0.8,1.3,7.4,9.6,R['wall'],DK,R['wall'])
    for k,(x,z) in enumerate(((-21,-5.6),(-7,-5.6),(7,-5.6),(21,-5.6),(-14,7.0),(0,7.0),(12.5,7.0))):
        s=Mesh(); light(s,x,z)
        if wreck and k%2==0: put(m,s,rot=(rnd.choice([-82,82]),0,rnd.uniform(-20,20)),pivot=(x,0.8,z))
        elif wreck and k==3: put(m,s,rot=(0,0,35),pivot=(x,0.8,z))
        else: put(m,s)
    for x,z in ((-12,-5.2),(-2,-5.0),(5,-5.3),(11,-5.1),(13.5,6.6),(-6,7.2)):
        s=Mesh(); s.box(0,1.9,0,0.7,-0.35,0.35,R['truck'] if not wreck else DK,R['wh'] if not wreck else DK,R['truck'] if not wreck else DK)
        put(m,s,rot=(0,rnd.uniform(-60,60) if wreck else 0,rnd.choice([0,90]) if wreck else 0),t=(x,0.8 if not wreck else 1.0,z))
    return m
PORT=port(); WRECK=port(True)
if __name__=='__main__':
    dif,nrm,spc=weather(A,seed=9); PORT.atl=dif
    render([(PORT,np.zeros(3))],dif,'pv_port1.png',W=1500,H=820,az=215,el=30,bg=(44,66,74))
    render([(PORT,np.zeros(3))],dif,'pv_port2.png',W=1500,H=820,az=150,el=22,bg=(44,66,74))
    a=Image.open('pv_port1.png'); b=Image.open('pv_port2.png'); c=Image.new('RGB',(1500,1646),(20,20,20)); c.paste(a,(0,0)); c.paste(b,(0,826)); c.save('/home/claude/out/부산항_미리보기.png'); print(len(PORT.P)//3)
    WRECK.atl=dif; render([(WRECK,np.zeros(3))],dif,'pv_wr1.png',W=1500,H=820,az=215,el=30,bg=(44,66,74)); render([(WRECK,np.zeros(3))],dif,'pv_wr2.png',W=1500,H=820,az=150,el=22,bg=(44,66,74))
    a=Image.open('pv_wr1.png'); b_=Image.open('pv_wr2.png'); c=Image.new('RGB',(1500,1646),(20,20,20)); c.paste(a,(0,0)); c.paste(b_,(0,826)); c.save('/home/claude/out/부산항_부서진모습.png'); print(len(WRECK.P)//3)
