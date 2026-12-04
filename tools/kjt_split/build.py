# 탈당계 사건 7279에 사용자가 준 사진을 붙이고, 경남도의회 탈당 회견 문단을 더한다 (2026-12-04 "여당내 탈당 이벤트와 사진").
# 글은 11-z 파일로 덮는다 (end_hamnida 9-z 본을 바탕으로 문단 하나 추가). 다시 돌려도 된다.
import os
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
ID = 7279
PARAS = [
 "행진이 있은 날 밤 여당 의원 한 사람이 당사에 탈당계를 냈습니다. 조원진이 원외 정당을 이끌던 시절부터 함께해 온 사람이었습니다. 천막에서 잠을 잤고 광장 연단에도 올랐으며 새 헌법의 조문을 직접 썼습니다. 탈당계를 쓰기 직전에도 그 헌법을 한 번 더 읽어 보았다고 했습니다.",
 "기자들 앞에서 말은 길지 않았습니다. 패전의 책임을 묻겠다고 정치를 시작했고 그 뜻은 지금도 옳다고 믿는다고 밝혔습니다. 다만 개표 화면에 뜬 140이라는 숫자는 자기가 만든 헌법으로도 설명할 길이 없다고 털어놓았습니다.",
 "새벽까지 여당 의원 절반이 같은 서류를 냈습니다. 몇은 눈물을 보였고 몇은 당사 앞에서 지지자들에게 욕을 먹었습니다. 애국단 출신 청년 당원 하나가 탈당계를 내고 나오는 의원의 소매를 붙잡고 놓지 않자, 의원은 그 손을 한참 감싸 쥐고 있다가 천천히 떼어 냈습니다.",
 "이튿날 오전에는 창원의 경남도의회 브리핑룸에서 여당 도의원 일곱 명이 나란히 섰습니다. 그들은 한 장짜리 성명서를 나누어 들고 한 단락씩 돌아가며 읽었습니다. 뒤에는 시민단체가 전날 걸어 둔 퇴진 요구 현수막이 그대로 붙어 있었지만 아무도 떼자고 하지 않았습니다. 성명서는 오늘부로 당을 떠난다는 문장으로 끝났습니다. 그날 하루 동안 부산과 대구, 울산의 시의회에서도 같은 회견이 이어졌습니다.",
 "대통령은 탈당자 명단을 넘겨받았습니다. 명단에서 함께 검사 생활을 했던 후배의 이름을 찾아냈지만 전화를 걸지는 않았습니다. 그날 아침 대통령실 대변인은 정례 브리핑을 취소했습니다.",
]
if __name__ == '__main__':
    im = Image.open(R + 'tools/kjt_split/src.png').convert('RGB'); w, h = im.size
    top = 20; ch = w // 2
    im.crop((0, top, w, top + ch)).resize((500, 250), Image.LANCZOS).save(R + 'gfx/event_pictures/TFRKPHN_kjt_split.png')
    open(R + 'interface/TFRKPHN_kjt_split.gfx', 'w', encoding='utf-8', newline='\n').write(
        'spriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_kjt_split" texturefile = "gfx/event_pictures/TFRKPHN_kjt_split.png" }\n}\n')
    p = 'events/TFRKPHN_end_trees_events.txt'; t = open(R + p, encoding='utf-8-sig', newline='').read()
    t2 = t.replace('picture = GFX_TFRKPHN_ph_7279', 'picture = GFX_TFRKPHN_kjt_split')
    if t2 != t: open(R + p, 'w', encoding='utf-8', newline='').write(t2)
    body = '\\n\\n'.join(PARAS)
    open(R + 'localisation/korean/replace/zzzzzzzzzzz_TFRKPHN_kjt_split_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write(
        f'l_korean:\n # [안내] 탈당계 사건 글 (경남도의회 회견 문단 추가). tools/kjt_split/build.py 가 만든다.\n tfrkphn.{ID}.d:0 "{body}"\n')
    # 정권 무너짐(kjt_fall_path)에서만 뜨게: ef2 보상에 조건을 건다.
    p = 'common/national_focus/TFRKPHN_cho_focus.txt'; t = open(R + p, encoding='utf-8-sig', newline='').read()
    a = 'hidden_effect = { country_event = { id = tfrkphn.7279 hours = 6 } }'
    b = 'if = { limit = { has_country_flag = TFRKPHN_kjt_fall_path } hidden_effect = { country_event = { id = tfrkphn.7279 hours = 6 } } }\t# kjt_split 무너짐에서만'
    if b not in t:
        assert t.count(a) == 1; t = t.replace(a, b); open(R + p, 'w', encoding='utf-8', newline='').write(t)
    print('ok', len(''.join(PARAS)))

import subprocess, sys as _sys
def _filter(paths): subprocess.run([_sys.executable, R + 'tools/event_filter.py', '--force'] + [R + p for p in paths], check=True)  # 사용자 이벤트 사진 필터 (그림_규칙)
_filter(['gfx/event_pictures/TFRKPHN_kjt_split.png'])
