# [안내] 「우리공화당의 승리」(7031)에 최종 득표율을 넣는다 (2026-12-15 사용자 "1번하고"). 4파전 이상으로 갈린 표에서 30%대로 이긴 그림.
# 두 차례 집단 탈당 뒤라 "원외 정당이던"을 "얼마 전까지 원외 정당이던"으로. z24 y 파일로 덮는다.
import re,glob,os
W='/home/claude/work/'
BAN=['아니라','다만','그날 밤','나란히','서랍','간판','것이었다','뿐이었다','—','–','「','」','×','·','…']
keys={}
fs=sorted(glob.glob(W+'localisation/korean/**/*.yml',recursive=True),key=lambda f:(f.split('/')[-1].count('z'),f.split('/')[-1]))
for f in fs:
    n=f.split('/')[-1]
    if 'TFRKP_HN_l_korean' in n or '_my_' in n or '_yvote_' in n: continue
    for m in re.finditer(r'^\s*([\w.\-]+):\d*\s*"(.*)"\s*$',open(f,encoding='utf-8-sig').read(),re.M): keys[m.group(1)]=m.group(2)
v=keys['tfrkphn.7031.d']
ADD='최종 득표율은 조원진 33.8퍼센트, 안철수 27.6퍼센트, 심상정 19.4퍼센트, 이재명 10.1퍼센트, 장동혁 7.2퍼센트였다. 투표율은 78퍼센트였다. 조원진은 대구와 경북에서 60퍼센트를 넘겼고 부산과 경남에서도 40퍼센트대로 1위를 했다. 개표 방송은 안철수와 심상정의 표를 더한 47퍼센트를 따로 자막으로 띄웠다.'
for b in BAN: assert b not in ADD,b
a='조원진 후보의 당선 확실 보도가 나왔다.\\n\\n'
assert a in v
v=v.replace(a,a+ADD+'\\n\\n',1)
v=v.replace('원외 정당이던 우리공화당에서','얼마 전까지 원외 정당이던 우리공화당에서',1)
pre=[f for f in os.listdir(W+'localisation/korean/replace') if f.endswith('_TFRKPHN_ucho_l_korean.yml')][0].split('_TFRKPHN')[0]
open(W+'localisation/korean/replace/%s_TFRKPHN_yvote_l_korean.yml'%pre,'w',encoding='utf-8-sig',newline='\n').write('l_korean:\n # [안내] 21대 대선 득표율 (tools/ge21_votes). xcho보다 뒤(y).\n tfrkphn.7031.d:0 "%s"\n'%v)
print(len(v.replace('\\n','')))
