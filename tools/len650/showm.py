import json,sys,re
sys.path.insert(0,'/home/claude/work/tools/woo_le26')
from _loc import load
L=load(); S=json.load(open('/tmp/scan2.json'))
for n in sys.argv[1:]:
    v=S[n];k=v['keys'][0][0];raw=L[k]
    print('\n#####',n,k,v['t'],v['min'],'=>',raw[:80])
    for r in re.findall(r'\$([\w.\-]+)\$',raw) or [k]:
        print('--',r);print(L.get(r,'').replace('\\n','\n'))
