# 홍문표: 인물, 초상화, 총리 카드, 약력 (2026-12-04 사용자 "정진석말고 홍문표", "홍문표로가고").
# 사진: tools/hmp/photo.png 가 있으면 그걸로, 없으면 임시 그림. 사진을 넣고 다시 돌리면 그림만 바뀐다.
import os
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def wr(p, s, bom=False):
    os.makedirs(os.path.dirname(R + p), exist_ok=True)
    open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'

def placeholder(w, h):
    im = Image.new('RGB', (w, h), (58, 62, 70)); d = ImageDraw.Draw(im)
    cx = w // 2; r = int(w * 0.2)
    d.ellipse((cx - r, int(h * 0.22), cx + r, int(h * 0.22) + 2 * r), fill=(120, 126, 136))
    d.rounded_rectangle((cx - int(w * 0.38), int(h * 0.58), cx + int(w * 0.38), h + 20), radius=int(w * 0.2), fill=(120, 126, 136))
    if w > 100:
        f = ImageFont.truetype(FONT, 22); t = '홍문표'
        tw = d.textlength(t, font=f); d.text(((w - tw) / 2, h - 34), t, font=f, fill=(235, 235, 235))
    return im

def stylize():
    # 사용자 사진(초록 배경)을 다른 지도자 초상화처럼 보라 배경과 가로줄로 바꾼다
    import numpy as np, colorsys
    src = R + 'tools/hmp/src_photo.png'
    if not os.path.exists(src): return
    im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(float) / 255
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    gness = g - np.maximum(r, b)                       # 초록 정도
    alpha = np.clip(1 - (gness - 0.12) / 0.18, 0, 1)    # 0: 배경, 1: 사람
    # 가장자리 초록 번짐 빼기
    g2 = np.minimum(g, np.maximum(r, b) + 0.02); a2 = np.stack([r, np.where(alpha < 1, g2, g), b], -1)
    H, W = alpha.shape
    yy, xx = np.mgrid[0:H, 0:W]
    t = yy / H; lx = xx / W
    top = np.array([0.42, 0.34, 0.54]); bot = np.array([0.33, 0.25, 0.43])
    bg = top * (1 - t)[..., None] + bot * t[..., None]
    bg = bg + (0.25 * np.clip(lx - 0.6, 0, 1))[..., None] * np.array([1.0, 1.0, 1.0])   # 오른쪽이 밝다
    out = a2 * alpha[..., None] + bg * (1 - alpha[..., None])
    line = (yy // max(1, H // 210 * 2)) % 2 == 0
    out = out * np.where(line, 1.0, 0.93)[..., None]
    Image.fromarray((np.clip(out, 0, 1) * 255).astype('uint8')).save(R + 'tools/hmp/photo.png')

def face(w, h, zoom=1.0):
    p = R + 'tools/hmp/photo.png'
    if not os.path.exists(p): return placeholder(w, h)
    im = Image.open(p).convert('RGB'); W, H = im.size
    if zoom != 1.0:
        cw = int(W / zoom); im = im.crop(((W - cw) // 2, int(H * 0.05), (W - cw) // 2 + cw, H)); W, H = im.size
    # 세로 w:h 비율로 위쪽 가운데를 자른다
    if W / H > w / h: nw = int(H * w / h); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
    else:
        nh = int(W * h / w); top = int(H * 0.04); im = im.crop((0, top, W, top + nh))
    return im.resize((w, h), Image.LANCZOS)

def build_images():
    import importlib.util as _iuf; _spf = _iuf.spec_from_file_location('portrait_frame', R + 'tools/portrait_frame.py'); _pf = _iuf.module_from_spec(_spf); _spf.loader.exec_module(_pf)	# 본편 비율 (tools/portrait_frame.py)
    _fr = _pf.frame(Image.open(R + 'tools/hmp/photo.png')) if os.path.exists(R + 'tools/hmp/photo.png') else None
    (_fr or face(156, 210)).save(R + 'gfx/leaders/KOR/TFRKPHN_hong_moon_pyo.png')
    import importlib.util as _iu2; _sf = _iu2.spec_from_file_location('skin_fix', R + 'tools/skin_fix.py'); _skin = _iu2.module_from_spec(_sf); _sf.loader.exec_module(_skin)	# 피부색 맞추기 (tools/skin_fix.py)
    _skin.fix(R + 'gfx/leaders/KOR/TFRKPHN_hong_moon_pyo.png')
    # 총리 카드: 같은 액자를 쓰는 카드들에서 사진 자리(행마다 왼쪽 끝~오른쪽 끝)를 구해 그 안만 바꾼다
    import numpy as np, glob
    ref = np.asarray(Image.open(R + 'gfx/interface/ideas/TFRKPHN_chung_jin_suk.png').convert('RGBA')).astype(int)
    ring = np.zeros(ref.shape[:2], bool); ring[:5] = ring[-5:] = True; ring[:, :5] = ring[:, -5:] = True
    same = []
    for f in glob.glob(R + 'gfx/interface/ideas/TFRKPHN_*.png'):
        if 'hong_moon_pyo' in f: continue
        x = np.asarray(Image.open(f).convert('RGBA')).astype(int)
        if x.shape == ref.shape and np.abs(x - ref)[ring].mean() < 1: same.append(x)
    m = np.stack(same)[..., :3].std(0).mean(-1) > 8
    rows = [y for y in range(m.shape[0]) if m[y].sum() > 20]
    y0, y1 = rows[0], rows[-1] + 1
    xs0 = min(np.where(m[y])[0].min() for y in rows); xs1 = max(np.where(m[y])[0].max() for y in rows) + 1
    inner = np.asarray(face(xs1 - xs0, y1 - y0, zoom=1.35).convert('RGBA')).astype(int)
    out = ref.copy()
    for y in rows:
        xx = np.where(m[y])[0]; a0, a1 = xx.min(), xx.max() + 1
        out[y, a0:a1] = inner[y - y0, a0 - xs0:a1 - xs0]
    Image.fromarray(out.astype('uint8'), 'RGBA').save(R + 'gfx/interface/ideas/TFRKPHN_hong_moon_pyo.png')

GFX = '''spriteTypes = {
	spriteType = { name = "GFX_portrait_TFRKPHN_hong_moon_pyo" texturefile = "gfx/leaders/KOR/TFRKPHN_hong_moon_pyo.png" }
	spriteType = { name = "GFX_idea_TFRKPHN_hong_moon_pyo" texturefile = "gfx/interface/ideas/TFRKPHN_hong_moon_pyo.png" }
}
'''
CHAR = '''# [안내] 홍문표. tools/hmp/person.py 가 만든다.
characters = {
	KOR_TFRKPHN_hong_moon_pyo_char = {
		name = KOR_TFRKPHN_hong_moon_pyo_char
		portraits = { civilian = { large = GFX_portrait_TFRKPHN_hong_moon_pyo small = GFX_idea_TFRKPHN_hong_moon_pyo } }
	}
}
'''
IDEAS = '''# [안내] 홍문표 국무총리 (이인제 사표 뒤). tools/hmp/person.py 가 만든다.
ideas = {
	head_minister = {
		TFRKPHN_hong_moon_pyo_HM = {
			picture = TFRKPHN_hong_moon_pyo
			allowed = { original_tag = KOR }
			allowed_to_remove = { head_minister_trigger = yes }
			available = { }
			visible = { has_idea = TFRKPHN_hong_moon_pyo_HM }
			traits = {
				KOR_faction_PPP
				TFRKPHN_trait_hmp_farm
			}
		}
	}
}
'''
TRAIT = '''# [안내] 홍문표 특성. tools/hmp/person.py 가 만든다.
leader_traits = {
	# 홍문표 (국무총리): 농어촌공사 사장, 농해수위
	TFRKPHN_trait_hmp_farm = {
		random = no
		stability_factor = 0.04
		consumer_goods_factor = -0.02
	}
	# 홍문표 (대통령)
	TFRKPHN_trait_leader_hmp = {
		random = no
		stability_factor = 0.08
		political_power_factor = 0.20
		consumer_goods_factor = -0.03
		production_speed_buildings_factor = 0.03
		ai_will_do = { factor = 1 }
	}
}
'''
BIO_HM = ('출생: 1947년 대한민국 충청남도 홍성\\n\\n이력: 대한민국의 국무총리\\n'
  '홍문표는 고향 홍성과 예산을 지역구로 네 번 국회의원에 당선되었습니다. 제17대 국회에서 처음 의원이 되었고, 제18대 총선에서 떨어진 뒤 2008년부터 2011년까지 한국농어촌공사 사장을 지냈습니다. '
  '제19대부터 제21대까지 내리 당선되었고, 국회의원으로 일한 시간의 대부분을 농림축산식품해양수산위원회에서 보냈습니다. 2021년에는 국민의힘 당대표 경선에 나섰습니다.\\n\\n'
  '그를 아는 사람들은 그가 큰 그림을 그리는 사람이 아니라 예산서를 끝까지 읽는 사람이라고 말합니다.')
BIO_ACT = ('§Y대행§!\\n\\n홍문표는 탄핵소추된 홍준표 대통령의 권한을 대행하는 국무총리입니다.\\n\\n'
  '1947년 충청남도 홍성에서 태어났습니다. 2004년 제17대 총선에서 고향 홍성과 예산을 지역구로 처음 국회에 들어갔습니다. 2008년 제18대 총선에서 떨어진 뒤 2011년까지 한국농어촌공사 사장을 지냈고, 2012년 국회로 돌아와 제21대까지 내리 당선돼 4선 의원이 되었습니다. 의원 생활의 대부분을 농림축산식품해양수산위원회에서 보냈고, 2021년에는 국민의힘 당대표 경선에 나섰습니다.\\n\\n'
  '대통령과 갈라선 이인제 총리가 사표를 던지고 나가자 그 자리를 넘겨받았습니다. 몇 달 뒤 국회가 대통령 탄핵소추안을 가결하면서 그는 헌법에 따라 대통령의 권한을 대행하게 됐습니다.\\n\\n'
  '그는 대통령이 앉던 자리에 앉지 않습니다. 선거를 공정하게 치르고, 흔들리는 정부를 다음 사람에게 넘기는 것이 권한대행의 일이라고 그는 말합니다.')
BIO_PRES = ('§Y끝까지 들고 가는 사람§!\\n\\n홍문표는 홍준표 대통령의 뒤를 이은 대한민국의 제21대 대통령입니다.\\n\\n'
  '1947년 충청남도 홍성에서 태어났습니다. 2004년 제17대 총선에서 고향 홍성과 예산을 지역구로 처음 국회에 들어갔습니다. 2008년 제18대 총선에서는 떨어졌고, 그해부터 2011년까지 한국농어촌공사 사장을 지내며 전국의 저수지와 간척지, 농업용수 사업을 맡았습니다.\\n\\n'
  '2012년 제19대 총선에서 국회로 돌아온 뒤 제20대와 제21대에서도 내리 당선돼 4선 의원이 되었습니다. 의원으로 일한 시간의 대부분을 농림축산식품해양수산위원회에서 보냈고, 쌀값과 수리시설, 어촌 문제를 오래 붙들었습니다. 2021년에는 국민의힘 당대표 경선에 나섰지만 이기지 못했습니다.\\n\\n'
  '홍준표 정부의 마지막 해, 대통령과 갈라선 이인제 총리가 사표를 던지고 나가자 그 자리를 넘겨받았습니다. 전쟁 빚을 갚는 일을 맡은 총리였고, 이인제가 남기고 간 서류철도 그때 함께 받았습니다. 2027년 전당대회에서 이인제 대신 후보가 되었고 대선에서 이겼습니다. 취임할 때 여든 살로, 역대 가장 나이 많은 대통령입니다.\\n\\n'
  '그를 대권 주자로 꼽은 사람은 많지 않았고, 화려한 연설가도 아니었습니다. 그를 아는 사람들은 대신 그가 맡은 일을 끝까지 들고 간다고 말합니다. 취임하던 날 그의 책상에는 전임 대통령이 서랍에 남긴 것과 전임 총리의 서류철이 함께 놓여 있었습니다.')
LOC = ('l_korean:\n # [안내] 홍문표. tools/hmp/person.py 가 만든다.\n'
  f' KOR_TFRKPHN_hong_moon_pyo_char:0 "홍문표"\n TFRKPHN_hong_moon_pyo_HM:0 "홍문표"\n TFRKPHN_hong_moon_pyo_HM_desc:0 "{BIO_HM}"\n'
  f' TFRKPHN_hmp_acting_desc:0 "{BIO_ACT}"\n TFRKPHN_hmp_pres_desc:0 "{BIO_PRES}"\n'
  ' TFRKPHN_trait_hmp_farm:0 "들녘의 예산통"\n TFRKPHN_trait_leader_hmp:0 "끝까지 들고 가는 사람"\n')
if __name__ == '__main__':
    stylize()
    build_images()
    wr('interface/TFRKPHN_hmp.gfx', GFX)
    wr('common/characters/TFRKPHN_hmp_characters.txt', CHAR)
    wr('common/ideas/TFRKPHN_hmp_ideas.txt', IDEAS)
    wr('common/country_leader/TFRKPHN_hmp_traits.txt', TRAIT)
    wr('localisation/korean/TFRKPHN_hmp_person_l_korean.yml', LOC, bom=True)
    print('ok', 'photo' if os.path.exists(R + 'tools/hmp/photo.png') else 'placeholder')
