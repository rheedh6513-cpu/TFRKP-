# 가짜 칸 방중(중점 10, 700일)을 끝까지 찍으면 나오는 숨은 사건 7516 「막걸리 빚는 법」 (사용자 2026-12-05 22시 54분
# "저 가짜중점 찍으면 이낙연이 설명하는 막걸리 제조법 나오게해줘, 이낙연 말투로"). 사진: 사용자가 준 시장 막걸리 사진.
# 실존 인물의 지어낸 말이라 따옴표 없이, 또박또박한 합쇼체. 집에서 빚는 일반적인 방법만 (쌀, 누룩, 물, 발효).
import os, subprocess
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def esc(s): return s.replace('"', '\\"').replace('\n', '\\n')
im = Image.open(R + 'tools/nak_gaw/src_makgeolli.jpg').convert('RGB')
im.crop((0, 40, 679, 40 + 340)).resize((500, 250), Image.LANCZOS).save(R + 'gfx/event_pictures/TFRKPHN_nak_makgeolli.png')
subprocess.run(['python3', R + 'tools/event_filter.py', '--force', R + 'gfx/event_pictures/TFRKPHN_nak_makgeolli.png'], check=True)
open(R + 'interface/TFRKPHN_nak_makgeolli.gfx', 'w', encoding='utf-8', newline='\r\n').write('# [안내] tools/nak_gaw/makgeolli.py 가 만든다.\nspriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_nak_makgeolli" texturefile = "gfx/event_pictures/TFRKPHN_nak_makgeolli.png" }\n}\n')
D = ('방중 일정은 끝내 열리지 않았다. 두꺼운 일정표는 칠백 일 동안 서랍 속에서 누렇게 바랬다. 어느 저녁, 부속실 직원들이 그 일정표를 치우러 들어갔을 때 대통령은 집무실 탁자에 쌀 한 되와 누룩 한 덩이, 커다란 항아리를 올려 두고 있었다. 그는 안경을 고쳐 쓰고, 국무회의 때처럼 또박또박 말을 시작했다.\n\n'
 '막걸리는 어렵지 않습니다. 다만 정성이 듭니다. 정책과 같습니다.\n\n'
 '첫째, 쌀을 씻습니다. 뿌연 물이 맑아질 때까지 여러 번 씻으십시오. 씻은 쌀은 물에 대여섯 시간 불립니다. 서두르면 쌀이 속까지 익지 않습니다.\n\n'
 '둘째, 고두밥을 짓습니다. 불린 쌀을 찜기에 얹어 한 시간쯤 찝니다. 질지 않고 고슬고슬해야 합니다. 찐 밥은 넓게 펴서 사람 살갗만큼 식힙니다. 뜨거운 밥에 누룩을 넣으면 누룩이 죽습니다. 엄중히 경고드립니다.\n\n'
 '셋째, 버무립니다. 쌀 한 되에 누룩은 그 십분의 일 남짓, 물은 쌀의 한 배 반쯤 붓습니다. 깨끗이 씻어 말린 항아리에 담고 손으로 고루 주무릅니다. 손은 반드시 먼저 씻으십시오.\n\n'
 '넷째, 기다립니다. 항아리 입은 천으로 덮고, 서늘하지도 덥지도 않은 방, 스무 도 남짓한 곳에 둡니다. 처음 사흘은 하루 두 번 저어 줍니다. 보글보글 소리가 나면 일이 잘되고 있다는 뜻입니다. 일주일에서 열흘이면 소리가 잦아들고 위에 맑은 술이 뜹니다.\n\n'
 '다섯째, 거릅니다. 고운 체나 베보자기로 짜면 막걸리가 됩니다. 맑은 윗술만 떠내면 그것은 청주라고 합니다. 기호에 따라 물을 조금 더하셔도 좋습니다. 냉장고에 두고 며칠 안에 드십시오.\n\n'
 '대통령은 항아리 뚜껑을 덮고 손을 털었다. 일정표는 끝내 쓰이지 않았지만, 이 항아리는 열흘 뒤면 쓰일 것이라고 그는 덧붙였다. 부속실 직원들은 무엇을 받아 적어야 할지 몰라 수첩을 든 채 서 있었다.')
open(R + 'events/TFRKPHN_nak_makgeolli_events.txt', 'w', encoding='utf-8', newline='\r\n').write(
 '# [안내] tools/nak_gaw/makgeolli.py 가 만든다. 숨은 사건: 가짜 칸 방중(중점 10)을 끝까지 찍으면.\nadd_namespace = tfrkphn\ncountry_event = {\n\tid = tfrkphn.7516\n\ttitle = tfrkphn.7516.t\n\tdesc = tfrkphn.7516.d\n\tpicture = GFX_TFRKPHN_nak_makgeolli\n\tis_triggered_only = yes\n\tfire_only_once = yes\n\toption = { name = tfrkphn.7516.a add_stability = 0.02 }\n}\n')
L = ['l_korean:', ' # [안내] tools/nak_gaw/makgeolli.py 가 만든다. 글은 Claude가 쓴 것 (이낙연의 말은 지어낸 것이라 따옴표 없이).',
     ' tfrkphn.7516.t:0 "막걸리 빚는 법"', f' tfrkphn.7516.d:0 "{esc(D)}"', ' tfrkphn.7516.a:0 "열흘 뒤에 다시 모이겠습니다."']
for s in L:
    assert all(('가' <= ch <= '힣') or ord(ch) < 128 or ch in '§' for ch in s), s
open(R + 'localisation/korean/TFRKPHN_nak_makgeolli_l_korean.yml', 'w', encoding='utf-8-sig', newline='\r\n').write('\n'.join(L) + '\n')
p = R + 'common/national_focus/TFRKPHN_nak_focus.txt'; s = open(p, encoding='utf-8', newline='').read()
a = '\t\t\t# 방중 (nak_tree2.py)\r\n\t\t\tadd_political_power = 25\r\n'
b = '\t\t\t# 방중 (nak_tree2.py). 끝까지 찍으면 숨은 사건 막걸리 빚는 법 (tools/nak_gaw/makgeolli.py)\r\n\t\t\tadd_political_power = 25\r\n\t\t\thidden_effect = { country_event = { id = tfrkphn.7516 days = 1 } }\r\n'
if b not in s:
    assert a in s; s = s.replace(a, b, 1); open(p, 'w', encoding='utf-8', newline='').write(s)
print('ok')
