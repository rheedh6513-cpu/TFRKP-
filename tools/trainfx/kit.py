import numpy as np, math, struct
from PIL import Image, ImageDraw
AT=1024
class Mesh:
    def __init__(s): s.P=[];s.U=[];s.N=[]
    def tri(s,p,uv,out):
        p=[np.array(q,float) for q in p]; n=np.cross(p[1]-p[0],p[2]-p[0])
        if np.dot(n,out)<0: p=[p[0],p[2],p[1]]; uv=[uv[0],uv[2],uv[1]]; n=-n
        n=n/(np.linalg.norm(n)+1e-12)
        for q,t in zip(p,uv): s.P.append(q); s.U.append(t); s.N.append(n)
    def quad(s,p,rect,out,uv=None):
        # p: bl,br,tr,tl ; rect pixels (x0,y0,x1,y1)
        x0,y0,x1,y1=[v/AT for v in rect]
        uv=uv or [(x0,y1),(x1,y1),(x1,y0),(x0,y0)]
        s.tri([p[0],p[1],p[2]],[uv[0],uv[1],uv[2]],out); s.tri([p[0],p[2],p[3]],[uv[0],uv[2],uv[3]],out)
    def box(s,x0,x1,y0,y1,z0,z1,side,top=None,end=None,bottom=None,front=None):
        top=top or side; end=end or side; bottom=bottom or end; front=front or end
        s.quad([(x1,y0,z0),(x1,y0,z1),(x1,y1,z1),(x1,y1,z0)],side,(1,0,0))
        s.quad([(x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0)],side,(-1,0,0))
        s.quad([(x0,y1,z0),(x0,y1,z1),(x1,y1,z1),(x1,y1,z0)],top,(0,1,0))
        s.quad([(x0,y0,z0),(x0,y0,z1),(x1,y0,z1),(x1,y0,z0)],bottom,(0,-1,0))
        s.quad([(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],front,(0,0,1))
        s.quad([(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0)],end,(0,0,-1))
    def loft(s,secs,side,roof,dark,zr,capf=None,capb=None,arc=5):
        # secs: list of (z,w,y0,ys,yt) back->front ; side u maps z over zr=(zmin,zmax), v maps y over (ylo,yhi)
        zmin,zmax,ylo,yhi=zr
        def prof(w,y0,ys,yt):
            pts=[(-w,y0),(-w,ys)]
            for i in range(1,arc):
                a=math.pi*i/arc; pts.append((-w*math.cos(a)*0.98 if False else -w*math.cos(a), ys+(yt-ys)*math.sin(a)))
            pts+= [(w,ys),(w,y0)]; return pts
        def suv(y,z):
            x0,y0,x1,y1=side; return ((x0+(x1-x0)*(z-zmin)/(zmax-zmin))/AT,(y1-(y1-y0)*(y-ylo)/(yhi-ylo))/AT)
        def ruv(k,n,z):
            x0,y0,x1,y1=roof; return ((x0+(x1-x0)*(z-zmin)/(zmax-zmin))/AT,(y0+(y1-y0)*k/n)/AT)
        PR=[(z,prof(w,a,b,c)) for z,w,a,b,c in secs]
        for (za,pa),(zb,pb) in zip(PR,PR[1:]):
            n=len(pa)
            for k in range(n-1):
                q=[(pa[k][0],pa[k][1],za),(pb[k][0],pb[k][1],zb),(pb[k+1][0],pb[k+1][1],zb),(pa[k+1][0],pa[k+1][1],za)]
                mid=np.mean([q[0],q[2]],0); out=np.array([mid[0],mid[1]-0.25,0.0])
                if k==0 or k==n-2:
                    uv=[suv(q[0][1],za),suv(q[1][1],zb),suv(q[2][1],zb),suv(q[3][1],za)]; out=np.array([np.sign(mid[0]),0,0])
                else:
                    uv=[ruv(k-1,n-3,za),ruv(k-1,n-3,zb),ruv(k,n-3,zb),ruv(k,n-3,za)]
                s.quad(q,None or (0,0,1,1),out,uv)
            # bottom
            s.quad([(pa[0][0],pa[0][1],za),(pb[0][0],pb[0][1],zb),(pb[-1][0],pb[-1][1],zb),(pa[-1][0],pa[-1][1],za)],dark,(0,-1,0))
        for (z,p),rect,out in ((PR[0],capb,(0,0,-1)),(PR[-1],capf,(0,0,1))):
            if rect is None: continue
            xs=[a for a,b in p]; ys=[b for a,b in p]; x0,y0,x1,y1=rect
            def cuv(a,b): return ((x0+(x1-x0)*(a-min(xs))/(max(xs)-min(xs)+1e-9))/AT,(y1-(y1-y0)*(b-min(ys))/(max(ys)-min(ys)+1e-9))/AT)
            c=(0,(min(ys)+max(ys))/2)
            pl=p+[p[0]]
            for a,b in zip(pl,pl[1:]):
                s.tri([(c[0],c[1],z),(a[0],a[1],z),(b[0],b[1],z)],[cuv(*c),cuv(*a),cuv(*b)],out)
    def cyl(s,secs,cy,rect,n=14,capf=None,capb=None):
        # z축을 따라 놓인 원통. secs: [(z,반지름)] 뒤->앞. 텍스처: u=z, v=둘레
        x0,y0,x1,y1=rect; zmin,zmax=secs[0][0],secs[-1][0]
        def pt(z,r,i): a=2*math.pi*i/n; return (r*math.sin(a),cy+r*math.cos(a),z)
        def uv(z,i): return ((x0+(x1-x0)*(z-zmin)/(zmax-zmin))/AT,(y0+(y1-y0)*i/n)/AT)
        for (za,ra),(zb,rb) in zip(secs,secs[1:]):
            for i in range(n):
                q=[pt(za,ra,i),pt(zb,rb,i),pt(zb,rb,i+1),pt(za,ra,i+1)]; mid=np.mean(q,0); out=np.array([mid[0],mid[1]-cy,(ra-rb)*0.5*np.sign(zb-za) if False else 0.0])
                s.quad(q,(0,0,1,1),out,[uv(za,i),uv(zb,i),uv(zb,i+1),uv(za,i+1)])
        for (z,r),rc,out in ((secs[0],capb,(0,0,-1)),(secs[-1],capf,(0,0,1))):
            if rc is None: continue
            cu=((rc[0]+rc[2])/2/AT,(rc[1]+rc[3])/2/AT)
            for i in range(n): s.tri([(0,cy,z),pt(z,r,i),pt(z,r,i+1)],[cu,cu,cu],out)
    def arrays(s):
        return np.array(s.P,np.float32),np.array(s.U,np.float32),np.array(s.N,np.float32)

def write_mesh(path,shape,m,diff):
    P,U,N=m.arrays(); n=len(P)
    ta=np.zeros((n,4),np.float32); ta[:,2]=1; ta[:,3]=1
    side=np.abs(N[:,2])>0.9; ta[side]=[1,0,0,1]
    def prop(name,t,vals):
        nb=name.encode(); out=b'!'+bytes([len(nb)])+nb+t.encode()+struct.pack('<I',len(vals))
        if t=='i': out+=struct.pack('<%di'%len(vals),*vals)
        elif t=='f': out+=struct.pack('<%df'%len(vals),*vals)
        else:
            for x in vals:
                sb=x.encode()+b'\0'; out+=struct.pack('<I',len(sb))+sb
        return out
    b=b'@@b@'+prop('pdxasset','i',[1,0])+b'[object\0'+b'[['+shape.encode()+b'\0'+b'[[[mesh\0'
    b+=prop('p','f',P.ravel().tolist())+prop('n','f',N.ravel().tolist())+prop('ta','f',ta.ravel().tolist())+prop('u0','f',U.ravel().tolist())+prop('tri','i',list(range(n)))
    mn,mx=P.min(0),P.max(0)
    b+=b'[[[[aabb\0'+prop('min','f',mn.tolist())+prop('max','f',mx.tolist())
    b+=b'[[[[material\0'+prop('shader','s',['PdxMeshTrain'])+prop('diff','s',[diff])+prop('n','s',['nonormal.dds'])+prop('spec','s',['noproperties.dds'])
    b+=b'[locator\0'
    open(path,'wb').write(b); return n//3

def write_dds(path,img):
    img=img.convert('RGBA'); w,h=img.size; mips=[]
    im=img
    while True:
        a=np.asarray(im)[:,:,[2,1,0,3]]; mips.append(a.tobytes())
        if im.size==(1,1): break
        im=im.resize((max(1,im.size[0]//2),max(1,im.size[1]//2)),Image.LANCZOS)
    hdr=struct.pack('<4s7I44x',b'DDS ',124,0x1|0x2|0x4|0x8|0x1000|0x20000,h,w,w*4,0,len(mips))
    hdr+=struct.pack('<2I4s5I',32,0x41,b'\0\0\0\0',32,0xff0000,0xff00,0xff,0xff000000)
    hdr+=struct.pack('<5I',0x1000|0x400000|0x8,0,0,0,0)
    assert len(hdr)==128
    open(path,'wb').write(hdr+b''.join(mips))

def render(meshes,atlas,out,W=1500,H=560,az=38,el=24,zoom=1.0,bg=(92,104,84)):
    A=np.asarray(atlas.convert('RGB'),np.float32)
    img=np.zeros((H,W,3),np.float32)+np.array(bg,np.float32); zb=np.full((H,W),1e9)
    a=math.radians(az); e=math.radians(el)
    f=-np.array([math.cos(e)*math.sin(a),math.sin(e),math.cos(e)*math.cos(a)]); r=np.cross([0,1,0],f); r/=np.linalg.norm(r); u=np.cross(f,r)
    sun=np.array([0.45,0.75,0.5]); sun/=np.linalg.norm(sun)
    allP=np.concatenate([m.arrays()[0]+off for m,off in meshes]); c=(allP.min(0)+allP.max(0))/2
    ext=max(np.ptp(allP@r),np.ptp(allP@u)*W/H); sc=W*0.94/ext*zoom
    for m,off in meshes:
        P,U,N=m.arrays(); P=P+off
        A=np.asarray(getattr(m,'atl',atlas).convert('RGB'),np.float32)
        X=(P-c)@r*sc+W/2; Y=H/2-(P-c)@u*sc; Z=(P-c)@f
        for i in range(0,len(P),3):
            n=N[i]
            if np.dot(n,f)>0.05: continue
            x,y,z=X[i:i+3],Y[i:i+3],Z[i:i+3]
            x0,x1=int(max(0,math.floor(x.min()))),int(min(W-1,math.ceil(x.max()))); y0,y1=int(max(0,math.floor(y.min()))),int(min(H-1,math.ceil(y.max())))
            if x1<x0 or y1<y0: continue
            gx,gy=np.meshgrid(np.arange(x0,x1+1)+0.5,np.arange(y0,y1+1)+0.5)
            d=(y[1]-y[2])*(x[0]-x[2])+(x[2]-x[1])*(y[0]-y[2])
            if abs(d)<1e-9: continue
            w0=((y[1]-y[2])*(gx-x[2])+(x[2]-x[1])*(gy-y[2]))/d; w1=((y[2]-y[0])*(gx-x[2])+(x[0]-x[2])*(gy-y[2]))/d; w2=1-w0-w1
            ok=(w0>=-1e-4)&(w1>=-1e-4)&(w2>=-1e-4)
            zz=w0*z[0]+w1*z[1]+w2*z[2]; sub=zb[y0:y1+1,x0:x1+1]; ok&=zz<sub
            if not ok.any(): continue
            uu=np.clip((w0*U[i,0]+w1*U[i+1,0]+w2*U[i+2,0])*AT,0,AT-1).astype(int); vv=np.clip((w0*U[i,1]+w1*U[i+1,1]+w2*U[i+2,1])*AT,0,AT-1).astype(int)
            col=A[vv,uu]*(0.55+0.5*max(0,float(np.dot(n,sun))))
            im=img[y0:y1+1,x0:x1+1]; im[ok]=col[ok]; sub[ok]=zz[ok]
    Image.fromarray(np.clip(img,0,255).astype(np.uint8)).save(out)

def _prop(name,t,vals):
    nb=name.encode(); out=b'!'+bytes([len(nb)])+nb+t.encode()+struct.pack('<I',len(vals))
    if t=='i': out+=struct.pack('<%di'%len(vals),*vals)
    elif t=='f': out+=struct.pack('<%df'%len(vals),*vals)
    else:
        for x in vals:
            sb=x.encode()+b'\0'; out+=struct.pack('<I',len(sb))+sb
    return out
def write_mix_mesh(path,shape,parts,bones=('root','a','b')):
    # parts: [(Mesh, diffuse 이름, 뼈 번호)]. 한 모양 안에 메시 여럿과 뼈대 하나. 뼈마다 통째로 붙여서 애니메이션으로 숨기거나 보인다.
    b=b'@@b@'+_prop('pdxasset','i',[1,0])+b'[object\0'+b'[['+shape.encode()+b'\0'
    for m,diff,bi in parts:
        P,U,N=m.arrays(); n=len(P); ta=np.zeros((n,4),np.float32); ta[:,2]=1; ta[:,3]=1; ta[np.abs(N[:,2])>0.9]=[1,0,0,1]
        b+=b'[[[mesh\0'+_prop('p','f',P.ravel().tolist())+_prop('n','f',N.ravel().tolist())+_prop('ta','f',ta.ravel().tolist())+_prop('u0','f',U.ravel().tolist())+_prop('tri','i',list(range(n)))
        b+=b'[[[[aabb\0'+_prop('min','f',P.min(0).tolist())+_prop('max','f',P.max(0).tolist())
        b+=b'[[[[material\0'+_prop('shader','s',['PdxMeshTrain'])+_prop('diff','s',[diff])+_prop('n','s',['nonormal.dds'])+_prop('spec','s',['noproperties.dds'])
        b+=b'[[[[skin\0'+_prop('bones','i',[1])+_prop('ix','i',[v for _ in range(n) for v in (bi,-1,-1,-1)])+_prop('w','f',[v for _ in range(n) for v in (1.0,0.0,0.0,0.0)])
    b+=b'[[[skeleton\0'
    for i,name in enumerate(bones):
        b+=b'[[[['+name.encode()+b'\0'+_prop('ix','i',[i])+(_prop('pa','i',[0]) if i else b'')+_prop('tx','f',[1,0,0,0,1,0,0,0,1,0,0,0])
    b+=b'[locator\0'
    open(path,'wb').write(b)
def write_pose_anim(path,show,bones=('root','a','b'),drop=-60.0):
    # 움직임 없는 자세 하나. show 뼈만 제자리에 두고 나머지는 아주 작게 줄여 땅 밑으로 내린다.
    b=b'@@b@'+_prop('pdxasset','i',[1,0])+b'[info\0'+_prop('fps','f',[15.0])+_prop('sa','i',[25])+_prop('j','i',[len(bones)])
    for name in bones:
        hid=(name not in ('root',show))
        b+=b'[['+name.encode()+b'\0'+_prop('sa','s',[''])+_prop('t','f',[0.0,drop if hid else 0.0,0.0])+_prop('q','f',[0.0,0.0,0.0,1.0])+_prop('s','f',[0.001 if hid else 1.0])
    b+=b'[samples\0'
    open(path,'wb').write(b)

def scaled(m,S,Sz,zfront,zoff=-0.1,zback=None):
    # 부대 열차 규격으로 옮긴 사본. 이 규격은 원점이 차량 뒤쪽 끝이고 앞이 -z 다 (게임에서 확인: +z 를 앞으로 두면 거꾸로 달린다).
    # 세로축으로 반 바퀴 돌려서 놓는다 (거울 뒤집기가 아니라 돌리기라 면 방향은 그대로다).
    n=Mesh(); n.P=[np.array([-p[0]*S,p[1]*S,-(p[2]-zback)*Sz+zoff]) for p in m.P]; n.U=list(m.U); n.N=[np.array([-q[0],q[1],-q[2]]) for q in m.N]
    if hasattr(m,'atl'): n.atl=m.atl
    return n

def weather(img,seed=3):
    # 원본 게임 열차 텍스처의 결에 맞춘다: 채도와 밝기를 낮추고, 면 경계에 어두운 홈과 밝은 닳은 모서리, 얼룩과 흘러내린 때, 고운 알갱이.
    import cv2
    rng=np.random.default_rng(seed); a=np.asarray(img.convert('RGB')).astype(np.float32)/255.0; h,w=a.shape[:2]
    g=a.mean(2,keepdims=True); a=g+(a-g)*0.72; a*=0.80; a=a*np.array([1.02,1.0,0.96],np.float32)          # 채도, 밝기, 살짝 따뜻하게
    lum=cv2.GaussianBlur(a.mean(2),(0,0),0.8)
    gx=cv2.Sobel(lum,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(lum,cv2.CV_32F,0,1,ksize=3); edge=np.clip(np.sqrt(gx*gx+gy*gy)*3.0,0,1)
    groove=cv2.GaussianBlur(edge,(0,0),1.0); wear=np.clip(cv2.GaussianBlur(edge,(0,0),2.2)-groove*0.7,0,1)
    def noise(scale,amp):
        n=rng.random((max(2,h//scale),max(2,w//scale))).astype(np.float32); return (cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)-0.5)*amp
    blot=noise(64,0.16)+noise(24,0.10)+noise(8,0.06)
    streak=cv2.GaussianBlur(cv2.resize(rng.random((1,w//3)).astype(np.float32),(w,h),interpolation=cv2.INTER_LINEAR),(0,0),sigmaX=1.5,sigmaY=14)-0.5
    grain=(rng.random((h,w)).astype(np.float32)-0.5)*0.05
    shade=1.0+blot+streak*0.10+grain-groove*0.35+wear*0.22
    out=np.clip(a*shade[:,:,None]+wear[:,:,None]*0.03,0,1); out=cv2.GaussianBlur(out,(0,0),0.45)
    # 법선 맵: 밝기와 홈을 높이로 삼는다. 원본 꼴(R=G=x, B=0, A=y)
    hgt=cv2.GaussianBlur(lum*0.35-groove*0.9+blot*0.3,(0,0),0.9); nx=-cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=3)*1.6; ny=-cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=3)*1.6
    nx=np.clip(nx,-1,1); ny=np.clip(ny,-1,1); X=(nx*127+128).astype(np.uint8); Y=(ny*127+128).astype(np.uint8)
    nrm=Image.fromarray(np.dstack([X,X,np.zeros_like(X),Y]),'RGBA')
    # 속성 맵: 원본 기관차 값 언저리의 무광 금속. 어두운 유리는 조금 더 반들거리게
    glass=(lum<0.16).astype(np.float32); spec=np.dstack([np.zeros((h,w)),np.full((h,w),128.0),16+glass*70,54+glass*90+wear*40]).clip(0,255).astype(np.uint8)
    return Image.fromarray((out*255).astype(np.uint8),'RGB'),nrm,Image.fromarray(spec,'RGBA')
