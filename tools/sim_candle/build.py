# 심상정 정부 전용 결정 탭 「촛불」 (2026-12-04 22시 11분 사용자 "심상정 전용탭 광장처럼 촛불 불길에따라 버프가들어옴").
# 조원진 정부 「토요일 광장」과 같은 틀: 값 0~100, 단추 넷, 달마다 식는다.
# 그림은 사용자가 준 촛불. 불길만 떼어 크기를 0~10 열한 단계로 바꾸고, 불이 작을수록 그림 전체가 어두워진다.
# 버프는 네 단계: 0~24 꺼져 가는 촛불 / 25~49 흔들리는 촛불 / 50~74 타오르는 촛불 / 75~100 광장을 밝힌 촛불.
import os
from PIL import Image, ImageEnhance, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
T = R + 'tools/sim_candle/'
G = 'gfx/interface/TFRKPHN_sc/'
os.makedirs(R + G, exist_ok=True)
N = 11
HALO = (99, 74, 12)
BOX = (238, 88, 318, 189)     # 불길이 있는 칸
BASE = (277, 188)             # 불길 밑동(심지 위)
CROP = (107, 20, 447, 390)    # 탭에 보일 부분
PW, PH = 220, 240

def split():
    im = Image.open(T + 'src_candle.jpg').convert('RGB')
    flame = Image.new('RGBA', im.size, (0, 0, 0, 0))
    bg = im.copy(); px = im.load(); fp = flame.load(); bp = bg.load()
    for y in range(BOX[1], BOX[3]):
        for x in range(BOX[0], BOX[2]):
            r, g, b = px[x, y]
            d = abs(r - HALO[0]) + abs(g - HALO[1]) + abs(b - HALO[2])
            if d > 40:
                a = min(255, int((d - 40) * 3))
                fp[x, y] = (r, g, b, a)
                bp[x, y] = HALO
    return bg, flame.crop(BOX)

def frame(bg, fl, k):
    b = 0.3 + 0.07 * k
    im = ImageEnhance.Brightness(bg).enhance(b).convert('RGBA')
    if k > 0:
        s = 0.3 + 0.12 * k
        w, h = fl.size; f = fl.resize((max(1, int(w * s)), max(1, int(h * s))), Image.LANCZOS)
        ox = BASE[0] - BOX[0]; oy = BASE[1] - BOX[1]
        x = int(BASE[0] - ox * s); y = int(BASE[1] - oy * s)
        im.alpha_composite(f, (x, y))
    im = im.crop(CROP).resize((PW, PH), Image.LANCZOS)
    d = ImageDraw.Draw(im); d.rectangle((0, 0, PW - 1, PH - 1), outline=(200, 160, 60, 255), width=2)
    return im

def button():
    im = Image.new('RGBA', (262, 46), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 261, 45), radius=6, fill=(24, 20, 12, 235), outline=(200, 160, 60, 255), width=2)
    d.rounded_rectangle((5, 5, 39, 40), radius=4, fill=(60, 45, 12, 255))
    d.polygon([(22, 10), (29, 25), (22, 32), (15, 25)], fill=(250, 190, 70, 255))
    d.rectangle((19, 31, 25, 37), fill=(235, 235, 230, 255))
    return im

def wr(p, s, bom=False):
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)

