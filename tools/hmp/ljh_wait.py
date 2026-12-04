# 계룡의 노인: 총리를 미루면 3주 안에 정해야 하고, 아무도 임명하지 않으면 일본으로 망명했던 반기문이 PDTO 연합군과 돌아와 총리가 된다
# (2026-12-04 19시 35분 사용자 "3주안에 아무도 임명안하면 일본으로 망명한 반기문이 pdto연합군과 귀한해서 국무총리로").
# tools/hmp/ljh.py 를 돌린 뒤에 돌린다 (사건 파일에 선택지를 하나 더 붙인다). 다시 돌려도 된다 (# ljh_wait 표시).
import os, subprocess, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
M = '# ljh_wait'
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
C = [  # (줄기, 이름, 아이디어)
 ('hmp', '홍문표', 'TFRKPHN_hong_moon_pyo_HM'), ('iyh', '인요한', 'TFRKPHN_in_yo_han_HM'), ('ksy', '강선영', 'TFRKPHN_kang_sun_young_HM'),
 ('kbj', '김병주', 'TFRKPHN_kim_byung_joo_HM'), ('jjs', '전재수', 'TFRKPHN_jeon_jae_soo_HM'), ('phj', '박형준', 'TFRKPHN_park_heong_joon_HM'),
]
# 1. 사건 7457 에 미루기 선택지
p = 'events/TFRKPHN_hmp_ljh_events.txt'; t = open(R + p, encoding='utf-8').read()
if M not in t:
    i = t.index('\tid = tfrkphn.7457'); j = t.index('\n}', i)
    t = t[:j] + f'''
	option = {{	{M}
		name = tfrkphn.7457.w
		custom_effect_tooltip = TFRKPHN_ljh_wait_tt
		hidden_effect = {{ set_country_flag = TFRKPHN_ljh_pm_open activate_mission = TFRKPHN_ljh_pm_wait country_event = {{ id = tfrkphn.7460 days = 10 }} }}
	}}''' + t[j:]
    t += '''country_event = {	# ljh_wait 돌아온 사무총장
	id = tfrkphn.7458
	title = tfrkphn.7458.t
	desc = tfrkphn.7458.d
	picture = GFX_TFRKPHN_hmpp_ban	# 사용자가 준 사진 (평화유지군과 악수)
	is_triggered_only = yes
	fire_only_once = yes
	option = {
		name = tfrkphn.7458.a
		add_stability = -0.03
		custom_effect_tooltip = TFRKPHN_ljh_ban_tt
		hidden_effect = { set_country_flag = TFRKPHN_ljh_ban clr_country_flag = TFRKPHN_ljh_pm_open if = { limit = { NOT = { has_idea = TFRKPHN_ban_ki_moon_HM } } add_ideas = TFRKPHN_ban_ki_moon_HM } }
	}
}
'''
    open(R + p, 'w', encoding='utf-8', newline='\n').write(t)
# 2. 결정 탭과 3주 임무
wr('common/decisions/categories/TFRKPHN_ljhpm_categories.txt', f'''# [안내] 계룡 총리 인선 (이정현 이야기). tools/hmp/ljh_wait.py 가 만든다.
TFRKPHN_ljh_pm_category = {{
	icon = generic_political_actions
	priority = 220
	allowed = {{ original_tag = KOR }}
	visible = {{ has_country_flag = TFRKPHN_ljh_pm_open }}
}}
''')
d = ['# [안내] 계룡 총리 인선 (이정현 이야기). 3주 안에 아무도 임명하지 않으면 반기문이 돌아온다. tools/hmp/ljh_wait.py 가 만든다.', 'TFRKPHN_ljh_pm_category = {',
     '''	TFRKPHN_ljh_pm_wait = {
		icon = GFX_decision_generic_political_actions
		allowed = { original_tag = KOR }
		activation = { always = no }
		is_good = no
		days_mission_timeout = 21
		available = { always = no }
		timeout_effect = { custom_effect_tooltip = TFRKPHN_ljh_ban_tt country_event = { id = tfrkphn.7458 } }
	}''']
for k, n, idea in C:
    d.append(f'''	TFRKPHN_ljh_pm_{k} = {{
		icon = generic_political_discourse
		cost = 0
		visible = {{ has_active_mission = TFRKPHN_ljh_pm_wait }}
		complete_effect = {{
			custom_effect_tooltip = TFRKPHN_ljh_{k}_tt
			hidden_effect = {{ set_country_flag = TFRKPHN_ljh_{k} clr_country_flag = TFRKPHN_ljh_pm_open remove_mission = TFRKPHN_ljh_pm_wait if = {{ limit = {{ NOT = {{ has_idea = {idea} }} }} add_ideas = {idea} }} }}
		}}
		ai_will_do = {{ base = 1 }}
	}}''')
