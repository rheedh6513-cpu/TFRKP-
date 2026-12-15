# [안내] 민주당이 함께 무너지는 이유 (2026-12-15 사용자 "그래", "대만지원법과 패전이후 서로 무제한 거부권만 한다는 내용도추가").
# 7891 백쉰여섯 표: 대만지원법 표결 (참전 중점 b02_02 하루 뒤). 민주당 과반 국회에서 자유투표, 민주당 46명 찬성으로 통과 → 양쪽에서 비난.
# 7892 거부권의 국회: 패전 「후폭풍」 사건(7876) 15일 뒤. 대통령 재의 요구와 야당 무제한 토론만 되풀이.
# 7893 호남이 돌아섰다: 탄핵 가결 뒤 대선 흐름에서 40일 뒤 (7027 10일, 7032 25일 다음). 호남은 심상정, 수도권 30대는 안철수로.
# 실존 의원 이름 없음. 실존 인물(홍준표, 이재명, 심상정)은 입장과 행동만.
import re
W='/home/claude/work/'
BAN=['아니라','다만','그날 밤','나란히','서랍','간판','것이었다','뿐이었다','계엄','윤석열','—','–','「','」','×','·','…']
E=[]
E.append((7891,'백쉰여섯 표','전광판을 본다.','GFX_TFRKPHN_assembly_vote','''대만지원법 본회의 표결 날 아침, 민주당 의원총회는 세 시간 넘게 이어졌다. 국회 과반을 쥔 쪽은 민주당이었다. 여당 의석만으로는 법을 통과시킬 수 없었고, 법의 운명은 민주당 의원들의 손에 있었다.

당은 둘로 갈렸다. 지도부 일부와 국방위원회 소속 의원들은 동맹의 요청을 외면하면 한반도의 안보도 무너진다며 찬성을 주장했다. 초선과 강경파, 호남 지역구 의원 다수는 남의 전쟁에 젊은이들을 보낼 수 없다며 반대했다. 당론을 정하자는 안건은 표결에 부쳐지지도 못했다. 원내대표는 자유투표를 선언했다.

본회의장 전광판에 결과가 떴다. 찬성 백쉰여섯 표로 법이 통과됐다. 여당 의원 거의 모두와 민주당 의원 마흔여섯 명이 찬성 쪽에 있었다. 민주당 의원 대부분은 반대했고, 몇은 기권 버튼을 눌렀다.

다음 날 아침 신문들은 같은 표결을 서로 다르게 읽었다. 보수 신문은 민주당이 열하루를 끌다 마지못해 찬성했다고 썼다. 진보 신문은 제1야당이 참전에 표를 내줬다고 썼다. 반전 단체들은 찬성한 마흔여섯 명의 명단을 만들어 지역구마다 붙였다. 태극기 집회 무대 화면에는 반대한 의원들의 얼굴이 걸렸다.

그날 오후 민주당 대표실 앞에 두 무리가 동시에 몰려왔다. 한쪽은 왜 찬성했냐고 따졌고, 다른 쪽은 왜 막았냐고 따졌다. 이재명 대표는 의원 각자가 국익 앞에서 양심에 따라 판단했다는 입장문을 냈다. 입장문은 어느 쪽도 달래지 못했다.'''))
E.append((7892,'거부권의 국회','본회의장을 지켜본다.','GFX_TFRKPHN_assembly_vote','''대만지원법 표결 뒤로 국회는 법을 만드는 곳보다 법을 막는 곳이 됐다. 정부가 낸 전시 추가 예산안은 야당의 무제한 토론에 붙잡혔다. 민주당 의원들은 돌아가며 연단에 서서 열 시간, 스무 시간씩 말했다. 야당이 단독으로 통과시킨 법안이 정부로 넘어가면 홍준표 대통령은 재의를 요구해 돌려보냈다.

패전 뒤에도 그 일은 멈추지 않았다. 오히려 빨라졌다. 민주당은 전쟁 책임 진상 조사법과 전사자 유족 지원법을 밀어붙였고, 대통령은 둘 다 거부했다. 정부는 패전 수습 예산과 환율 안정 법안을 냈고, 야당은 무제한 토론으로 회기를 넘겼다. 거부권 행사 횟수는 역대 어느 정부보다 많아졌고, 무제한 토론 시간도 기록을 새로 썼다.

장바구니 물가가 뛰는 동안 본회의장 전광판은 같은 글자만 보여 주었다. 재의 요구, 부결, 토론 종결 동의 부결. 방송사들은 본회의 중계를 중간에 끊고 다른 프로그램을 내보냈다. 한 여론 조사에서 국회를 믿는다는 응답은 한 자리 숫자로 떨어졌다.

광장에서는 두 당을 한꺼번에 부르는 말이 생겼다. 거부당과 토론당이었다. 우리공화당 집회 무대에서 그 말은 구호가 됐고, 제3지대 정치인들의 연설에도 같은 말이 들어갔다. 유족 지원법이 거부된 날, 국회 앞 천막의 유족들은 두 당의 대표 누구도 만나 주지 않았다고 기자들에게 말했다.

홍준표 대통령은 그해 마지막 거부권을 발표하며 국회가 일을 하지 않으니 거부할 수밖에 없다고 말했다. 같은 시각 본회의장에서는 민주당 원내대표가 무제한 토론 스물한 시간째 연단을 지키고 있었다.'''))
E.append((7893,'호남이 돌아섰다','유세 일정을 늘린다.','GFX_TFRKPHN_ph_7027','''광주 충장로의 유세장에 모인 사람은 예상의 절반이었다. 이재명 후보가 호남에서 연 첫 유세였다. 민주당 후보가 광주에서 이렇게 한산한 유세를 연 것은 오랫동안 없던 일이었다. 연단 앞쪽 자리를 채운 사람들 상당수는 당원 명찰을 달고 있었다.

여론 조사에서 호남의 민주당 후보 지지율은 사십 퍼센트대로 내려와 있었다. 떠난 표의 대부분은 심상정 후보에게 갔다. 사람들은 대만지원법 표결 때 찬성한 지역구 의원들의 이름을 잊지 않았다. 신문에 호남 출신 전사자의 이름이 실릴 때마다 그 명단이 단체 대화방에서 다시 돌았다.

심상정 후보는 같은 주 목포와 순천을 돌았다. 그는 반전을 처음부터 말한 사람이 누구였는지 기억해 달라고 했다. 노동 조합의 오래된 깃발 옆에 처음 보는 대학생과 시장 상인들이 섰다. 광주의 한 시민 단체는 심상정 지지를 선언했다.

수도권에서도 비슷한 일이 벌어졌다. 민주당을 찍던 삼십 대 직장인들이 안철수 쪽으로 옮겨 갔다. 거부권과 무제한 토론만 되풀이하던 국회를 끝내자는 말이 안철수 유세장의 첫 구호였다. 민주당 선거 대책 본부의 내부 보고서는 두 자리 득표율을 지키는 것을 목표로 적었다.

이재명 후보는 광주 유세를 마치고 연단에서 내려와 시장 골목을 걸었다. 몇은 그와 악수했고 몇은 고개를 돌렸다. 그는 그날 저녁 캠프 회의에서 남은 호남 일정을 두 배로 늘리라고 지시했다.'''))
for i,t,a,pic,d in E:
    for b in BAN: assert b not in d+t+a,(i,b)
    n=len(d.replace('\n','')); assert n>=630,(i,n); print(i,n)
