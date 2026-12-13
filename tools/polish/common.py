import re,glob,os,json
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'
L=R+'localisation/korean/'
OUT=L+'replace/zzzzzzzzzzzzzzzzzzzz_TFRKPHN_polish_l_korean.yml'
def files():
    fs=glob.glob(L+'**/*.yml',recursive=True)
    return sorted(fs,key=lambda f:((len(re.match(r'z*',os.path.basename(f)).group(0)) if '/replace/' in f else -1),os.path.basename(f)))
HUMAN_HDR=re.compile(r'사람이 씀|사용자가 쓴|사용자 글|사용자 원안|사용자가 직접')
HUMAN_IDS={7115,7118,7163,7259,7119,7312,7313,7337,7338,7339,7360,7371,7374,7394,7218,7440,7582,292,7262,7830}
def load():
    D={};SRC={};FIRST={};HF=set()
    for f in files():
        if f==OUT: continue
        b=os.path.basename(f)
        if b.startswith('TFRKP_HN_l_korean') or b.startswith('zzz_user'): pass
        lines=open(f,encoding='utf-8-sig',errors='ignore').read().split('\n')
        if any(HUMAN_HDR.search(x) for x in lines[:4] if x.strip().startswith('#')) or b in ('TFRKP_HN_l_korean.yml','zzz_user_l_korean.yml'):
            HF.add(f)
        for line in lines:
            m=re.match(r'\s*([^\s:#]+):\d*\s*"(.*)"\s*$',line)
            if m:
                k=m.group(1);D[k]=m.group(2);SRC[k]=f;FIRST.setdefault(k,f)
    return D,SRC,FIRST,HF
def protected(k,D,SRC,HF,seen=None):
    m=re.match(r'tfrkphn\.(\d+)\.',k)
    if m and int(m.group(1)) in HUMAN_IDS: return True
    if SRC.get(k) in HF: return True
    seen=seen or set()
    for r in re.findall(r'\$([^$\s]+)\$',D.get(k,'')):
        if r in D and r not in seen:
            seen.add(r)
            if protected(r,D,SRC,HF,seen): return True
    return False