d.append('}')
wr('common/decisions/TFRKPHN_ljhpm_decisions.txt', '\n'.join(d) + '\n')
# 3. 반기문 총리 카드
IDEA = '''# [안내] 반기문 국무총리 (이정현 이야기). tools/hmp/ljh_wait.py 가 만든다.
ideas = {
	head_minister = {
		TFRKPHN_ban_ki_moon_HM = {
			picture = TFRKPHN_ban_ki_moon
			allowed = { original_tag = KOR }
			allowed_to_remove = { head_minister_trigger = yes }
			available = { }
			visible = { has_idea = TFRKPHN_ban_ki_moon_HM }
			traits = {
				KOR_faction_none
				TFRKPHN_trait_ban_un
			}
		}
	}
}
'''
wr('common/ideas/TFRKPHN_ban_ideas.txt', IDEA)
wr('common/country_leader/TFRKPHN_ban_traits.txt', '''# [안내] 반기문 특성. tools/hmp/ljh_wait.py 가 만든다.
leader_traits = {
	TFRKPHN_trait_ban_un = {
		random = no
		opinion_gain_monthly_factor = 0.20
		political_power_factor = 0.05
		stability_factor = -0.02
	}
}
''')
wr('interface/TFRKPHN_ban.gfx', 'spriteTypes = {\n\tspriteType = { name = "GFX_idea_TFRKPHN_ban_ki_moon" texturefile = "gfx/interface/ideas/TFRKPHN_ban_ki_moon.png" }\n}\n')
sys.path.insert(0, R + 'tools/hmp')
import importlib.util
spec = importlib.util.spec_from_file_location('ljhmod_card', R + 'tools/hmp/ljh.py')
# ljh.py 의 card() 는 모듈 맨 위에서 실행되므로 다시 돌리지 않고 여기서 같은 방식으로 만든다
from PIL import Image, ImageDraw
import numpy as np, glob
def card(stem, out_name):
    ref = np.asarray(Image.open(R + 'gfx/interface/ideas/TFRKPHN_chung_jin_suk.png').convert('RGBA')).astype(int)
    src = R + f'tools/hmp/photos/{stem}.png'
    if os.path.exists(src):
        ph = Image.open(src).convert('RGB'); W, H = ph.size; cw = int(W / 1.35); ph = ph.crop(((W - cw) // 2, int(H * 0.05), (W - cw) // 2 + cw, H))
    else:
        ph = Image.new('RGB', (60, 80), (70, 74, 84)); dd = ImageDraw.Draw(ph); dd.ellipse((18, 14, 42, 40), fill=(130, 136, 146)); dd.rounded_rectangle((8, 44, 52, 100), 12, fill=(130, 136, 146))
    ring = np.zeros(ref.shape[:2], bool); ring[:5] = ring[-5:] = True; ring[:, :5] = ring[:, -5:] = True
    same = []
    for f in glob.glob(R + 'gfx/interface/ideas/TFRKPHN_*.png'):
        if any(k in f for k in ('in_yo_han', 'hong_moon', 'kang_sun_young', 'kim_byung_joo', 'jeon_jae_soo', 'park_heong_joon', 'ban_ki_moon')): continue
        x = np.asarray(Image.open(f).convert('RGBA')).astype(int)
        if x.shape == ref.shape and np.abs(x - ref)[ring].mean() < 1: same.append(x)
    m = np.stack(same)[..., :3].std(0).mean(-1) > 8
    rows = [y for y in range(m.shape[0]) if m[y].sum() > 20]; y0, y1 = rows[0], rows[-1] + 1
    xs0 = min(np.where(m[y])[0].min() for y in rows); xs1 = max(np.where(m[y])[0].max() for y in rows) + 1
    w, h = xs1 - xs0, y1 - y0; W, H = ph.size
    if W / H > w / h: nw = int(H * w / h); ph = ph.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
    else: ph = ph.crop((0, 0, W, int(W * h / w)))
    inner = np.asarray(ph.resize((w, h), Image.LANCZOS).convert('RGBA')).astype(int); out = ref.copy()
    for y in rows:
        xx = np.where(m[y])[0]; a0, a1 = xx.min(), xx.max() + 1; out[y, a0:a1] = inner[y - y0, a0 - xs0:a1 - xs0]
    Image.fromarray(out.astype('uint8'), 'RGBA').save(R + f'gfx/interface/ideas/{out_name}.png')
    return 'photo' if os.path.exists(src) else 'placeholder'
st = card('ban', 'TFRKPHN_ban_ki_moon')
# 4. 글
T58 = """계룡 비행장에 회색 수송기 석 대가 내려앉았다. 동체에는 PDTO 연합군의 표식이 그려져 있었다. 활주로 끝에서 기다리던 사람들은 누가 내릴지 알지 못했다. 삼 주 동안 계룡은 총리를 정하지 못했다. 후보를 부를 때마다 누군가 반대했고, 반대한 사람들도 대안을 내지는 않았다.

맨 앞 수송기의 문이 열리고 백발의 노인이 계단을 내려왔다. 반기문이었다. 극좌 정권이 들어서던 해 그는 도쿄로 몸을 피했고, 그 뒤로 그의 이름은 신문에서 사라졌다. 그가 도쿄에서 무엇을 했는지 아는 사람은 많지 않았다. 다만 그의 뒤로 내린 사람들은 대부분 외국 군복을 입고 있었다.

그는 활주로에서 짧게 말했다. 동맹국들은 한국이 다시 서기를 바라지만 누구와 이야기해야 하는지 모른다고 했다. 자기가 그 창구가 되겠다고 했다. 총리 자리를 달라는 말은 하지 않았지만, 그 말을 다른 뜻으로 받아들인 사람은 없었다.

이정현은 그날 밤 그를 총리로 지명했다. 거절할 방법이 없었다. 연합군의 보급선은 그의 이름으로 열렸고, 그의 이름이 아니면 닫힐 것이었다.

홍문표는 회의실 맨 끝자리에서 그 모습을 지켜보았다. 회의가 끝난 뒤 그는 이렇게 될 줄 알았으면 삼 주 전에 아무라도 앉혔어야 했다고 혼잣말처럼 말했다."""
BIO = ('출생: 1944년 대한민국 충청북도 음성\\n\\n이력: 대한민국의 국무총리\\n'
 '반기문은 서울대학교 외교학과를 졸업하고 1970년 외무부에 들어갔습니다. 2004년부터 2006년까지 외교통상부 장관을 지냈고, 2007년부터 2016년까지 제8대 국제연합 사무총장을 두 차례 맡았습니다. '
 '2017년 대통령 선거 출마를 저울질하다 뜻을 접었고, 2019년에는 국가기후환경회의 위원장을 맡았습니다.\\n\\n'
 '극좌 정권이 들어서자 그는 일본으로 몸을 피했습니다. 계룡이 총리를 정하지 못하는 사이, 그는 PDTO 연합군의 수송기를 타고 돌아왔습니다. 동맹국들과 말이 통하는 사람은 그뿐이지만, 그가 누구를 등에 업고 왔는지도 모두가 압니다.')
def esc(s): return s.replace('"', '\\"').replace('\n', '\\n')
L = ['l_korean:', ' # [안내] 계룡 총리 인선과 반기문. tools/hmp/ljh_wait.py 가 만든다.',
     ' tfrkphn.7457.w:0 "아직 정하지 않는다."',
     ' TFRKPHN_ljh_wait_tt:0 "결정 탭 §Y계룡 총리 인선§!이 열립니다. §R3주 안에 아무도 임명하지 않으면 PDTO 연합군과 함께 돌아온 반기문이 총리가 됩니다.§!"',
     ' TFRKPHN_ljh_pm_category:0 "계룡 총리 인선"',
     ' TFRKPHN_ljh_pm_category_desc:0 "계룡에 모인 사람들은 아직 총리를 정하지 못했습니다. 동맹국들은 누구와 이야기해야 하는지 묻고 있습니다. 3주 안에 정하지 못하면 바깥에서 누군가 정해 줄 것입니다."',
     ' TFRKPHN_ljh_pm_wait:0 "총리 없는 정부"',
     ' TFRKPHN_ljh_pm_wait_desc:0 "3주 안에 국무총리를 임명하지 않으면 일본으로 망명했던 반기문이 PDTO 연합군과 함께 돌아옵니다."',
     ' TFRKPHN_ljh_ban_tt:0 "§Y반기문§!이 PDTO 연합군과 함께 돌아와 국무총리가 됩니다."',
     ' tfrkphn.7458.t:0 "돌아온 사무총장"', f' tfrkphn.7458.d:0 "{esc(T58)}"', ' tfrkphn.7458.a:0 "활주로로 마중을 나간다."',
     ' TFRKPHN_ban_ki_moon_HM:0 "반기문"', f' TFRKPHN_ban_ki_moon_HM_desc:0 "{BIO}"', ' TFRKPHN_trait_ban_un:0 "돌아온 사무총장"']
def obj(n): return n + ('을' if (ord(n[-1]) - 0xAC00) % 28 else '를')
for k, n, _ in C: L.append(f' TFRKPHN_ljh_pm_{k}:0 "{obj(n)} 총리로 세운다"')
wr('localisation/korean/TFRKPHN_ljhpm_l_korean.yml', '\n'.join(L) + '\n', bom=True)
print('ok', len(T58.replace('\n', '')), st)