STAGE = [  # (아래 끝, 이름, 수정자, 내용)
    (0, '꺼져 가는 촛불', 'TFRKPHN_sc_m1', {'stability_factor': -0.05, 'political_power_factor': -0.10}),
    (24.5, '흔들리는 촛불', 'TFRKPHN_sc_m2', {'stability_factor': -0.02}),
    (49.5, '타오르는 촛불', 'TFRKPHN_sc_m3', {'stability_factor': 0.03, 'political_power_factor': 0.10}),
    (74.5, '광장을 밝힌 촛불', 'TFRKPHN_sc_m4', {'stability_factor': 0.06, 'political_power_factor': 0.15, 'war_support_factor': 0.03}),
]
BTN = [  # 이름, 효과, 조건, 쿨, 툴팁 본문
    ('촛불 문화제를 연다', 'add_political_power = -20 add_to_variable = { TFRKPHN_sc = 10 }', 'has_political_power > 19', 30,
     '토요일 저녁 광장에 무대를 세우고 시민들을 부릅니다.\\n\\n정치력 §R-20§!  촛불 §G+10§!'),
    ('시민 발언대를 연다', 'add_political_power = -15 add_to_variable = { TFRKPHN_sc = 6 } add_to_variable = { TFRKPHN_sim_people = 3 } clamp_variable = { var = TFRKPHN_sim_people min = 0 max = 100 }', 'has_political_power > 14', 45,
     '누구나 마이크를 잡고 삼 분씩 말합니다. 대통령은 맨 앞줄에서 듣습니다.\\n\\n정치력 §R-15§!  촛불 §G+6§!  민중 지지도 §G+3§!'),
    ('노동계와 함께 행진한다', 'add_political_power = -30 add_to_variable = { TFRKPHN_sc = 15 } add_stability = -0.01', 'has_political_power > 29', 60,
     '양대 노총과 함께 서울역에서 광화문까지 걷습니다. 보수 언론은 대통령이 시위대에 섰다고 씁니다.\\n\\n정치력 §R-30§!  촛불 §G+15§!  안정도 §R-1%§!'),
    ('광장의 요구를 국회로', 'add_to_variable = { TFRKPHN_sc = -20 } add_to_variable = { TFRKPHN_sim_dem = 10 } clamp_variable = { var = TFRKPHN_sim_dem min = 0 max = 100 }', 'check_variable = { TFRKPHN_sc > 59.5 }', 60,
     '광장에서 모은 서명을 들고 민주당 지도부를 찾아갑니다. 촛불은 조금 사그라들지만 국회의 문이 열립니다.\\n\\n촛불 §R-20§!  민주당 협력도 §G+10§!\\n촛불이 §Y60§! 이상일 때 누를 수 있습니다.'),
]

