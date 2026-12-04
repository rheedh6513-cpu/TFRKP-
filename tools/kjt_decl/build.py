# 김진태 사퇴 사건 7441 「시국특별선언」 (2026-12-04 사용자 "김진태 사퇴 이벤트 6.29선언 느낌으로", 그림은 사용자가 준 것).
# 몰락 엔딩 마지막 중점(ef6)이 끝나면 선언이 먼저 뜨고, 이어서 「걸어서」(7182)가 뜬다.
# 지어낸 말은 따옴표 없이 풀어 쓴다. 엔딩 글이라 합니다체. 다시 돌려도 된다 (# kjt_decl 표시).
import os, re
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
MARK = '# kjt_decl'
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
ID = 7441
TITLE = '시국특별선언'
OPT = '원고를 접는다.'
BODY = """새벽 속보가 나간 지 몇 시간 뒤인 오전 아홉 시, 모든 방송이 같은 화면으로 바뀌었습니다. 속보는 사임이라는 두 글자뿐이었고, 무엇을 내놓고 물러나는지는 아무도 몰랐습니다. 연단에 앉은 김진태는 원고를 두 손으로 쥐고 있었습니다. 넥타이는 전날과 같은 것이었습니다.

그는 국민 여러분이라는 말로 시작해 여덟 가지를 읽어 내려갔습니다. 대통령을 국민이 직접 뽑도록 헌법을 고친다. 선거는 올해 안에 치른다. 포격 뒤 잡혀간 의원과 시민을 모두 풀어 주고 빼앗긴 권리를 되돌린다. 외국 대리인 명단을 없앤다. 문을 닫은 신문과 방송이 다시 문을 열게 한다. 집회는 다시 신고만으로 열 수 있다. 청년 애국단은 해산한다. 여덟째 줄에서 그는 잠깐 숨을 골랐습니다. 그리고 이 일들이 끝나기를 기다리지 않고 오늘 대통령직에서 물러난다고 읽었습니다.

원고는 사 분짜리였습니다. 그는 한 번도 고개를 들지 않았고, 마지막 문장을 읽은 뒤 원고를 접어 안주머니에 넣었습니다. 질문은 받지 않았습니다.

광화문 전광판 아래에서 밤을 새운 사람들은 첫째 줄부터 소리를 죽였습니다. 직선제라는 말이 나오자 누군가는 울었고, 누군가는 옆 사람에게 방금 뭐라고 했느냐고 되물었습니다. 몇 달 전 대아대전 승전 행진이 지나간 바로 그 길이었습니다. 신문사들은 호외를 찍었습니다. 제목은 어느 신문이나 같았고, 사십 년 전 유월의 호외와도 거의 같았습니다.

여당 당사에서는 아무도 박수를 치지 않았습니다. 창밖의 함성이 회의실까지 올라왔습니다."""
def fix(s): return s.replace('"', '\\"').replace('\n', '\\n')
EV = f'''# [안내] 김진태 시국특별선언 (몰락 엔딩). tools/kjt_decl/build.py 가 만든다.
add_namespace = tfrkphn
country_event = {{
	id = tfrkphn.{ID}
	title = tfrkphn.{ID}.t
	desc = tfrkphn.{ID}.d
	picture = GFX_TFRKPHN_kjt_decl
	is_triggered_only = yes
	option = {{
		name = tfrkphn.{ID}.a
		hidden_effect = {{ country_event = {{ id = tfrkphn.7182 hours = 6 }} }}	# 이어서 「걸어서」
	}}
}}
'''
if __name__ == '__main__':
    im = Image.open(R + 'tools/kjt_decl/src.png').convert('RGB'); w, h = im.size
    top = 185; im.crop((0, top, w, top + w // 2)).resize((500, 250), Image.LANCZOS).save(R + 'gfx/event_pictures/TFRKPHN_kjt_decl.png')
    wr('events/TFRKPHN_kjt_decl_events.txt', EV)
    wr('interface/TFRKPHN_kjt_decl.gfx', 'spriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_kjt_decl" texturefile = "gfx/event_pictures/TFRKPHN_kjt_decl.png" }\n}\n')
    wr('localisation/korean/TFRKPHN_kjt_decl_l_korean.yml', f'l_korean:\n # [안내] 김진태 시국특별선언 (2026-12-04). tools/kjt_decl/build.py 가 만든다.\n tfrkphn.{ID}.t:0 "{TITLE}"\n tfrkphn.{ID}.d:0 "{fix(BODY)}"\n tfrkphn.{ID}.a:0 "{OPT}"\n', bom=True)
    p = 'common/national_focus/TFRKPHN_cho_focus.txt'; t = open(R + p, encoding='utf-8-sig').read()
    if MARK not in t:
        m = re.search(r'\n\t\tid = TFRKPHN_cho_ef6\n', t); e = t.find('\n\tfocus = {', m.end()); e = len(t) if e < 0 else e
        blk = t[m.start():e]
        a = '\t\t\thidden_effect = { country_event = { id = tfrkphn.7182 hours = 6 } }'; assert blk.count(a) == 1
        blk = blk.replace(a, f'\t\t\thidden_effect = {{ country_event = {{ id = tfrkphn.{ID} hours = 6 }} }}\t{MARK} 시국특별선언이 먼저, 그 뒤에 7182')
        wr(p, t[:m.start()] + blk + t[e:])
    print('ok', len(BODY.replace('\n', '')))

import subprocess, sys as _sys
def _filter(paths): subprocess.run([_sys.executable, R + 'tools/event_filter.py', '--force'] + [R + p for p in paths], check=True)  # 사용자 이벤트 사진 필터 (그림_규칙)
_filter(['gfx/event_pictures/TFRKPHN_kjt_decl.png'])
