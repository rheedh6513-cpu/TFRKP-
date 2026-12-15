import glob,re,os
W='/home/claude/work/'
def load():
    best={}
    for f in glob.glob(W+'localisation/korean/**/*.yml',recursive=True):
        if '_my_' in f or 'TFRKP_HN_l_korean' in f: continue
        b=os.path.basename(f); pr=(1 if '/replace/' in f else 0, len(b)-len(b.lstrip('z')))
        for m in re.finditer(r'^ ([A-Za-z0-9_.]+):\d* "(.*)"\s*$',open(f,encoding='utf-8-sig').read(),re.M):
            k=m.group(1)
            if k not in best or pr>best[k][0]: best[k]=(pr,m.group(2))
    return {k:v[1] for k,v in best.items()}
