# HOI4 스크립트 효과와 조건은 인자를 받지 못한다. $이름$ 자리표시자, 블록으로 부르는 호출, 등록 안 된 슈퍼 이벤트 이름을 찾는다.
import re, glob, os
W='/home/claude/work/'
def rd(p): return re.sub(r'#[^\n]*','',open(p,encoding='utf-8-sig',errors='replace').read())
F=[p for d in ('common','events') for p in glob.glob(W+d+'/**/*.txt',recursive=True)]
T={p:rd(p) for p in F}
names=set()
for p,s in T.items():
    if '/scripted_effects/' in p or '/scripted_triggers/' in p:
        depth=0
        for m in re.finditer(r'([\w.\-]+)\s*=\s*\{|\{|\}',s):
            if m[0]=='}': depth-=1
            else:
                if depth==0 and m[1]: names.add(m[1])
                depth+=1
bad=[]
tok=set(); 
for p in glob.glob(W+'common/synchronized_dynamic_tokens/*.txt'): tok|=set(rd(p).split())
for p,s in T.items():
    r=p[len(W):]
    for m in re.finditer(r'\$[A-Za-z_]\w*\$',s): bad.append(('자리표시자',m[0],r))
    for m in re.finditer(r'token:(TFRKPHN_SE_\w+)',s):
        if m[1] not in tok: bad.append(('등록 안 된 슈퍼 이벤트',m[1],r))
    top=0
    for m in re.finditer(r'([\w.\-]+)\s*=\s*\{|\{|\}',s):
        if m[0]=='}': top-=1; continue
        if m[1] in names and top>0: bad.append(('블록 호출',m[1],r))
        top+=1
for b in sorted(set(bad)): print(*b)
print('issues',len(bad))
