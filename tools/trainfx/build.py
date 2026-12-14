import sys; sys.path.insert(0,'/home/claude/trainfx')
from kit import *
atl=Image.new('RGBA',(AT,AT),(40,42,46,255)); d=ImageDraw.Draw(atl)
R=dict(dz_side=(0,0,1024,120),dz_roof=(0,120,1024,160),co_side=(0,160,1024,280),co_roof=(0,280,1024,320),
       kp_side=(0,320,1024,440),k_roof=(0,440,1024,480),kc_side=(0,480,1024,600),
       c1=(0,600,340,700),c2=(342,600,682,700),c3=(684,600,1024,700),c1t=(0,702,340,738),c2t=(342,702,682,738),c3t=(684,702,1024,738),
       deck=(0,742,512,778),bogie=(0,782,512,842),dark=(524,746,616,838),dz_front=(0,850,128,1020),co_end=(130,850,258,1020),k_end=(260,850,388,1020),frame=(640,746,1020,778),kp_roof=(400,850,1024,890))
WHITE=(232,234,236);BLUE=(24,74,150);RED=(200,36,40);GLASS=(28,40,58);GREY=(150,154,160)
def rect(r,c): d.rectangle([r[0],r[1],r[2]-1,r[3]-1],fill=c)
def sub(r,fx0,fy0,fx1,fy1,c): d.rectangle([r[0]+(r[2]-r[0])*fx0,r[1]+(r[3]-r[1])*fy0,r[0]+(r[2]-r[0])*fx1-1,r[1]+(r[3]-r[1])*fy1-1],fill=c)
# --- diesel side (y .15..0.53 ; z -1.85..0.23)
r=R['dz_side']; rect(r,BLUE); sub(r,0,0.70,1,1,WHITE); sub(r,0,0.66,1,0.70,RED); sub(r,0.665,0,0.87,0.66,(30,84,164))
for i in range(10): sub(r,0.03+i*0.065,0.06,0.033+i*0.065,0.64,(18,58,122))   # 후드 문짝 이음
for i in range(9): sub(r,0.04+i*0.065,0.30,0.04+i*0.065+0.045,0.48,(70,76,84))      # 긴 후드 통풍창
for i in range(9):
    for k in range(4): sub(r,0.045+i*0.065,0.32+k*0.04,0.08+i*0.065,0.335+k*0.04,(40,44,50))
sub(r,0.69,0.08,0.75,0.34,GLASS); sub(r,0.77,0.08,0.84,0.34,GLASS); sub(r,0.855,0.12,0.86,0.95,(60,64,70))  # 운전실 창, 문
sub(r,0.90,0.30,0.97,0.44,(70,76,84)); sub(r,0.0,0.0,0.012,1,(226,196,40)); sub(r,0.988,0,1,1,(226,196,40))
r=R['dz_roof']; rect(r,(120,124,130))
for i in range(4): sub(r,0.08+i*0.14,0.25,0.16+i*0.14,0.75,(60,64,70))   # 지붕 팬
sub(r,0.67,0.0,0.865,1.0,(176,180,184))
r=R['dz_front']; rect(r,BLUE); sub(r,0,0.70,1,1,WHITE); sub(r,0,0.64,1,0.70,RED); sub(r,0.12,0.08,0.45,0.36,GLASS); sub(r,0.55,0.08,0.88,0.36,GLASS); sub(r,0.2,0.76,0.32,0.88,(250,240,180)); sub(r,0.68,0.76,0.8,0.88,(250,240,180)); sub(r,0.44,0.44,0.56,0.56,(250,240,180))
# --- coach side (y .13...52)
r=R['co_side']; rect(r,WHITE); sub(r,0,0.16,1,0.56,(22,40,84)); sub(r,0,0.58,1,0.615,RED); sub(r,0,0.90,1,1,GREY); sub(r,0,0,1,0.08,GREY)
for i in range(11): sub(r,0.105+i*0.073,0.22,0.105+i*0.073+0.055,0.50,GLASS)
for x in (0.03,0.94): sub(r,x,0.16,x+0.035,0.96,(196,200,204)); sub(r,x+0.008,0.22,x+0.027,0.45,GLASS)
r=R['co_roof']; rect(r,(168,172,176))
for i in range(2): sub(r,0.2+i*0.45,0.2,0.36+i*0.45,0.8,(120,124,130))
r=R['co_end']; rect(r,WHITE); sub(r,0,0.16,1,0.56,(22,40,84)); sub(r,0,0.58,1,0.615,RED); sub(r,0.36,0.2,0.64,0.95,(90,94,100))
# --- KTX
KB=(0,82,164)
r=R['kp_side']; rect(r,(240,242,244)); sub(r,0,0.78,1,1,(196,200,206)); sub(r,0,0.36,0.80,0.54,KB)
for i in range(3): sub(r,0.08+i*0.2,0.60,0.20+i*0.2,0.76,(206,210,214))   # 기기실 그릴
for i in range(3):
    for k in range(4): sub(r,0.085+i*0.2,0.62+k*0.035,0.195+i*0.2,0.632+k*0.035,(150,156,162))
