import re,glob,os
from common import *
def news_ids():
    s=set()
    for f in glob.glob(R+'events/*.txt'):
        t=open(f,encoding='utf-8',errors='ignore').read()
        for m in re.finditer(r'news_event\s*=\s*\{(.*?)\n\}',t,re.S):
            mm=re.search(r'\bid\s*=\s*(tfrkphn\.\d+)',m.group(1))
            if mm: s.add(mm.group(1))
    return s
EXTRA={7176,7334,7335,7462,7463,7464,7465}
SKIP={7311}
def strip_q(v): return re.sub(r'\\"(.*?)\\"','',v)
def hamni(v):
    s=[x for x in re.split(r'(?<=[.!?])\s+|\\n',strip_q(v)) if len(x.strip())>5]
    if not s: return 0
    return sum(x.strip().endswith(('니다.','니다','니까?')) for x in s)/len(s)
def select(D,SRC,FIRST,HF):
    nw=news_ids()
    endh=L+'replace/zzzzzzzzz_TFRKPHN_end_hamnida_l_korean.yml'
    out=[]
    for k,v in D.items():
        m=re.match(r'^tfrkphn\.(\d+)\.d$',k)
        if not m: continue
        n=int(m.group(1)); e='tfrkphn.%d'%n
        if e in nw or n in SKIP: continue
        if not (n<7100 or n in EXTRA): continue
        srcs={os.path.basename(SRC[k]),os.path.basename(FIRST[k])}
        if any('end' in s for s in srcs): continue
        if k in open(endh,encoding='utf-8-sig').read(): continue
        if protected(k,D,SRC,HF): continue
        full=re.sub(r'\$([^$\s]+)\$',lambda mm:D.get(mm.group(1),''),v)
        if hamni(full)>0.5: out.append(k)
    return out
