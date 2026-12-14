# 지도 위 보급 열차 모델을 모드에 넣는다.
# 게임이 쓰는 것은 gfx/models/units/trains 의 부대 열차 엔티티다 (train_locomotive_equipment_N, train_coal_equipment_N, wagon_1/2, flat_wagon, tank_wagon(_2)).
# 원본과 같은 경로의 .asset 을 덮어써 엔티티가 새 모델을 가리키게 한다. 원본 .asset 의 animation 정의는 다른 나라 모델이 쓰므로 그대로 둔다.
import sys,os,re,glob; sys.path.insert(0,'/home/claude/trainfx')
from build import *
from build2 import E8,CEM,PAR,C40,C20,CSH,atl2
VAN='/tmp/h4t/gfx/models/units/trains/'           # 원본 .asset (사용자가 보낸 사본)
W='/home/claude/work/'; D=W+'gfx/models/units/trains/'; os.makedirs(D,exist_ok=True)
for f in glob.glob(D+'tfrkphn_train_*.mesh'): os.remove(f)
OLD=W+'gfx/models/supply/trains/'
if os.path.isdir(OLD):
    for f in glob.glob(OLD+'*'): os.remove(f)
    os.rmdir(OLD)
    try: os.rmdir(W+'gfx/models/supply')
    except OSError: pass
WA={}
for nm,im in (('tfrkphn_train',atl),('tfrkphn_train2',atl2)):
    dif,nrm,spc=weather(im,seed=3 if nm.endswith('n') else 5); WA[nm]=dif
    write_dds(D+nm+'_diffuse.dds',dif); write_dds(D+nm+'_normal.dds',nrm); write_dds(D+nm+'_specular.dds',spc)
S=8.0
def fit(m,zf,zb,L): return scaled(m,S,L/(zf-zb),zf,zback=zb)
M={'diesel':fit(V['diesel'],0.25,-1.87,13.0),'e8200':fit(E8,0.25,-1.87,13.0),'coach':fit(V['coach'],0.11,-1.49,11.2),'cargo':fit(C40,0.11,-1.49,11.2),
   'cargo2':fit(C20,0.11,-1.49,11.2),'cement':fit(CEM,0.11,-1.49,10.8),'parcel':fit(PAR,0.11,-1.49,11.2),'short':fit(CSH,0.11,-0.71,5.9)}
TEX={'e8200':'tfrkphn_train2_diffuse.dds','cement':'tfrkphn_train2_diffuse.dds','parcel':'tfrkphn_train2_diffuse.dds','cargo':'tfrkphn_train2_diffuse.dds','cargo2':'tfrkphn_train2_diffuse.dds','short':'tfrkphn_train2_diffuse.dds'}
def ms(shape,i,t): return '\t\tmeshsettings = {\n\t\t\tname = "%s"\n\t\t\tindex = %d\n\t\t\ttexture_diffuse = "%s"\n\t\t\ttexture_normal = "%s"\n\t\t\ttexture_specular = "%s"\n\t\t\tshader = "PdxMeshTrain"\n\t\t}\n'%(shape,i,t,t.replace('_diffuse','_normal'),t.replace('_diffuse','_specular'))
g='# [안내] 지도 위 보급 열차 모델 (7500호대, 8200호대, 무궁화호 객차, 컨테이너 화차, 유조차). tools/trainfx/install.py 가 만든다.\nobjectTypes = {\n'
for k,m in M.items():
    n='tfrkphn_train_'+k; t=TEX.get(k,'tfrkphn_train_diffuse.dds'); print(n,write_mesh(D+n+'.mesh',n+'_shape',m,t))
    g+='\tpdxmesh = {\n\t\tname = "%s_mesh"\n\t\tfile = "gfx/models/units/trains/%s.mesh"\n%s\t\tscale = 1\n\t}\n'%(n,n,ms(n+'_shape',0,t))
