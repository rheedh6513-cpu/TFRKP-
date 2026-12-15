# [안내] 민주당 해산의 계기와 뒷이야기 (2026-12-15 사용자 "1번은"). 실존 정치인에게 지어낸 범죄를 씌우지 않는다: 명단의 의원은 이름 없이, 혐의는 정부의 주장으로만 쓰고 뒤에 근거가 무너진다.
# 7888 대사관 명함 (유출된 명단) → 7일 → 7889 두 번째 청구서 (황교안 법무부) → 7일 → 7131 민주당 해산 (원래 사건).
#   부르는 곳 둘: 청년 애국단 사건 7073 의 선택지(원래 7131 15일 뒤), 숨은 사건 7059(원래 7131 바로).
# 7890 명단의 출처: 우원식 정부 「진실 위원회」(woo_05) 30일 뒤, 민주당이 해산된 판에서만.
# 사실: 2014년 12월 헌재 8대 1 통합진보당 해산, 해산 때 의원 다섯 명 의원직 상실, 청구와 변론 황교안 법무부 장관. 헌법 제8조 4항.
import re
W='/home/claude/work/'
BAN=['아니라','다만','그날 밤','나란히','서랍','간판','것이었다','뿐이었다','계엄','윤석열','—','–','「','」','×','·','…']
E=[]
E.append((7888,'대사관 명함','법무부에 검토를 지시한다.','GFX_TFRKPHN_cho_dpk_case','''청년 애국단의 완장이 광장 밖으로 나가기 시작한 무렵, 한 보수 유튜브 채널이 문서 한 장을 화면에 띄웠다. 국가정보원 내부 보고서라고 했다. 제목은 전시 중국 측 접촉 정치인 현황이었고, 그 아래에 민주당 의원 열일곱 명의 이름이 적혀 있었다. 채널은 이름을 가리지 않았다.

국정원은 문서의 진위를 확인해 줄 수 없다고 했다. 부인하지도 않았다. 이튿날 아침 대통령실 대변인은 사실이라면 중대한 일이라고 말했다. 그 한 문장으로 문서는 사실처럼 굴러다니기 시작했다.

명단에 오른 의원들은 해명에 나섰다. 대부분 전쟁 중 국회에서 열린 휴전 촉구 토론회에 참석한 사람들이었다. 토론회에는 여러 나라 대사관 직원들이 방청하러 왔고, 의원들은 그들과 명함을 주고받았다. 한 의원은 기자회견에서 그날 받은 명함 스무 장을 책상에 펼쳐 놓았다. 그 가운데 중국 대사관 직원의 명함은 한 장이었다.

해명은 퍼지지 않았다. 광화문 집회의 무대 화면에는 열일곱 명의 얼굴이 걸렸고, 청년 애국단은 그 의원들의 지역구 사무실 앞에 노란 천을 묶었다. 민주당은 명단을 유출한 사람을 수사해 달라고 고발장을 냈다. 검찰은 사건을 공안부에 배당하고 명단의 내용부터 들여다보겠다고 밝혔다.

조원진은 그 주 국무회의에서 법무부 장관에게 이 일을 정당 차원에서 살펴보라고 지시했다. 황교안 장관은 회의가 끝나자 법무부 간부들을 장관실로 불렀다.'''))
E.append((7889,'두 번째 청구서','청구서에 서명한다.','GFX_TFRKPHN_imp_doc','''법무부 장관실 탁자 위에 2014년의 결정문이 놓였다. 그해 12월 헌법재판소는 재판관 여덟 대 한의 의견으로 통합진보당 해산을 결정했다. 그때 청구서를 쓰고 직접 변론에 나선 사람이 황교안 당시 장관이었다. 그는 간부들에게 그때의 논리를 다시 세우라고 지시했다. 정당의 목적이나 활동이 민주적 기본 질서에 어긋나면 해산할 수 있다는 헌법 제8조 4항이었다.

간부 몇은 조심스럽게 반대했다. 통합진보당은 의원 다섯 명의 작은 당이었고, 지도부 일부가 형사 재판을 받고 있었다. 이번에는 의원 백 명이 넘는 제1야당이었고, 근거는 출처를 밝히지 못한 문서와 토론회 명함이었다. 한 국장은 이 청구가 받아들여지면 다음 정부도 같은 칼을 꺼낼 것이라고 말했다. 그는 다음 주 지방으로 발령이 났다.

헌법학자 이백여 명이 반대 성명을 냈다. 성명은 패전의 책임은 선거로 묻는 것이라고 썼다. 국민의힘에 남은 의원들은 대개 입을 닫았다. 몇은 사석에서 다음은 우리 차례일 수 있다고 털어놓았다. 민주당 지도부는 당사 앞에서 무기한 농성에 들어갔다.

청구서는 석 달 만에 완성됐다. 패전의 책임과 전시의 대외 접촉, 유출된 명단이 한 묶음으로 엮였다. 두꺼운 서류철의 첫 장에는 국가의 존립을 위협했다는 문장이 적혔다.

황교안은 청구서 맨 끝에 서명했다. 그는 서명에 쓴 펜을 서류철 위에 얹어 국무회의 안건으로 올려 보냈다.'''))
E.append((7890,'명단의 출처','보고서를 공개한다.','GFX_TFRKPHN_imp_doc','''진실 위원회의 조사관들은 국가정보원 문서고에서 그 명단의 원본을 찾지 못했다. 전시 중국 측 접촉 정치인 현황이라는 제목의 보고서는 국정원 어느 부서의 결재 기록에도 없었다. 대신 그들은 국회 의원회관의 토론회 방명록 사본을 찾아냈다. 휴전 촉구 토론회 날의 방명록이었다.

방명록에 이름을 적은 민주당 의원은 스물두 명이었다. 유출된 명단의 열일곱 명은 모두 그 가운데 있었다. 빠진 다섯 명은 토론회 도중에 자리를 뜬 사람들이었다. 누군가 방명록을 옮겨 적고 제목만 바꿔 붙였다는 뜻이었다.

문서를 처음 채널에 넘긴 사람도 드러났다. 조원진 정부 시절 대통령실 정무 라인의 행정관이었다. 그는 위원회 조사에서 위에서 받은 파일을 전달했을 뿐이라고 진술했다. 파일을 만든 사람이 누구인지는 끝내 밝히지 않았다. 검찰은 공무상 비밀 누설과 명예 훼손 혐의로 수사에 들어갔다.

해산된 민주당은 돌아오지 않았다. 헌법재판소의 결정을 되돌릴 길은 좁았고, 옛 민주당 사람들은 이미 무소속으로 국회에 들어와 있었다. 명단에 올랐던 의원 가운데 세 명은 보궐선거에서 다시 당선됐고, 한 명은 그 사이 정계를 떠났다.

우원식 대통령은 조사 보고서를 원문 그대로 공개하라고 지시했다. 그는 명단에 올랐던 열일곱 명에게 국가를 대신해 사과하는 편지를 보냈고, 정당 해산 요건을 헌법에 더 엄격하게 적는 안을 개헌 논의에 올렸다.'''))
for i,t,a,pic,d in E:
    for b in BAN: assert b not in d+t+a,(i,b)
    n=len(d.replace('\n','')); assert n>=630,(i,n); print(i,n)