if __name__ == '__main__':
    bg, fl = split()
    strip = Image.new('RGBA', (PW * N, PH))
    for k in range(N): strip.paste(frame(bg, fl, k), (k * PW, 0))
    strip.save(R + G + 'TFRKPHN_sc_candle.png')
    button().save(R + G + 'TFRKPHN_sc_btn.png')
    ic = frame(bg, fl, 9).crop((50, 10, 170, 130)).resize((64, 64), Image.LANCZOS); ic.save(R + G + 'TFRKPHN_sc_idea.png')
    HDR = '# [안내] 심상정 정부 결정 탭 「촛불」. tools/sim_candle/build.py 가 만든다.\n'
    wr('interface/TFRKPHN_sc.gfx', HDR + 'spriteTypes = {\n'
       f'\tspriteType = {{ name = "GFX_TFRKPHN_sc_candle" texturefile = "{G}TFRKPHN_sc_candle.png" noOfFrames = {N} legacy_lazy_load = no }}\n'
       f'\tspriteType = {{ name = "GFX_idea_TFRKPHN_sc" texturefile = "{G}TFRKPHN_sc_idea.png" }}\n'
       f'\tspriteType = {{ name = "GFX_TFRKPHN_sc_btn" texturefile = "{G}TFRKPHN_sc_btn.png" legacy_lazy_load = no }}\n}}\n')
    gui = HDR + 'guiTypes = {\n\tcontainerWindowType = {\n\t\tname = "TFRKPHN_sc_container"\n\t\tsize = { width = 100%% height = 262 }\n'
    gui += '\t\tcontainerWindowType = {\n\t\t\tname = "TFRKPHN_sc_panel"\n\t\t\tposition = { x = 0 y = 0 }\n\t\t\tsize = { width = 500 height = 258 }\n'
    gui += '\t\t\tbackground = { name = "background" spriteType = "GFX_tiled_decisions_bg_small" alwaystransparent = yes }\n'
    gui += '\t\t\ticonType = { name = "TFRKPHN_sc_candle" position = { x = 10 y = 9 } spriteType = "GFX_TFRKPHN_sc_candle" pdx_tooltip = "TFRKPHN_sc_candle_tt" }\n'
    gui += '\t\t\tinstantTextBoxType = { name = "TFRKPHN_sc_top" position = { x = 242 y = 10 } text = "TFRKPHN_sc_top" font = "hoi_18mbs" format = left maxWidth = 250 maxHeight = 24 alwaystransparent = yes }\n'
    gui += '\t\t\tinstantTextBoxType = { name = "TFRKPHN_sc_stage" position = { x = 242 y = 34 } text = "TFRKPHN_sc_stage_line" font = "hoi_16mbs" format = left maxWidth = 250 maxHeight = 20 alwaystransparent = yes }\n'
    for i in range(4):
        y = 62 + i * 49
        gui += f'\t\t\tbuttonType = {{ name = "TFRKPHN_sc_b{i+1}" position = {{ x = 236 y = {y} }} spriteType = "GFX_TFRKPHN_sc_btn" pdx_tooltip = "TFRKPHN_sc_b{i+1}_tt" clicksound = click_default }}\n'
        gui += f'\t\t\tinstantTextBoxType = {{ name = "TFRKPHN_sc_l{i+1}" position = {{ x = 282 y = {y + 13} }} text = "TFRKPHN_sc_b{i+1}_name" font = "hoi_16mbs" format = left maxWidth = 210 maxHeight = 20 alwaystransparent = yes }}\n'
    gui += '\t\t}\n\t}\n}\n'
    wr('interface/TFRKPHN_sc.gui', gui)
    sg = HDR + 'scripted_gui = {\n\tTFRKPHN_sc_gui = {\n\t\tcontext_type = decision_category\n\t\twindow_name = "TFRKPHN_sc_container"\n\t\tproperties = {\n\t\t\tTFRKPHN_sc_candle = { frame = TFRKPHN_sc_f }\n\t\t}\n\t\teffects = {\n'
    for i, (nm, ef, cond, cd, tt) in enumerate(BTN):
        sg += f'\t\t\tTFRKPHN_sc_b{i+1}_click = {{ {ef} set_country_flag = {{ flag = TFRKPHN_sc_cd{i+1} days = {cd} value = 1 }} TFRKPHN_sc_refresh = yes }}\n'
    sg += '\t\t}\n\t\ttriggers = {\n'
    for i, (nm, ef, cond, cd, tt) in enumerate(BTN):
        sg += f'\t\t\tTFRKPHN_sc_b{i+1}_click_enabled = {{ NOT = {{ has_country_flag = TFRKPHN_sc_cd{i+1} }} {cond} }}\n'
    sg += '\t\t}\n\t}\n}\n'
    wr('common/scripted_guis/TFRKPHN_sc_scripted_guis.txt', sg)
    dm = HDR
    for lo, nm, mid, mods in STAGE:
        dm += f'{mid} = {{\n\ticon = GFX_idea_TFRKPHN_sc\n' + ''.join(f'\t{k} = {v}\n' for k, v in mods.items()) + '}\n'
    wr('common/dynamic_modifiers/TFRKPHN_sc_dynamic_modifiers.txt', dm)
    ef = HDR + 'TFRKPHN_sc_refresh = {\n\tclamp_variable = { var = TFRKPHN_sc min = 0 max = 100 }\n'
    ef += '\tset_variable = { TFRKPHN_sc_f = TFRKPHN_sc }\n\tdivide_variable = { TFRKPHN_sc_f = 10 }\n\tround_variable = TFRKPHN_sc_f\n\tadd_to_variable = { TFRKPHN_sc_f = 1 }\n'
    for _, _, mid, _ in STAGE: ef += f'\tif = {{ limit = {{ has_dynamic_modifier = {{ modifier = {mid} }} }} remove_dynamic_modifier = {{ modifier = {mid} }} }}\n'
    for i in range(len(STAGE) - 1, -1, -1):
        lo, nm, mid, _ = STAGE[i]
        kw = 'if' if i == len(STAGE) - 1 else ('else' if i == 0 else 'else_if')
        lim = '' if i == 0 else f'limit = {{ check_variable = {{ TFRKPHN_sc > {lo} }} }} '
        ef += f'\t{kw} = {{ {lim}add_dynamic_modifier = {{ modifier = {mid} }} }}\n'
    ef += '}\n'
    wr('common/scripted_effects/TFRKPHN_sc_scripted_effects.txt', ef)
    vis = 'has_country_flag = TFRKPHN_e21_sim_pres has_focus_tree = TFRKPHN_sim_tree'
    wr('common/on_actions/TFRKPHN_sc_on_actions.txt', HDR + 'on_actions = {\n\ton_daily_KOR = {\n\t\teffect = {\n'
       f'\t\t\tif = {{ limit = {{ {vis} NOT = {{ has_country_flag = TFRKPHN_sc_init }} }} set_country_flag = TFRKPHN_sc_init set_variable = {{ TFRKPHN_sc = 50 }} TFRKPHN_sc_refresh = yes }}\n'
       f'\t\t\tif = {{ limit = {{ has_country_flag = TFRKPHN_sc_init NOT = {{ {vis} }} }} clr_country_flag = TFRKPHN_sc_init ' + ' '.join(f'remove_dynamic_modifier = {{ modifier = {m} }}' for _, _, m, _ in STAGE) + ' }\n'
       f'\t\t\tif = {{ limit = {{ has_country_flag = TFRKPHN_sc_init NOT = {{ has_country_flag = TFRKPHN_sc_tick }} }}\n'
       '\t\t\t\tset_country_flag = { flag = TFRKPHN_sc_tick days = 30 value = 1 }\n'
       '\t\t\t\tadd_to_variable = { TFRKPHN_sc = -4 }\n'
       '\t\t\t\tif = { limit = { check_variable = { TFRKPHN_sc > 74.5 } } add_to_variable = { TFRKPHN_sim_people = 3 } clamp_variable = { var = TFRKPHN_sim_people min = 0 max = 100 } }\n'
       '\t\t\t\tTFRKPHN_sc_refresh = yes\n\t\t\t}\n\t\t}\n\t}\n}\n')
    wr('common/decisions/categories/TFRKPHN_sc_category.txt', HDR + 'TFRKPHN_sc_category = {\n\ticon = generic_political_actions\n\tpriority = 231\n\tscripted_gui = TFRKPHN_sc_gui\n\tvisible_when_empty = yes\n\tallowed = { original_tag = KOR }\n'
       f'\tvisible = {{ {vis} has_country_flag = TFRKPHN_sc_init }}\n}}\n')
    st = HDR + 'defined_text = {\n\tname = TFRKPHN_sc_stage\n'
    for i in range(len(STAGE) - 1, -1, -1):
        lo, nm, mid, _ = STAGE[i]
        st += (f'\ttext = {{ trigger = {{ check_variable = {{ TFRKPHN_sc > {lo} }} }} localization_key = TFRKPHN_sc_st{i+1} }}\n' if i else f'\ttext = {{ localization_key = TFRKPHN_sc_st{i+1} }}\n')
    wr('common/scripted_localisation/TFRKPHN_sc_scripted_localisation.txt', st + '}\n')
    col = ['§R', '§O', '§Y', '§G']
    def fx(m):
        nm = {'stability_factor': '안정도', 'political_power_factor': '정치력 획득', 'war_support_factor': '전쟁 지지도'}
        return ', '.join(f'{nm[k]} {"§G+" if v > 0 else "§R"}{round(v*100)}%§!' for k, v in m.items())
    tiers = '\\n'.join(f'{col[i]}{STAGE[i][1]}§! ({[0,25,50,75][i]}~{[24,49,74,100][i]}): {fx(STAGE[i][3])}' + (', 달마다 민중 지지도 §G+3§!' if i == 3 else '') for i in range(4))
    L = ['l_korean:', ' # [안내] 심상정 정부 결정 탭 「촛불」. tools/sim_candle/build.py 가 만든다.',
         ' TFRKPHN_sc_category:0 "촛불"',
         f' TFRKPHN_sc_category_desc:0 "이 정부는 광장에서 태어났습니다. 국회의 숫자가 모자랄 때 기댈 곳은 토요일 저녁 광장의 촛불입니다. 오른쪽 단추로 광장에 사람을 모으면 불길이 커지고, 불길의 크기에 따라 정부가 힘을 얻습니다. 촛불은 달마다 §R4§!씩 사그라듭니다.\\n\\n{tiers}"',
         ' TFRKPHN_sc_top:0 "촛불 §Y[?TFRKPHN_sc|0]§! / 100"',
         ' TFRKPHN_sc_stage_line:0 "[TFRKPHN_sc_stage]"',
         f' TFRKPHN_sc_candle_tt:0 "촛불 §Y[?TFRKPHN_sc|0]§!\\n\\n{tiers}\\n\\n달마다 §R4§!씩 사그라듭니다."']
    for i in range(4):
        L.append(f' TFRKPHN_sc_st{i+1}:0 "{col[i]}{STAGE[i][1]}§!"')
        L.append(f' {STAGE[i][2]}:0 "{STAGE[i][1]}"')
    for i, (nm, ef_, cond, cd, tt) in enumerate(BTN):
        L.append(f' TFRKPHN_sc_b{i+1}_name:0 "{nm}"')
        L.append(f' TFRKPHN_sc_b{i+1}_tt:0 "§Y{nm}§!\\n{tt}\\n다시 누르려면 §Y{cd}일§!을 기다려야 합니다."')
    wr('localisation/korean/TFRKPHN_sc_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    print('ok')
