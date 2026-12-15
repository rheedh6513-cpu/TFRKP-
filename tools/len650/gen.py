# [안내] 덧붙일 문단(aNN.py 의 A, R)을 원문에 끼워 bNN.py 를 만든다 (2026-12-16).
# A = {번호: [(자리, 글)]}  자리: 'end' 끝에 붙임, 'bl' 마지막 문단 앞에 끼움.  R = {번호: [(옛말, 새말)]}
import sys,json,re,importlib.util
W='/home/claude/work/'
sys.path.insert(0,W+'tools/woo_le26')
import _loc,glob as _g
_o=_g.glob
_g.glob=lambda p,**k:[f for f in _o(p,**k) if '_wlen_' not in f]
L=_loc.load(); _g.glob=_o; S=json.load(open('/tmp/scan2.json'))
src,dst=sys.argv[1],sys.argv[2]
sp=importlib.util.spec_from_file_location('a',src); a=importlib.util.module_from_spec(sp); sp.loader.exec_module(a)
out=['# [안내] 650자 늘리기 묶음 (gen.py 가 %s 에서 만든다). 고치려면 %s 를 고치고 다시 돌린다.\nT={}\n'%(src.split('/')[-1],src.split('/')[-1])]
for n,adds in a.A.items():
    k=getattr(a,'K',{}).get(n) or S[str(n)]['keys'][0][0]
    t=L[k].replace('\\"','"').replace('\\n','\n')
    for o,nw in getattr(a,'R',{}).get(n,[]):
        assert o in t,(n,o); t=t.replace(o,nw)
    for pos,x in adds:
        x=x.strip()
        if pos=='end': t=t.rstrip()+'\n\n'+x
        elif pos.startswith('p'):
            ps=t.split('\n\n'); ps.insert(int(pos[1:]),x); t='\n\n'.join(ps)
        else:
            i=t.rstrip().rfind('\n\n'); t=t[:i]+'\n\n'+x+t[i:] if i>0 else t+'\n\n'+x
    out.append("T[%r]='''%s'''\n"%(k,t.replace("'''","\\'\\'\\'")))
open(dst,'w',encoding='utf-8').write(''.join(out))
print('묶음',len(a.A))
