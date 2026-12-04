# [안내] 이벤트 사진 필터 (사용자 2026-12-02 23시 03분 "이벤트 사진용 필터 전부 적용, 앞으로도").
# tools/event_filter.png(500x250, 반투명 겹침)를 사진 위에 얹는다. 16칸 애니메이션은 칸마다 얹는다.
# 한 번 얹은 파일은 tools/event_filter_done.txt에 적어 두 번 얹지 않는다.
# 쓰는 법: python3 tools/event_filter.py            (gfx/event_pictures 아래 500x250과 애니메이션 전부)
#          python3 tools/event_filter.py 파일...    (새 사진만)
#          python3 tools/event_filter.py --force 파일... (방금 다시 만든 사진: 목록에서 빼고 다시 얹는다)
import os, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIL = Image.open(os.path.join(ROOT, 'tools/event_filter.png')).convert('RGBA')
DONE = os.path.join(ROOT, 'tools/event_filter_done.txt')
done = set(open(DONE, encoding='utf-8').read().split()) if os.path.exists(DONE) else set()

def apply(path):
    rel = os.path.relpath(os.path.abspath(path), ROOT).replace(os.sep, '/')
    if rel in done:
        return 'skip'
    im = Image.open(path)
    w, h = im.size
    if h != 250 or w % 500:
        return 'size'
    alpha = im.getchannel('A') if im.mode in ('RGBA', 'LA') or 'transparency' in im.info else None
    base = im.convert('RGBA')
    for x in range(0, w, 500):
        tile = base.crop((x, 0, x + 500, 250))
        base.paste(Image.alpha_composite(tile, FIL), (x, 0))
    if alpha is not None:
        base.putalpha(alpha)
        base.save(path, optimize=True)
    else:
        base.convert('RGB').save(path, optimize=True)
    done.add(rel)
    return 'ok'

if __name__ == '__main__':
    files = sys.argv[1:]
    if files and files[0] == '--force':
        files = files[1:]
        for f in files: done.discard(os.path.relpath(os.path.abspath(f), ROOT).replace(os.sep, '/'))
    if not files:
        for d, _, fs in os.walk(os.path.join(ROOT, 'gfx/event_pictures')):
            files += [os.path.join(d, f) for f in fs if f.lower().endswith('.png')]
    from collections import Counter
    c = Counter(apply(f) for f in sorted(files))
    open(DONE, 'w', encoding='utf-8').write('\n'.join(sorted(done)) + '\n')
    print(dict(c))
