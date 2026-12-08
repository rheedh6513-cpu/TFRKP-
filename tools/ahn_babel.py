# 안철수 루트 결정 탭 「바벨탑 건설하기」 (2026-12-08 사용자 "안철수 루트에 이 사진을 약간 흐리게해서 바벨탑 건설하기 탭 만들기").
#  그림: 사용자가 준 여의도 강변 고층 건물 사진을 탭 크기(489x167)로 자르고 약간 흐리게. 원본 tools/ahn_babel_src.jpg
#  (탭 그림이라 이벤트 사진 필터는 얹지 않는다: claude/그림_규칙.md)
#  내용: 여의도에 국가 AI 연산 타워를 다섯 단계로 올린다. t06 「OPEN AI의 자산」 뒤에 열린다.
#   단계마다 정치력과 60일. 인재 위험도는 내려가고 정치 위험도(특혜 논란)는 오른다. 다 올리면 연구 칸 +1.
# 다시 돌려도 된다.
import os
from PIL import Image, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
V = 'TFRKPHN_ahn_'
def wr(p, s, bom=False):
    os.makedirs(os.path.dirname(R + p), exist_ok=True)
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)

def picture():
    # 건물 전체(첨탑부터 밑동까지)가 들어가게: 탑이 든 세로 구간을 통째로 줄여 가운데 두고,
    # 양옆은 사진 가장자리 세로줄을 늘여 이어 붙인 뒤(하늘빛과 지평선이 이어짐) 흐리게 섞는다. 전체를 약간 흐리게 한다.
    import numpy as np
    im = Image.open(R + 'tools/ahn_babel_src.jpg').convert('RGB'); W, H = im.size
    tw, th = 489, 167
    y0, y1 = int(H * 0.04), int(H * 0.86)	# 첨탑 위 하늘 조금 ~ 강물 조금
    band = im.crop((0, y0, W, y1))
    fg = np.asarray(band.resize((int(band.width * th / band.height), th), Image.LANCZOS)).astype(float)
    fw = fg.shape[1]; x0 = (tw - fw) // 2; x1 = x0 + fw
    L = fg[:, :6].mean(1, keepdims=True); Rt = fg[:, -6:].mean(1, keepdims=True)
    out = np.zeros((th, tw, 3))
    out[:, :x0] = L; out[:, x1:] = Rt; out[:, x0:x1] = fg
    img = Image.fromarray(out.astype('uint8'))
    soft = np.asarray(img.filter(ImageFilter.GaussianBlur(4))).astype(float)
    m = np.ones(tw)	# 1 = 흐린 쪽
    for x in range(x0, x1):
        d = min(x - x0, x1 - 1 - x); m[x] = max(0.0, 1 - d / 12)
    out = out * (1 - m[None, :, None]) + soft * m[None, :, None]
    Image.fromarray(out.astype('uint8')).filter(ImageFilter.GaussianBlur(0.6)).save(R + 'gfx/interface/decisions/TFRKPHN_ahn_babel_picture.png')

STAGE = [  # (줄기, 이름, 정치력, 인재 위험도, 정치 위험도, 설명)
    ('s1', '부지 확보', 50, -4, 2, '여의도 한강변의 국유지를 국가 AI 연산 타워 부지로 묶습니다. 서울시와 영등포구의 협조가 필요합니다.'),
    ('s2', '기초 공사', 75, -5, 3, '한강 둔치 옆 연약 지반에 말뚝을 박습니다. 냉각수는 한강에서 끌어옵니다.'),
    ('s3', '골조', 100, -6, 3, '탑의 골조가 63빌딩의 키를 넘습니다. 특혜 공사라는 비판이 국회에서 나오기 시작합니다.'),
    ('s4', '연산 층', 125, -7, 4, '층마다 연산 장비를 채웁니다. 초격차 펀드의 절반이 이 층들로 들어갑니다.'),
    ('s5', '꼭대기', 150, -8, 5, '마지막 층을 올리고 탑에 불을 켭니다. 여의도의 밤이 이 탑의 불빛으로 바뀝니다.'),
]

