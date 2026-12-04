# 이스터에그: 중절모의 사내 정희원 (2026-12-04 20시 9분 사용자 "한국 밈 인물인데 이스터에그성으로").
# 계룡 총리 인선을 미루고 열흘이 지나도록 아무도 임명하지 않았으면 사건 7460 이 한 번 뜬다.
# 전단의 전화번호, 존경 인물 목록은 쓰지 않는다. 그가 내세운 이력은 그의 주장으로만 적는다. 다시 돌려도 된다 (# ljh_egg 표시).
import os, subprocess, sys
from PIL import Image, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
M = '# ljh_egg'
# 1. 미루기 선택지에서 열흘 뒤 부른다
p = 'tools/hmp/ljh_wait.py'; s = open(R + p, encoding='utf-8').read()
a = 'hidden_effect = {{ set_country_flag = TFRKPHN_ljh_pm_open activate_mission = TFRKPHN_ljh_pm_wait }}'
if 'tfrkphn.7460' not in s:
    s = s.replace(a, 'hidden_effect = {{ set_country_flag = TFRKPHN_ljh_pm_open activate_mission = TFRKPHN_ljh_pm_wait country_event = {{ id = tfrkphn.7460 days = 10 }} }}')
    open(R + p, 'w', encoding='utf-8').write(s)
# 2. 그림: 흐린 배경 위에 보라 배경 초상
ph = Image.open(R + 'tools/hmp/photos/jhw.png').convert('RGB')
bg = ph.resize((500, 667)).crop((0, 200, 500, 450)).filter(ImageFilter.GaussianBlur(16))
bg = Image.blend(bg, Image.new('RGB', bg.size, (22, 22, 36)), 0.5)
W, H = ph.size; top = int(H * 0.04); ch = min(H - top, int(W * 250 / 188)); fg = ph.crop((0, top, W, top + ch)).resize((188, 250), Image.LANCZOS)
bg.paste(fg, (40, 0)); bg.save(R + 'gfx/event_pictures/TFRKPHN_egg_jhw.png')
subprocess.run([sys.executable, R + 'tools/event_filter.py', '--force', R + 'gfx/event_pictures/TFRKPHN_egg_jhw.png'], check=True)
open(R + 'interface/TFRKPHN_egg.gfx', 'w', encoding='utf-8', newline='\n').write('spriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_egg_jhw" texturefile = "gfx/event_pictures/TFRKPHN_egg_jhw.png" }\n}\n')
# 3. 사건
open(R + 'events/TFRKPHN_egg_events.txt', 'w', encoding='utf-8', newline='\n').write('''# [안내] 이스터에그: 중절모의 사내. tools/hmp/ljh_egg.py 가 만든다.
add_namespace = tfrkphn
country_event = {
	id = tfrkphn.7460
	title = tfrkphn.7460.t
	desc = tfrkphn.7460.d
	picture = GFX_TFRKPHN_egg_jhw
	is_triggered_only = yes
	fire_only_once = yes
	trigger = { has_country_flag = TFRKPHN_ljh_pm_open }	# 아직 총리를 못 정했을 때만
	option = {
		name = tfrkphn.7460.a
		add_political_power = 10
		hidden_effect = { set_country_flag = TFRKPHN_egg_jhw_flyer }
	}
	option = {
		name = tfrkphn.7460.b
		add_stability = 0.01
	}
}
''')
D = """총리 인선이 미뤄진 지 열흘째 되던 날, 계룡 임시 청사 정문에 중절모를 쓴 사내가 나타났다. 줄무늬 양복에 보라색 넥타이를 맨 그는 경비병에게 명함 한 장을 내밀었다. 명함에는 정희원이라는 이름과 함께 행정학 박사, 국가유공자 같은 글귀가 빽빽이 적혀 있었다.

그는 총리 자리를 맡으러 왔다고 했다. 정감록 비결서에 나오는 사람이 바로 자기라고 했고, 미국에서 오래 망명 생활을 하며 세계 곳곳의 사람들을 만났다고 했다. 통일은 주인 경제는 하인이라는 구호가 적힌 전단 한 묶음도 들고 있었다.

경비병은 그를 돌려보내려 했지만 그는 물러서지 않았다. 정문 앞에 선 채로 한 시간 넘게 연설을 했고, 지나가던 피란민 몇이 발걸음을 멈추고 들었다. 그가 제2의 박정희가 되겠다고 외치자 누군가는 웃음을 터뜨렸고, 누군가는 박수를 쳤다. 중절모는 연설 내내 한 번도 벗겨지지 않았다.

보고를 받은 이정현은 잠시 웃었다. 그리고 전단 한 장을 가져오라고 했다. 아무도 나서지 않던 계룡에서, 적어도 이 사내만은 스스로 나서겠다고 했다."""
def esc(x): return x.replace('"', '\\"').replace('\n', '\\n')
open(R + 'localisation/korean/TFRKPHN_egg_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(
 'l_korean:\n # [안내] 이스터에그: 중절모의 사내. tools/hmp/ljh_egg.py 가 만든다.\n'
 ' tfrkphn.7460.t:0 "중절모의 사내"\n'
 f' tfrkphn.7460.d:0 "{esc(D)}"\n'
 ' tfrkphn.7460.a:0 "전단은 받아 둔다."\n'
 ' tfrkphn.7460.b:0 "정중히 돌려보낸다."\n')
print('ok', len(D.replace('\n', '')))
