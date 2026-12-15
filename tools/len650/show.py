import json,sys
sys.path.insert(0,'/home/claude/work/tools/woo_le26')
from _loc import load
L=load(); S=json.load(open('/tmp/scan2.json'))
for n in sys.argv[1:]:
    v=S[n];k=v['keys'][0][0]
    print('\n#####',n,k,v['t'],v['min'],v['f']);print(L[k].replace('\\n','\n'))
