# [안내] 7141 「같은 쪽에 선 표」에 보수 정치인들이 돕는 문단을 넣는다 (사용자 2026-12-09 14시 27분 "글을 유승민같은 정치인들도 도와준다고 추가해").
# 본문 원본은 replace/zzzzzzz_TFRKPHN_gemini_l_korean.yml. 그 둘째 문단 앞에 한 문단을 넣어 더 높은 z 파일로 덮는다.
import os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
SRC = R + 'localisation/korean/replace/zzzzzzz_TFRKPHN_gemini_l_korean.yml'
OUT = 'localisation/korean/replace/zzzzzzzzzzzzzzzz_TFRKPHN_nx_fix_l_korean.yml'
ADD = ('보수 쪽에서도 손을 보탰다. 헌정회복연대에 몸을 싣지 않은 유승민 같은 보수 정치인들이 신민당 유세차에 함께 올랐다. '
       '그들은 단일 후보의 이름 옆에 자기 얼굴을 걸고 영남의 시장과 공단을 돌았다. 패전과 포격을 지나온 뒤로는 보수와 진보보다 헌법의 편이냐 아니냐가 먼저라는 것이 그들의 말이었다. '
       '지역 신문들은 보수 표가 처음으로 같은 쪽에 섰다고 썼다.')
s = open(SRC, encoding='utf-8-sig').read()
d = re.search(r'^ tfrkphn\.7141\.d:0 "(.*)"\s*$', s, re.M).group(1)
paras = d.split('\\n\\n')
assert paras[1].startswith('헌정회복연대의 권영세가'), paras[1][:20]
paras.insert(1, ADD)
open(R + OUT, 'w', encoding='utf-8-sig', newline='\n').write(
    'l_korean:\n # [안내] tools/sk_pics/nx_text.py 가 만든다. 7141 본문에 보수 정치인들이 돕는 문단을 넣은 것.\n'
    f' tfrkphn.7141.d:0 "{"\\n\\n".join(paras)}"\n')
print('ok')
