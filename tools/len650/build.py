# [안내] (한 편 630자 이상이면 평균이 650 남짓이 된다) tools/len650/b[0-9]*.py 의 T 를 모아 z24 'w' 파일로 쓴다 (vcoup보다 뒤에 읽힘). 기준 검사를 함께 한다.
import glob,os,re,importlib.util
W='/home/claude/work/'
BAN=['아니라','다만','그날 밤','나란히','서랍','간판','것이었다','뿐이었다','계엄','윤석열','—','–','「','」','×','·','…']
HUMAN={7115,7118,7163,7259,7119,7312,7313,7337,7338,7339,7360,7371,7374,7394,7218,7440,7582,292,7262,7830}
T={}
for f in sorted(glob.glob(W+'tools/len650/b[0-9]*.py')):
    sp=importlib.util.spec_from_file_location('m',f); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); T.update(m.T)
bad=0
PART={'tfrkphn.6788.d','tfrkphn.6888.d'}   # 합친 글의 한 쪽이라 혼자서는 짧아도 된다
for k,v in T.items():
    assert not re.findall(r'\d+',k) or int(re.findall(r'\d+',k)[0]) not in HUMAN,k
    for b in BAN:
        if b in v: print('금지',k,b); bad+=1
    n=len(v.replace('\n',''))
    if k.endswith(('.d','.desc')) and n<630 and k not in PART: print('짧음',k,n); bad+=1
assert not bad
pre=[f for f in os.listdir(W+'localisation/korean/replace') if f.endswith('_TFRKPHN_ucho_l_korean.yml')][0].split('_TFRKPHN')[0]
out='l_korean:\n # [안내] 사건 본문 650자 늘리기 (tools/len650). vcoup보다 뒤(w)에 읽혀 이긴다.\n'+''.join(' %s:0 "%s"\n'%(k,v.replace('"','\\"').replace('\n','\\n')) for k,v in T.items())
open(W+'localisation/korean/replace/%s_TFRKPHN_wlen_l_korean.yml'%pre,'w',encoding='utf-8-sig',newline='\n').write(out)
print('키',len(T))