ev='# [안내] 민주당이 함께 무너지는 이유 (2026-12-15). tools/dpk_fall/build.py 가 만든다.\nadd_namespace = tfrkphn\n'
eff={7891:'\t\tadd_political_power = 20\n',7892:'\t\tadd_stability = -0.02\n\t\tadd_political_power = -15\n',7893:'\t\tadd_political_power = 10\n'}
for i,t,a,pic,d in E:
    ev+='country_event = {\n\tid = tfrkphn.%d\n\ttitle = tfrkphn.%d.t\n\tdesc = tfrkphn.%d.d\n\tpicture = %s\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = {\n\t\tname = tfrkphn.%d.a\n%s\t}\n}\n'%(i,i,i,pic,i,eff[i])
open(W+'events/TFRKPHN_dpk_fall_events.txt','w',encoding='utf-8',newline='\n').write(ev)
L='l_korean:\n # [안내] 민주당이 함께 무너지는 이유 (tools/dpk_fall)\n'
for i,t,a,pic,d in E:
    L+=' tfrkphn.%d.t:0 "%s"\n tfrkphn.%d.d:0 "%s"\n tfrkphn.%d.a:0 "%s"\n'%(i,t,i,d.replace('"','\\"').replace('\n','\\n'),i,a)
open(W+'localisation/korean/TFRKPHN_dpk_fall_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write(L)
def edit(p,f):
    raw=open(p,'rb').read(); bom=raw[:3]==b'\xef\xbb\xbf'; s=raw.decode('utf-8-sig'); s2=f(s)
    if s2!=s: open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+s2.encode())
