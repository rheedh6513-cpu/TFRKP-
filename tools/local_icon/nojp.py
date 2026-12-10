# 안철수 갈래: 정의당이 연합을 떠난 뒤에는 울산, 경남, 제주 연합 후보를 국민의당 쪽 인물로 (2026-12-10 22시 10분 사용자 "그래").
# 2018 바른미래당 광역단체장 후보: 울산 이영희, 경남 김유근, 제주 장성철. 생성 파일을 직접 고친다 (tri_local.py, gov_jt.py 를 다시 돌리면 이것도 다시).
import os, re
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
X = 'NOT = { has_focus_tree = TFRKPHN_sim_tree } OR = { has_country_flag = TFRKPHN_ahn_coal_ended has_country_flag = TFRKPHN_ahn_jp_left }'
P = {7: ('이영희', '바른미래당 울산시당 위원장\\n울산시장 선거 후보 (2018)', 'ulsan', '울산광역시장', 6), 16: ('김유근', '기업인\\n바른미래당 경남지사 선거 후보 (2018)', 'gyeongnam', '경상남도지사', 4), 17: ('장성철', '바른미래당 제주도당 위원장\\n제주지사 선거 후보 (2018)', 'jeju', '제주특별자치도지사', 6)}
def rd(p): return open(R + p, encoding='utf-8').read()
def wr(p, s): open(R + p, 'w', encoding='utf-8', newline='\n').write(s)
# 1. 이름, 이력, 정당 이름표
p = 'common/scripted_localisation/TFRKPHN_tri_local_scripted_localisation.txt'; s = rd(p)
if 'TFRKPHN_jt_ax7' not in s:
    for n in P:
        a = f'defined_text = {{ name = TFRKPHN_jt_nA{n}_s '; assert a in s
        s = s.replace(a, a + f'text = {{ trigger = {{ {X} }} localization_key = TFRKPHN_jt_ax{n} }} ')
    for nm, key in (('TFRKPHN_jt_bioA_dt', 'TFRKPHN_jt_bax%d'), ('TFRKPHN_jt_qA_dt', None)):
        a = f'defined_text = {{ name = {nm} '; assert a in s
        add = ''.join(f'text = {{ trigger = {{ {X} check_variable = {{ TFRKPHN_l6_sel = {n} }} NOT = {{ check_variable = {{ TFRKPHN_jt_sx = 1 }} }} }} localization_key = {key % n if key else "TFRKPHN_jt_a_party"} }} ' for n in P)
        s = s.replace(a, a + add)
    wr(p, s)
# 2. 얼굴: 떠난 뒤에는 정의당 후보 사진 대신 빈 얼굴
p = 'common/scripted_guis/TFRKPHN_le26_scripted_guis.txt'; s = rd(p)
if 'ahn_jp_left' not in s:
    for n, k in ((7, 'kyk'), (16, 'yyk'), (17, 'ksa')):
        a = f'TFRKPHN_jt_pA{n}{k}_visible = {{ '; assert a in s
        s = s.replace(a, a + f'NOT = {{ AND = {{ {X} }} }} ')
    a = 'TFRKPHN_jt_pA_visible = { has_country_flag = TFRKPHN_l6_tri '; assert a in s
    i = s.index(a); j = s.index('\n', i); line = s[i:j]
    body = line[len(a):line.rindex('}')].strip()
    line2 = f'TFRKPHN_jt_pA_visible = {{ has_country_flag = TFRKPHN_l6_tri OR = {{ AND = {{ {body} }} AND = {{ {X} OR = {{ ' + ' '.join(f'check_variable = {{ TFRKPHN_l6_sel = {n} }}' for n in P) + ' } NOT = { check_variable = { TFRKPHN_jt_sx = 1 } } } } }'
    s = s[:i] + line2 + s[j:]
    wr(p, s)
# 3. 당선자 칸
FR = 'gfx/interface/TFRKPHN_gov_frames/'
f = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', 13, index=1)
gfx = ['spriteTypes = {']
for n, (nm, bio, box, title, nl) in P.items():
    im = Image.open(R + FR + 'TFRKPHN_gvf_jt_a10_gen.png').convert('RGBA'); d = ImageDraw.Draw(im)
    plate = im.getpixel((12, 183)); d.rectangle([10, 181, 113, 199], fill=plate)
    d.text((im.width / 2 + 1, 192), nm, font=f, fill=(0, 0, 0, 200), anchor='mm'); d.text((im.width / 2, 191), nm, font=f, fill=(235, 235, 235, 255), anchor='mm')
    im.save(R + FR + f'TFRKPHN_gvf_jt_ax{n}_gen.png')
    gfx.append(f'\tspriteType = {{ name = "GFX_TFRKPHN_gvp_jt_ax{n}_gen" texturefile = "{FR}TFRKPHN_gvf_jt_ax{n}_gen.png" legacy_lazy_load = no }}')
wr('interface/TFRKPHN_gov_jt_nojp.gfx', '\n'.join(gfx) + '\n}\n')
p = 'common/scripted_localisation/TFRKPHN_gov_scripted_loc.txt'; s = rd(p)
if 'TFRKPHN_jt_nojp' not in s:
    for n, (nm, bio, box, title, nl) in P.items():
        a = f'\ttext = {{ trigger = {{ KOR = {{ has_country_flag = TFRKPHN_gov_jt_done has_country_flag = TFRKPHN_jt_w{n}_a NOT = {{ has_country_flag = TFRKPHN_gov_jt_sim }} }} }} localization_key = TFRKPHN_gov_{box}_jta }}'; assert a in s, n
        s = s.replace(a, f'\ttext = {{ trigger = {{ KOR = {{ has_country_flag = TFRKPHN_gov_jt_done has_country_flag = TFRKPHN_jt_w{n}_a has_country_flag = TFRKPHN_jt_nojp }} }} localization_key = TFRKPHN_gov_{box}_jtx }}\t# nojp\n' + a)
    wr(p, s)
p = 'common/scripted_effects/TFRKPHN_gov_jt_scripted_effects.txt'; s = rd(p)
if 'TFRKPHN_jt_nojp' not in s:
    a = '\tif = { limit = { has_focus_tree = TFRKPHN_sim_tree } set_country_flag = TFRKPHN_gov_jt_sim }\n'; assert a in s
    s = s.replace(a, a + f'\tif = {{ limit = {{ {X} }} set_country_flag = TFRKPHN_jt_nojp }}\t# nojp: 정의당이 떠난 뒤 치른 선거\n', 1)
    wr(p, s)
L = ['l_korean:', ' # [안내] tools/local_icon/nojp.py 가 만든다.']
for n, (nm, bio, box, title, nl) in P.items():
    L.append(f' TFRKPHN_jt_ax{n}:0 "{nm}"')
    L.append(f' TFRKPHN_jt_bax{n}:0 "§Y{nm}§!  제3지대 연합\\n§Y이력:§!\\n{bio}"')
    L.append(f' TFRKPHN_gov_{box}_jtx:0 "' + '\\n' * nl + f'                    §Y{title}§!\\n\\n\\n                    §Y집권 정당§!\\n£GFX_TFRKPHN_gvp_jt_ax{n}_gen\\n                    §O제3지대연합§!\\n\\n\\n\\n\\n\\n\\n"')
open(R + 'localisation/korean/TFRKPHN_gov_jt_nojp_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(L) + '\n')
print('ok')