d.polygon([(r[0]+1024*0.80,r[1]+120*0.36),(r[0]+1024*0.80,r[1]+120*0.54),(r[0]+1024*0.99,r[1]+120*0.86),(r[0]+1024*0.95,r[1]+120*0.60)],fill=KB)
d.polygon([(r[0]+1024*0.795,r[1]+120*0.10),(r[0]+1024*0.875,r[1]+120*0.42),(r[0]+1024*0.79,r[1]+120*0.34)],fill=GLASS)   # 옆 유리
sub(r,0.70,0.30,0.705,0.95,(150,154,160))
r=R['kc_side']; rect(r,(240,242,244)); sub(r,0,0.78,1,1,(196,200,206)); sub(r,0,0.30,1,0.58,KB)
for i in range(10): sub(r,0.11+i*0.079,0.34,0.11+i*0.079+0.064,0.54,GLASS)
for x in (0.035,0.935): sub(r,x,0.2,x+0.035,0.95,(214,218,222)); sub(r,x+0.008,0.34,x+0.027,0.54,GLASS)
r=R['k_roof']; rect(r,(214,218,222)); sub(r,0,0.42,1,0.58,(180,184,190))
r=R['kp_roof']; rect(r,(214,218,222)); sub(r,0,0.42,0.78,0.58,(180,184,190)); sub(r,0.80,0.12,0.90,0.88,GLASS)
r=R['k_end']; rect(r,(214,218,222)); sub(r,0.3,0.2,0.7,0.95,(60,64,70))
# --- containers
for key,col in (('c1',(170,48,40)),('c2',(34,86,150)),('c3',(40,120,82))):
    r=R[key]; rect(r,col); dk=tuple(int(c*0.78) for c in col); lt=tuple(min(255,int(c*1.12)) for c in col)
    for i in range(34): sub(r,i/34,0.04,i/34+0.012,0.96,dk)
    sub(r,0,0,1,0.05,lt); sub(r,0,0.95,1,1,dk)
    sub(r,0.0,0.04,0.006,0.96,lt); sub(r,0.994,0.04,1,0.96,lt)
    r=R[key+'t']; rect(r,dk)
    for i in range(34): sub(r,i/34,0,i/34+0.012,1,col)
r=R['deck']; rect(r,(84,78,70))
for i in range(40): sub(r,i/40,0,i/40+0.004,1,(60,56,50))
r=R['frame']; rect(r,(52,54,58)); sub(r,0,0,1,0.2,(226,196,40))
r=R['bogie']; rect(r,(38,40,44))
for cx in (0.2,0.8):
    x=r[0]+512*cx; y=r[1]+36; d.ellipse([x-26,y-26,x+26,y+26],fill=(70,72,76)); d.ellipse([x-17,y-17,x+17,y+17],fill=(46,48,52)); d.ellipse([x-5,y-5,x+5,y+5],fill=(120,122,126))
sub(r,0.25,0.3,0.75,0.6,(56,58,62))
rect(R['dark'],(34,36,40))