def hong(s):
    if 'tfrkphn.7891' in s: return s
    m=re.search(r'\n\tfocus\s*=\s*\{\s*\n\s*id\s*=\s*TFRKPHN_hong_b02_02\s',s); j=s.index('completion_reward = {',m.end()); k=j+len('completion_reward = {')
    return s[:k]+'\n\t\t\thidden_effect = { country_event = { id = tfrkphn.7891 days = 1 } }\t# 대만지원법 표결 (tools/dpk_fall)'+s[k:]
edit(W+'common/national_focus/TFRKPHN_hong_focus.txt',hong)
def fall(s):
    a='\t\tname = tfrkphn.7876.a\n'
    if 'tfrkphn.7892' in s: return s
    assert s.count(a)==1
    return s.replace(a,a+'\t\thidden_effect = { country_event = { id = tfrkphn.7892 days = 15 } }\t# 거부권의 국회 (tools/dpk_fall)\n')
edit(W+'events/TFRKPHN_hong_fall_events.txt',fall)
edit(W+'tools/hong_fall/build.py',lambda s: s if '7892' in s else s.replace("ev+='country_event = {\\n\\tid = tfrkphn.%d\\n\\ttitle = tfrkphn.%d.t\\n\\tdesc = tfrkphn.%d.d\\n\\tpicture = %s\\n\\tis_triggered_only = yes\\n\\toption = {\\n\\t\\tname = tfrkphn.%d.a\\n\\t}\\n}\\n'%(i,i,i,pics[i],i)",
  "ev+='country_event = {\\n\\tid = tfrkphn.%d\\n\\ttitle = tfrkphn.%d.t\\n\\tdesc = tfrkphn.%d.d\\n\\tpicture = %s\\n\\tis_triggered_only = yes\\n\\toption = {\\n\\t\\tname = tfrkphn.%d.a\\n%s\\t}\\n}\\n'%(i,i,i,pics[i],i,('\\t\\thidden_effect = { country_event = { id = tfrkphn.7892 days = 15 } }\\t# 거부권의 국회 (tools/dpk_fall)\\n' if i==7876 else ''))"))
def imp(s):
    if 'tfrkphn.7893' in s: return s
    a='country_event = { id = tfrkphn.7032 days = 25 }'
    assert s.count(a)==1
    return s.replace(a,a+' country_event = { id = tfrkphn.7893 days = 40 }\t# 호남이 돌아섰다 (tools/dpk_fall)',1)
edit(W+'events/TFRKPHN_impeach_events.txt',imp)
print('ok')
