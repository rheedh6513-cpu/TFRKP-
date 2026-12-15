# [안내] 조원진 파면 뒤 권한대행을 홍문종으로 맞춘다 (2026-12-15 사용자 "1,2부터해봐" 가운데 1).
# 「물러선 대통령」(7042)에서 직무 정지와 함께 홍문종 총리가 권한대행을 맡는데, 「파면」(7043)이 이인제를 다시 데려오고 글도 이인제라고 했다.
# 7043: 이인제 지도자 넣기와 보수 정당 집권을 빼고 홍문종을 지킨다. 글 셋(7043.d, 7044.d, 파면 툴팁)은 z24 x 파일로 덮는다.
import re,glob,os
W='/home/claude/work/'
# 사건 코드
p=W+'events/TFRKPHN_impeach_events.txt'; raw=open(p,'rb').read(); bom=raw[:3]==b'\xef\xbb\xbf'; s=raw.decode('utf-8-sig')
import re as _r; i=_r.search(r'\n\tid = tfrkphn\.7043\s*\n',s).start(); j=s.index('\n}',i); blk=s[i:j]
nb=blk
nb=nb.replace('set_politics = { ruling_party = conservative elections_allowed = yes }','set_politics = { ruling_party = authoritarian_democrat elections_allowed = yes }\t# 홍문종(우리공화당) 권한대행 그대로 (tools/acting_hmj)')
nb=re.sub(r'\n(\s*)TFRKPHN_lead_lee_in_je = yes\t# acting_lee\.py',r'\n\1TFRKPHN_lead_hmj_char = yes\t# 권한대행은 직무 정지 때의 홍문종 그대로 (tools/acting_hmj, 원래 이인제)',nb)
if nb!=blk:
    s=s[:i]+nb+s[j:]; open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+s.encode())
assert 'TFRKPHN_lead_lee_in_je = yes' not in s[i:s.index('\n}',i)] and 'TFRKPHN_lead_hmj_char' in s[i:s.index('\n}',i)]
# 글: 지금 이기는 값을 읽어 고친다
keys={}
fs=sorted(glob.glob(W+'localisation/korean/**/*.yml',recursive=True),key=lambda f:(f.split('/')[-1].count('z'),f.split('/')[-1]))
for f in fs:
    n=f.split('/')[-1]
    if 'TFRKP_HN_l_korean' in n or '_my_' in n or '_xcho_' in n: continue
    for m in re.finditer(r'^\s*([\w.\-]+):\d*\s*"(.*)"\s*$',open(f,encoding='utf-8-sig').read(),re.M): keys[m.group(1)]=m.group(2)
R={'tfrkphn.7043.d':[('이인제 국무총리가 한 해 사이에 두 번째로 다시 대통령 권한대행을 맡았다.','직무 정지 때부터 권한대행을 맡아 온 홍문종 국무총리가 그대로 권한대행을 이어 갔다. 우리공화당 공동대표 출신인 그는 선고 직후 승복하겠다는 짧은 담화를 냈다.')],
   'tfrkphn.7044.d':[('권한대행을 맡아 온 이인제 국무총리는 당선인에게 축하 전화를 걸었다.','권한대행 홍문종 국무총리는 축하 전화를 걸지 않았다. 국무총리실은 인수인계는 법대로 하겠다는 두 줄짜리 입장만 냈고, 우리공화당 당사 앞에서는 선거 무효를 외치는 집회가 밤늦게까지 이어졌다.')],
   'tfrkphn.7051.d':[('국회에는 일곱 개의 정당이 자리를 얻었습니다.','국회에는 네 개의 정당과 민주계 무소속 모임, 무소속 의원들이 자리를 얻었습니다.')],
   'TFRKPHN_cho_removed_tt':[('§Y이인제 국무총리§!가 다시 권한대행을 맡고','§Y홍문종 국무총리§!가 권한대행을 이어 맡고')]}
out='l_korean:\n # [안내] 조원진 파면 뒤 권한대행 홍문종 (tools/acting_hmj). wlen보다 뒤(x)에 읽혀 이긴다.\n'
for k,reps in R.items():
    v=keys[k]
    for a,b in reps: assert a in v,(k,a); v=v.replace(a,b)
    out+=' %s:0 "%s"\n'%(k,v)
pre=[f for f in os.listdir(W+'localisation/korean/replace') if f.endswith('_TFRKPHN_ucho_l_korean.yml')][0].split('_TFRKPHN')[0]
open(W+'localisation/korean/replace/%s_TFRKPHN_xcho_l_korean.yml'%pre,'w',encoding='utf-8-sig',newline='\n').write(out)
print('ok')
