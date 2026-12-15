import json,re,glob,os
R='/home/claude/work/'
# loc: normal then replace, sorted (later wins); skip protected user files
files=sorted(glob.glob(R+'localisation/**/*.yml',recursive=True))
files=[f for f in files if '/replace/' not in f]+sorted(glob.glob(R+'localisation/**/replace/**/*.yml',recursive=True))
L={}
for f in files:
    b=os.path.basename(f)
    if 'TFRKP_HN_l_korean' in b or '_my_' in b: continue
    for line in open(f,encoding='utf-8-sig',errors='ignore'):
        m=re.match(r'\s*([\w.\-]+):\d*\s*"(.*)"\s*$',line)
        if m: L[m.group(1)]=m.group(2)
fs=open(R+'common/national_focus/TFRKPHN_cho_focus.txt',encoding='utf-8-sig').read()
def block(s,i):
    st=s.rfind('focus = {',0,i);d=0
    for j in range(st,len(s)):
        if s[j]=='{':d+=1
        elif s[j]=='}':
            d-=1
            if d==0:return s[st:j+1]
evsrc=''.join(open(f,encoding='utf-8-sig',errors='ignore').read() for f in glob.glob(R+'events/*.txt'))
def clean(t): return t.replace('\\n','\n').replace('\\"','"')
def tt(k):
    v=L.get(k,'');v=re.sub(r'§.','',v);return clean(v)
rem=json.load(open('/tmp/cho_rem.json'))
done={'17','22','26','24','23','25','t1','t3','q1','q6','q4','q8','27','kl0','ef0','eh1','kl1','eh3','eh4','kl2','eh5','eh6','eh0','pp0','eh2','pp1','pp2','ef1','ef2','ef3','ef4','ef5','ef6','k21','k23','m1','m3','m2','m5','m4','m6','k24','k25','k26','r2','r3','r4','r5','r6','r7','r8','k27','kd0','ka0','kh0','km0','kf0','ky0','kh1','kd1'}
out=['# 조원진 트리 중점 내용 (아이콘 그릴 때 참고)\n',
'번호는 `조원진_아이콘_남은것.md`의 번호와 같다. 파일 이름은 "번호_이름.png".\n',
'이미 그린 것은 [완료]로 표시했다. 사건 본문은 그림의 분위기와 소재를 잡는 데만 쓰고, 그림에 큰 제목 글자는 넣지 않는다.\n']
for n,suf,name,x,y in rem:
    fid='TFRKPHN_cho_'+suf
    i=fs.find('id = '+fid+'\n'); 
    if i<0: i=fs.find('id = '+fid)
    b=block(fs,i) or ''
    out.append(f'\n---\n\n## {n}. {name}'+(' [완료]' if suf in done else '')+f'  (`{fid}`)\n')
    d=tt(fid+'_desc')
    if d: out.append(f'**중점 설명:** {d}\n')
    pre=re.findall(r'focus = (TFRKPHN_cho_\w+)',re.search(r'prerequisite.*',b).group(0)) if 'prerequisite' in b else []
    if pre: out.append('**앞 중점:** '+', '.join(tt(p) or p for p in pre)+'\n')
    eff=[tt(k) for k in re.findall(r'custom_effect_tooltip = (\w+)',b)]
    eff=[e for e in eff if e]
    if eff: out.append('**효과:** '+' / '.join(eff)+'\n')
    for ev in dict.fromkeys(re.findall(r'country_event = \{ id = (tfrkphn\.\d+)',b)):
        t=tt(ev+'.t'); body=tt(ev+'.d')
        opts=[tt(ev+'.'+c) for c in 'abcefg' if tt(ev+'.'+c)]
        out.append(f'\n**사건 「{t}」** (`{ev}`)\n\n'+'\n'.join('> '+p if p else '>' for p in body.split('\n'))+'\n')
        if opts: out.append('\n선택지: '+' / '.join(f'"{o}"' for o in opts)+'\n')
open(R+'tools/그림요청/조원진_중점_내용.md','w',encoding='utf-8').write('\n'.join(out))
print(len(rem), sum(1 for o in out if o.startswith('\n**사건')))
