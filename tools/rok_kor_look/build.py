# 위원회(ROK)가 한국(KOR)의 연구 그림과 장비 이름을 그대로 쓰게 한다 (사용자 2026-12-06 20시 38분).
# HOI4 는 GFX_<태그>_<기술>_medium, <태그>_<장비> 순서로 찾으므로 KP 의 KOR 것을 ROK 이름으로 한 벌 더 등록한다.
# 그림 파일 자체는 KP 모드 안의 것을 그대로 가리킨다. 원본은 KP 사본(스크래치패드 kp/) 에서 읽는다.
import os, re, sys, glob
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
KP = sys.argv[1] if len(sys.argv) > 1 else '/tmp/claude-0/-home-claude/055f542b-8f03-5118-8c48-a2ad76f47cfc/scratchpad/kp'

# ---- 그림: KP 기술 gfx 의 GFX_KOR_* 를 GFX_ROK_* 로 ----
src = open(f'{KP}/interface/TFPKP_Technologies.gfx', encoding='utf-8-sig', errors='ignore').read()
blocks = re.findall(r'(?is)spriteType\s*=\s*\{(?:[^{}]|\{[^{}]*\})*\}', src)
out, techs = [], set()
for b in blocks:
    m = re.search(r'name\s*=\s*"GFX_KOR_([^"]+)"', b)
    if not m: continue
    out.append('\t' + b.replace('"GFX_KOR_', '"GFX_ROK_'))
    techs.add(re.sub(r'_(medium|small)$', '', m.group(1)))
open(R + 'interface/TFRKPHN_rok_kor_tech.gfx', 'w', encoding='utf-8', newline='\n').write(
    '# [안내] 위원회(ROK)가 한국 연구 그림을 그대로 쓴다. tools/rok_kor_look/build.py 가 만든다.\nspriteTypes = {\n' + '\n'.join(out) + '\n}\n')

# ---- 이름: KP 한국어 글의 KOR_<장비> 를 ROK_<장비> 로 (replace 폴더가 이긴다) ----
EQ = re.compile(r'equipment|hull|airframe|chassis|helicopter', re.I)
SKIP = re.compile(r'export|_tt$|decision|focus|idea|flag|_cat', re.I)
files = sorted(glob.glob(f'{KP}/localisation/korean/**/*.yml', recursive=True), key=lambda f: ('/replace/' in f, f))
D = {}
for f in files:
    for line in open(f, encoding='utf-8-sig', errors='ignore'):
        m = re.match(r'\s*KOR_([A-Za-z0-9_]+):\d*\s*(".*")\s*$', line)
        if not m: continue
        k = m.group(1)
        base = re.sub(r'_(desc|short)$', '', k)
        if (EQ.search(k) or base in techs) and not SKIP.search(k):
            D['ROK_' + k] = m.group(2)
lines = ['l_korean:', ' # [안내] 위원회(ROK)가 한국 장비 이름을 그대로 쓴다. tools/rok_kor_look/build.py 가 만든다.'] + [f' {k}:0 {v}' for k, v in sorted(D.items())]
open(R + 'localisation/korean/TFRKPHN_rok_kor_equip_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(lines) + '\n')
print('sprites', len(out), 'loc', len(D))

# ---- 음성: TFR sound/KOR_vo.asset 의 묶음을 ROK 이름으로 (소리 파일은 TFR 의 KOR_* 를 그대로 가리킨다) ----
VO = {
 'infantry_idle': ['idle_00%d' % i for i in range(1, 4)],
 'infantry_neutral_combat': ['Neutral_%03d' % i for i in range(1, 12)],
 'infantry_positive_combat': ['Positive_%03d' % i for i in range(1, 6)],
 'infantry_move_out': ['Moving_%03d' % i for i in range(1, 7)],
 'infantry_retreat': ['Retreat_%03d' % i for i in range(1, 8)],
}
a = ['# [안내] 위원회(ROK)가 한국 원본 음성을 그대로 쓴다. TFR sound/KOR_vo.asset 과 같은 구성. tools/rok_kor_look/build.py 가 만든다.',
     'category =\n{\n\tname = "Voices"\n\tsoundeffects = {\n' + ''.join(f'\t\tROK_{k}\n' for k in VO) + '\t}\n}\n']
for k, snd in VO.items():
    a.append('soundeffect =\n{\n\tname = "ROK_%s"\n\tsounds = {\n%s\t}\n\tmax_audible = %d\n\tmax_audible_behaviour = fail\n\tvolume = 0.60\n'
             '\tvolume_random_offset = { 0.0 -0.15 }\n\tplaybackrate_random_offset = { 0.0 -0.15 }\n}\n'
             % (k, ''.join(f'\t\tsound = KOR_{s}\n' for s in snd), len(snd)))
os.makedirs(R + 'sound', exist_ok=True)
open(R + 'sound/TFRKPHN_ROK_vo.asset', 'w', encoding='utf-8', newline='\n').write('\n'.join(a))
print('voice', len(VO))