write_mix_mesh(D+'tfrkphn_train_loco_mix.mesh','tfrkphn_train_loco_mix_shape',[(M['diesel'],'tfrkphn_train_diffuse.dds',1),(M['e8200'],'tfrkphn_train2_diffuse.dds',2)])
write_pose_anim(D+'tfrkphn_train_show_a.anim','a'); write_pose_anim(D+'tfrkphn_train_show_b.anim','b')
g+='\tpdxmesh = {\n\t\tname = "tfrkphn_train_loco_mix_mesh"\n\t\tfile = "gfx/models/units/trains/tfrkphn_train_loco_mix.mesh"\n\t\tanimation = { id = "show_a" type = "tfrkphn_train_show_a" }\n\t\tanimation = { id = "show_b" type = "tfrkphn_train_show_b" }\n'+ms('tfrkphn_train_loco_mix_shape',0,'tfrkphn_train_diffuse.dds')+ms('tfrkphn_train_loco_mix_shape',1,'tfrkphn_train2_diffuse.dds')+'\t\tscale = 1\n\t}\n}\n'
open(W+'gfx/entities/TFRKPHN_trains.gfx','w',encoding='utf-8',newline='\r\n').write(g)
SND='\t\tevent = { trigger_once = yes sound = { soundeffect = "tank_engine_medium_move" } }\n'
def ent(name,mesh,loco=False):
    return 'entity = {\n\tname = "%s"\n\tpdxmesh = "%s"\n\tscale = 0.5\n\n\tdefault_state = "idle"\n\tstate = { name = "idle" }\n\tstate = { name = "move"\n%s\t}\n}\n'%(name,mesh,SND if loco else '')
def ent_mix(name):
    st=''.join('\tstate = { name = "%s" animation = "%s" animation_blend_time = 0.0 looping = yes chance = 1 }\n'%(s_,a) for s_ in ('idle','move') for a in ('show_a','show_b'))
    return 'entity = {\n\tname = "%s"\n\tpdxmesh = "tfrkphn_train_loco_mix_mesh"\n\tscale = 0.5\n\n\tdefault_state = "idle"\n%s}\n'%(name,st)
MAP={'train_locomotive_equipment_1':('diesel',1),'train_locomotive_1_equipment_2':('diesel',1),'train_locomotive_2_equipment_2':('diesel',1),'train_locomotive_equipment_3':('diesel',1),
     'train_coal_equipment_1':('short',0),'train_coal_equipment_2':('short',0),'train_coal_equipment_3':('short',0),
     'wagon_1':('coach',0),'wagon_2':('cargo',0),'flat_wagon':('cargo2',0),'tank_wagon':('cement',0),'tank_wagon_2':('parcel',0)}
for base,(k,loco) in MAP.items():
    van=open(VAN+base+'.asset',encoding='utf-8',errors='ignore').read().replace('\r\n','\n'); head=van[:van.index('entity = {')]
    en=base+'_entity'
    txt='# [안내] TFRKPHN: 원본의 animation 정의는 그대로 두고, 엔티티만 한국 열차 모델로 바꾼다. KOR_ 로 시작하는 것은 한국 전용이다.\n'+head+ent(en,'tfrkphn_train_%s_mesh'%k,loco)
    txt+='\n'+(ent_mix('KOR_'+en) if loco else ent('KOR_'+en,'tfrkphn_train_%s_mesh'%k))
    if base=='train_locomotive_1_equipment_2':   # 한국 전용 애니메이션 정의는 한 파일에만
        txt='animation = {\n\tname = "tfrkphn_train_show_a"\n\tfile = "tfrkphn_train_show_a.anim"\n}\n\nanimation = {\n\tname = "tfrkphn_train_show_b"\n\tfile = "tfrkphn_train_show_b.anim"\n}\n\n'+txt
    open(D+base+'.asset','w',encoding='utf-8',newline='\r\n').write(txt)

# 미리보기 (때 입힌 텍스처로)
for m in list(V.values()): m.atl=WA['tfrkphn_train']
for m in (E8,CEM,PAR,C40,C20,CSH): m.atl=WA['tfrkphn_train2']
o=np.array([0,0,0.])
render([(V['diesel'],o),(CSH,np.array([0,0,-2.14])),(V['coach'],np.array([0,0,-2.94])),(C40,np.array([0,0,-4.56])),(CEM,np.array([0,0,-6.18])),(PAR,np.array([0,0,-7.80])),(C20,np.array([0,0,-9.42]))],WA['tfrkphn_train'],'pv_w1.png',W=1500,H=520,az=62,el=22,bg=(60,66,52))
render([(V['diesel'],o)],WA['tfrkphn_train'],'pv_w2.png',W=1500,H=560,az=38,el=16,bg=(60,66,52))
render([(E8,o),(V['coach'],np.array([0,0,-2.14]))],WA['tfrkphn_train'],'pv_w3.png',W=1500,H=560,az=50,el=18,bg=(60,66,52))
ims=[Image.open(x) for x in ('pv_w2.png','pv_w3.png','pv_w1.png')]
c=Image.new('RGB',(1500,sum(i.height for i in ims)+12),(20,20,20));y=0
for i in ims: c.paste(i,(0,y)); y+=i.height+6
c.save('/home/claude/out/기차_원본질감.png')
