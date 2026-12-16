# [안내] 세계 뉴스와 시도지사 선거 사건 본문을 합니다체로 바꿔 덮어쓴다 (2026-12-16, 사용자 "세계뉴스는 합니다체로", "시도지사 선거도", "중간평가는 말고").
# 따옴표 안 대사는 그대로 둔다. 결과: localisation/korean/replace/z24_TFRKPHN_zzzstyle_l_korean.yml (가장 나중에 읽힘)
import re,glob,sys,os
W='/home/claude/work/'
sys.path.insert(0,W+'tools/woo_le26'); sys.path.insert(0,os.path.dirname(__file__))
import _loc,glob as _g
from conv import conv
_o=_g.glob
_g.glob=lambda p,**k:[f for f in _o(p,**k) if '_zzzstyle_' not in f]
L=_loc.load(); _g.glob=_o
FILES=['le26','le30','jo_local','woo_le26','seoul_elec','lee_by','byelec']
IDS={'tfrkphn.253','tfrkphn.326','tfrkphn.327','tfrkphn.6996','tfrkphn.7007','tfrkphn.313','tfrkphn.314','tfrkphn.315','tfrkphn.7659','tfrkphn.7787','tfrkphn.7768'}
keys=set()
def expand(k,d=0):
    if k not in L or d>4: return
    refs=re.findall(r'\$([\w.\-]+)\$',L[k])
    if refs:
        for r in refs: expand(r,d+1)
    else: keys.add(k)
for f in glob.glob(W+'events/*.txt'):
    fn=os.path.basename(f)
    inf=any(fn=='TFRKPHN_%s_events.txt'%x for x in FILES)
    s=open(f,encoding='utf-8-sig',errors='ignore').read()
    for m in re.finditer(r'\n(?:country|news)_event = \{\s*\n\s*id = (tfrkphn\.\d+)(.*?)(?=\n(?:country|news)_event = \{|\Z)',s,re.S):
        if not (inf or m.group(1) in IDS): continue
        head=m.group(2).split('option = {')[0]
        t=re.search(r'title = ([\w.\-]+)',head)
        if t and '중간평가' in L.get(t.group(1),''): continue
        for k in re.findall(r'(?:desc|text) = ([\w.\-]+)',head): expand(k)
for k in list(keys):
    if k.endswith('.news'): pass
# .news 키 (313~315 는 desc 대신 .news 를 쓴다)
for n in (313,314,315): expand('tfrkphn.%d.news'%n)
out=['﻿l_korean:\n # [안내] 세계 뉴스와 시도지사 선거 사건을 합니다체로. tools/style_hap/build.py 가 만든다.\n']
ch=0
for k in sorted(keys):
    v=L[k]; nv=conv(v)
    if nv!=v:
        ch+=1; out.append(' %s:0 "%s"\n'%(k,nv))
open(W+'localisation/korean/replace/zzzzzzzzzzzzzzzzzzzzzzzz_TFRKPHN_zzzstyle_l_korean.yml','w',encoding='utf-8',newline='\n').write(''.join(out))
print('키',len(keys),'바뀜',ch)
