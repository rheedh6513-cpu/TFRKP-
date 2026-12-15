# [안내] 실제로 화면에 뜨는 글 길이 재기 (2026-12-16). 사건의 desc 키를 따라가 $키$ 를 풀어서 잰다.
import glob,re,json,sys
W='/home/claude/work/'
sys.path.insert(0,W+'tools/woo_le26')
from _loc import load
L=load()
def res(v,d=0):
    if d>4: return v
    return re.sub(r'\$([\w.\-]+)\$',lambda m:res(L.get(m.group(1),''),d+1) if m.group(1) in L else m.group(0),v)
def clean(v): return re.sub(r'\[[^\]]*\]|£\w+|§.|\\n','',res(v))
HUMAN={7115,7118,7163,7259,7119,7312,7313,7337,7338,7339,7360,7371,7374,7394,7218,7440,7582,292,7262,7830}
out={}
for f in glob.glob(W+'events/*.txt'):
    s=open(f,encoding='utf-8-sig',errors='ignore').read()
    for m in re.finditer(r'\n(?:country|news)_event = \{\s*\n\s*id = tfrkphn\.(\d+)(.*?)(?=\n(?:country|news)_event = \{|\Z)',s,re.S):
        n=int(m.group(1)); b=m.group(2)
        if n in HUMAN: continue
        ks=re.findall(r'desc = (?:\{[^{}]*?text = )?([\w.\-]+)',b)
        ks=[k for k in ks if k in L]
        if not ks: continue
        lens=[(k,len(clean(L[k]))) for k in ks]
        t=re.search(r'title = ([\w.\-]+)',b)
        out[n]={'f':f.split('/')[-1],'keys':lens,'t':L.get(t.group(1),'') if t else '','min':min(x[1] for x in lens),'trig':'is_triggered_only' in b}
json.dump(out,open('/tmp/scan2.json','w'),ensure_ascii=False)
import statistics
print(len(out),'평균(첫 키)',round(statistics.mean(v['keys'][0][1] for v in out.values())))
