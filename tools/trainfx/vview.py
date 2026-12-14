import sys; sys.path.insert(0,'/home/claude/trainfx'); sys.path.insert(0,'/home/claude/lmfx')
from kit import *; import pdx,os,glob
B='/tmp/h4b/vanilla/gfx/models/buildings/'
class PM:
    def __init__(s,P,U,N,atl): s.P_,s.U_,s.N_,s.atl=P,U,N,atl
    def arrays(s): return s.P_,s.U_,s.N_
def load(name):
    r=pdx.parse(B+name+'.mesh'); out=[]
    for sn,sh in r['object'][0].items():
        for m in sh[0].get('mesh',[]):
            P=np.array(m['p'],np.float32).reshape(-1,3); U=np.array(m['u0'],np.float32).reshape(-1,2) if 'u0' in m else np.zeros((len(P),2),np.float32); T=np.array(m['tri']).reshape(-1,3)
            Pt=P[T].reshape(-1,3); Ut=U[T].reshape(-1,2); n=np.cross(Pt[1::3]-Pt[0::3],Pt[2::3]-Pt[0::3]); n/=np.linalg.norm(n,axis=1)[:,None]+1e-9; Nt=np.repeat(n,3,0)
            d=m['material'][0].get('diff',[''])[0]; f=B+d
            try: tex=Image.open(f).convert('RGB').resize((1024,1024))
            except Exception as e: tex=Image.new('RGB',(1024,1024),(120,120,120)); print('   no tex',d)
            print(name,sn,len(T),d,P.min(0).round(1),P.max(0).round(1)); out.append(PM(Pt,Ut-np.floor(Ut),Nt,tex))
    return out
if __name__=='__main__':
    ims=[]
    for name,title in (('supply_station','supply'),('naval_supply_hub','navalhub'),('navalbase_01','naval1'),('navalbase_03','naval3'),('hangar_flight','air')):
        ms=load(name); render([(m,np.zeros(3)) for m in ms],ms[0].atl,'vv_%s.png'%title,W=900,H=560,az=40,el=32,bg=(60,66,52)); ims.append('vv_%s.png'%title)