nxt={7888:'\t\thidden_effect = { country_event = { id = tfrkphn.7889 days = 7 } }\n',7889:'\t\thidden_effect = { country_event = { id = tfrkphn.7131 days = 7 } }\n',7890:''}
eff={7888:'\t\tadd_political_power = 20\n\t\tadd_stability = -0.02\n',7889:'\t\tadd_stability = -0.03\n',7890:'\t\tadd_stability = 0.03\n\t\tadd_political_power = 25\n'}
trg={7888:'',7889:'',7890:'\ttrigger = { has_country_flag = TFRKPHN_dpk_dissolved }\n'}
ev='# [안내] 민주당 해산의 계기와 뒷이야기 (2026-12-15). tools/dpk_case/build.py 가 만든다.\nadd_namespace = tfrkphn\n'
for i,t,a,pic,d in E:
    ev+='country_event = {\n\tid = tfrkphn.%d\n\ttitle = tfrkphn.%d.t\n\tdesc = tfrkphn.%d.d\n\tpicture = %s\n\tis_triggered_only = yes\n\tfire_only_once = yes\n%s\toption = {\n\t\tname = tfrkphn.%d.a\n%s%s\t}\n}\n'%(i,i,i,pic,trg[i],i,eff[i],nxt[i])
open(W+'events/TFRKPHN_dpk_case_events.txt','w',encoding='utf-8',newline='\n').write(ev)
L='l_korean:\n # [안내] 민주당 해산의 계기와 뒷이야기 (tools/dpk_case)\n'
for i,t,a,pic,d in E:
    L+=' tfrkphn.%d.t:0 "%s"\n tfrkphn.%d.d:0 "%s"\n tfrkphn.%d.a:0 "%s"\n'%(i,t,i,d.replace('"','\\"').replace('\n','\\n'),i,a)
open(W+'localisation/korean/TFRKPHN_dpk_case_l_korean.yml','w',encoding='utf-8-sig',newline='\n').write(L)
def edit(p,f):
    raw=open(p,'rb').read(); bom=raw[:3]==b'\xef\xbb\xbf'; s=raw.decode('utf-8-sig'); s2=f(s)
    if s2!=s: open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+s2.encode())
def cho(s):
    s=s.replace('\t\tcountry_event = { id = tfrkphn.7131 days = 15 }','\t\tcountry_event = { id = tfrkphn.7888 days = 5 }\t# 해산 계기 사건부터 (tools/dpk_case, 원래 7131 15일 뒤)')
    s=re.sub(r'(set_country_flag = TFRKPHN_dpk_case\s*\n\s*)country_event = tfrkphn\.7131\b',r'\1country_event = tfrkphn.7888\t# 해산 계기 사건부터 (tools/dpk_case)',s)
    return s
edit(W+'events/TFRKPHN_cho_events.txt',cho)
def woo(s):
    if 'tfrkphn.7890' in s: return s
    a='\t\t\tcountry_event = tfrkphn.7047\n'
    if a not in s: a=a.replace('\n','\r\n')
    assert s.count(a)==1
    nl='\r\n' if a.endswith('\r\n') else '\n'
    return s.replace(a,a+'\t\t\tif = { limit = { has_country_flag = TFRKPHN_dpk_dissolved } hidden_effect = { country_event = { id = tfrkphn.7890 days = 30 } } }\t# 명단의 출처 (tools/dpk_case)'+nl)
edit(W+'common/national_focus/TFRKPHN_woo_focus.txt',woo)
s=open(W+'events/TFRKPHN_cho_events.txt',encoding='utf-8-sig').read()
assert 'tfrkphn.7131' not in re.sub(r'#[^\n]*','',s).replace('id = tfrkphn.7131','').replace('title = tfrkphn.7131','').replace('desc = tfrkphn.7131','').replace('name = tfrkphn.7131',''), '7131 직접 부르는 곳이 남음'
print('ok')