def bogies(m,zs,ln=0.42,y1=0.115):
    for z in zs: m.box(-0.155,0.155,0.0,y1,z-ln/2,z+ln/2,R['bogie'],R['dark'],R['dark'])
def coup(m,zb,zf):
    m.box(-0.03,0.03,0.07,0.11,zb-0.03,zb+0.04,R['dark']); m.box(-0.03,0.03,0.07,0.11,zf-0.04,zf+0.03,R['dark'])
def diesel():
    m=Mesh(); H=(.150,.15,.40,.44); C=(.180,.15,.46,.53); S=(.150,.15,.36,.40)
    m.loft([(-1.85,)+H,(-0.45,)+H,(-0.449,)+C,(-0.05,)+C,(-0.049,)+S,(0.21,)+S],R['dz_side'],R['dz_roof'],R['dark'],(-1.85,0.23,0.15,0.53),capf=R['dz_front'],capb=R['dz_front'])
    m.box(-0.185,0.185,0.10,0.15,-1.87,0.25,R['frame'],R['deck'],R['frame'])
    bogies(m,[-1.45,-0.25],ln=0.60); m.box(-0.12,0.12,0.03,0.10,-1.05,-0.65,R['dark']); coup(m,-1.87,0.25); return m
def coach():
    m=Mesh(); B=(.185,.13,.44,.52)
    m.loft([(-1.47,)+B,(0.09,)+B],R['co_side'],R['co_roof'],R['dark'],(-1.47,0.09,0.13,0.52),capf=R['co_end'],capb=R['co_end'])
    bogies(m,[-1.17,-0.21]); m.box(-0.13,0.13,0.05,0.13,-0.95,-0.43,R['dark']); coup(m,-1.49,0.11); return m
def flat(a,b):
    m=Mesh(); m.box(-0.18,0.18,0.115,0.165,-1.48,0.10,R['frame'],R['deck'],R['frame'])
    for (z0,z1),k in (((-1.44,-0.72),a),((-0.66,0.06),b)): m.box(-0.165,0.165,0.165,0.505,z0,z1,R[k],R[k+'t'],R[k+'t'])
    bogies(m,[-1.17,-0.21]); coup(m,-1.49,0.11); return m
def ktx_power():
    m=Mesh(); B=(.180,.11,.42,.50)
    m.loft([(-1.85,)+B,(-0.50,)+B,(-0.28,.176,.11,.39,.47),(-0.08,.160,.10,.32,.39),(0.08,.125,.10,.24,.29),(0.18,.08,.10,.17,.20),(0.23,.035,.10,.13,.145)],
           R['kp_side'],R['kp_roof'],R['dark'],(-1.85,0.23,0.10,0.50),capf=R['dark'],capb=R['k_end'],arc=6)
    bogies(m,[-1.45,-0.30],ln=0.5,y1=0.11); return m
def ktx_car():
    m=Mesh(); B=(.180,.11,.42,.50)
    m.loft([(-1.47,)+B,(0.09,)+B],R['kc_side'],R['k_roof'],R['dark'],(-1.47,0.09,0.11,0.50),capf=R['k_end'],capb=R['k_end'],arc=6)
    bogies(m,[-1.33,-0.05],ln=0.36,y1=0.11); return m
V=dict(diesel=diesel(),coach=coach(),cargo=flat('c2','c1'),ktx_power=ktx_power(),ktx_car=ktx_car())
if __name__=='__main__':
    atl.save('atlas.png')
    cg2=flat('c3','c2')
    render([(V['diesel'],np.array([0,0,0.])),(V['coach'],np.array([0,0,-2.14])),(V['cargo'],np.array([0,0,-3.76])),(cg2,np.array([0,0,-5.38]))],atl,'pv_a.png',az=62,el=22)
    render([(V['ktx_power'],np.array([0,0,0.])),(V['ktx_car'],np.array([0,0,-2.14])),(V['ktx_car'],np.array([0,0,-3.76])),(V['ktx_car'],np.array([0,0,-5.38]))],atl,'pv_b.png',az=62,el=22)
    for k,m in V.items(): print(k,len(m.P)//3)