def decisions():
    c = '''# [안내] 안철수 루트 「바벨탑 건설하기」. tools/ahn_babel.py 가 만든다.
TFRKPHN_ahn_babel_category = {
	icon = generic_construction
	picture = GFX_TFRKPHN_ahn_babel_picture
	priority = 231
	allowed = { original_tag = KOR }
	visible = { has_focus_tree = TFRKPHN_ahn_cheol_soo_tree has_completed_focus = TFRKPHN_ahn_cheol_soo_t06 }
}
'''
    wr('common/decisions/categories/TFRKPHN_ahn_babel_decision_categories.txt', c)
    d = '# [안내] 안철수 루트 「바벨탑 건설하기」 다섯 단계. tools/ahn_babel.py 가 만든다.\nTFRKPHN_ahn_babel_category = {\n'
    prev = None
    for i, (k, nm, pp, v2, v3, _) in enumerate(STAGE):
        last = i == len(STAGE) - 1
        avail = f'has_country_flag = TFRKPHN_ahn_babel_{prev}' if prev else 'always = yes'
        eff = (f'add_to_variable = {{ {V}v2 = {v2} }} add_to_variable = {{ {V}v3 = {v3} }} '
               f'if = {{ limit = {{ check_variable = {{ {V}v2 < 0 }} }} set_variable = {{ {V}v2 = 0 }} }} '
               f'if = {{ limit = {{ check_variable = {{ {V}v3 > 100 }} }} set_variable = {{ {V}v3 = 100 }} }} TFRKPHN_ahn_sec_refresh = yes')
        d += f'''	TFRKPHN_ahn_babel_{k} = {{
		icon = GFX_decision_generic_construction
		cost = {pp}
		days_remove = 60
		allowed = {{ original_tag = KOR }}
		visible = {{ NOT = {{ has_country_flag = TFRKPHN_ahn_babel_{k} }} }}
		available = {{ {avail} }}
		ai_will_do = {{ factor = 1 }}
		complete_effect = {{ }}
		remove_effect = {{
			set_country_flag = TFRKPHN_ahn_babel_{k}
			custom_effect_tooltip = TFRKPHN_ahn_babel_{k}_tt
			hidden_effect = {{ if = {{ limit = {{ has_country_flag = TFRKPHN_ahn_sec_open }} {eff} }} }}
'''
        if last:
            d += '\t\t\tadd_research_slot = 1\n\t\t\tadd_stability = 0.03\n\t\t\tset_country_flag = TFRKPHN_ahn_babel_done\n'
        d += '\t\t}\n\t}\n'
        prev = k
    wr('common/decisions/TFRKPHN_ahn_babel_decisions.txt', d + '}\n')
    wr('interface/TFRKPHN_ahn_babel.gfx', '# [안내] 「바벨탑 건설하기」 탭 그림. tools/ahn_babel.py 가 만든다.\nspriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_ahn_babel_picture" texturefile = "gfx/interface/decisions/TFRKPHN_ahn_babel_picture.png" }\n}\n')
    L = {'TFRKPHN_ahn_babel_category': '바벨탑 건설하기',
         'TFRKPHN_ahn_babel_category_desc': '여의도 한강변에 국가 AI 연산 타워를 세웁니다. 정부는 과학수도의 등대라고 부르고, 국회는 바벨탑이라고 부릅니다.\n\n단계마다 §Y60일§!이 걸리고, 다음 단계는 앞 단계가 끝나야 열립니다.\n인재 위험도는 내려가고, 특혜 논란으로 정치 위험도는 오릅니다.'}
    for k, nm, pp, v2, v3, ds in STAGE:
        L[f'TFRKPHN_ahn_babel_{k}'] = nm
        L[f'TFRKPHN_ahn_babel_{k}_desc'] = ds
        L[f'TFRKPHN_ahn_babel_{k}_tt'] = f'§Y국정 백신 센터§!: 인재 위험도 §G{v2}§!, 정치 위험도 §R+{v3}§!'
    L['TFRKPHN_ahn_babel_s5_tt'] += '\n§Y바벨탑§!이 완공됩니다.'
    out = ['l_korean:', ' # [안내] 「바벨탑 건설하기」. tools/ahn_babel.py 가 만든다.']
    for k, v in L.items(): out.append(f' {k}:0 "{v.replace(chr(34), chr(92) + chr(34)).replace(chr(10), chr(92) + "n")}"')
    wr('localisation/korean/TFRKPHN_ahn_babel_l_korean.yml', '\n'.join(out) + '\n', bom=True)

if __name__ == '__main__':
    picture(); decisions(); print('ok')
