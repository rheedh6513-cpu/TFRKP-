# [안내] 사건 본문 길이를 재고, 650자 아래의 글을 짧은 순서로 뽑는다 (2026-12-15 "한편 길이 평균값을 650정도로").
import glob,re,json,statistics,sys
W='/home/claude/work/'
HUMAN={7115,7118,7163,7259,7119,7312,7313,7337,7338,7339,7360,7371,7374,7394,7218,7440,7582,292,7262,7830}
keys={};src={}
fs=sorted(glob.glob(W+'localisation/korean/**/*.yml',recursive=True),key=lambda f:(f.split('/')[-1].count('z'),f.split('/')[-1]))
for f in fs:
    n=f.split('/')[-1]
    if 'TFRKP_HN_l_korean' in n or '_my_' in n: continue
    for m in re.finditer(r'^\s*([\w.\-]+):\d*\s*"(.*)"\s*$',open(f,encoding='utf-8-sig').read(),re.M):
        keys[m.group(1)]=m.group(2);src[m.group(1)]=n
# 늘리지 않는 글: 서울런 문제(6900~6999), 도장 놀이, 공사 중 안내, 참모총장 이름 (기능 글)
EXCL=set(range(6900,7000))|{571,7544,421,422,7379,140,204}	# 7379 시험 사건, 140 짤 사건, 204 는 804(합친 글)로 대신 뜬다
ev={k:v for k,v in keys.items() if re.match(r'tfrkphn\.\d+\.(d|desc)$',k) and int(k.split('.')[1]) not in HUMAN|EXCL}
import os
DONE=set()
for f in glob.glob(W+'tools/len650/b[0-9]*.py'): DONE|=set(re.findall(r"^T\['(tfrkphn\.\d+\.d\w*)'\]",open(f,encoding='utf-8').read(),re.M))
L=[len(v.replace('\\n','')) for v in ev.values()]
print(len(L),'평균',round(statistics.mean(L)))
todo=sorted([k for k,v in ev.items() if len(v.replace('\\n',''))<630 and k not in DONE],key=lambda k:len(ev[k].replace('\\n','')))
json.dump({'todo':todo,'text':{k:ev[k] for k in todo},'src':{k:src[k] for k in todo},'title':{k:keys.get(k.rsplit('.',1)[0]+'.t',keys.get(k.rsplit('.',1)[0]+'.title','')) for k in todo}},open('/tmp/len650.json','w'),ensure_ascii=False)
if len(sys.argv)>2:
    a,b=int(sys.argv[1]),int(sys.argv[2])
    for k in todo[a:b]: print('\n#####',k,'|',json.load(open('/tmp/len650.json'))['title'][k],'|',len(ev[k].replace('\\n','')),src[k]); print(ev[k].replace('\\n','\n'))
