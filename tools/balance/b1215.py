# [안내] 밸런스 손질 (2026-12-15, 사용자 "1,2,3"): 오세훈 정치력 2800→약 1600, 김동연 안정도 +73%→약 +40%, 우원식 정치력 200→약 500.
# 바꾼 줄 끝에 # b1215 표시. 다시 돌려도 두 번 바꾸지 않는다.
import re
W='/home/claude/work/common/national_focus/'
def scale(fn,key,f,rnd):
    p=W+fn; s=open(p,encoding='utf-8-sig').read()
    if '# b1215' in s: print(fn,'이미'); return
    lines=s.split('\n'); tot0=tot1=0
    for i,l in enumerate(lines):
        def rep(m):
            nonlocal tot0,tot1
            v=float(m.group(1))
            if v<=0: return m.group(0)
            nv=round(v*f/rnd)*rnd; nv=max(nv,rnd)
            tot0+=v; tot1+=nv
            txt=('%g'%nv) if rnd<1 else str(int(nv))
            return f'{key} = {txt}'
        nl=re.sub(key+r'\s*=\s*([\d.]+)',rep,l)
        if nl!=l: lines[i]=nl+'\t# b1215'
    open(p,'w',encoding='utf-8',newline='').write('\n'.join(lines)); print(fn,key,round(tot0,3),'->',round(tot1,3))
scale('TFRKPHN_oh_se_hoon_focus.txt','add_political_power',0.57,5)
scale('TFRKPHN_kdy_focus.txt','add_stability',0.55,0.005)
p=W+'TFRKPHN_woo_focus.txt'; s=open(p,encoding='utf-8-sig').read()
if '# b1215' not in s:
    out=[];added=0;pos=0
    for m in re.finditer(r'\n\tfocus\s*=\s*\{',s):
        i=m.end();d=1
        while d: d+=(s[i]=='{')-(s[i]=='}'); i+=1
        b=s[m.start():i]
        if added<300 and 'add_political_power' not in b and 'completion_reward = {' in b:
            j=b.index('completion_reward = {'); k=b.index('\n',j)
            b=b[:k+1]+'\t\t\tadd_political_power = 25\t# b1215\n'+b[k+1:]; added+=25
        out.append(s[pos:m.start()]); out.append(b); pos=i
    out.append(s[pos:]); open(p,'w',encoding='utf-8',newline='').write(''.join(out)); print('woo +',added)
