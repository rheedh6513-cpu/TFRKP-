# [안내] 삼김 세 정부의 비서실장을 정무 고문 칸에 앉힌다 (사용자 2026-12-09 14시 56분, 김용진·김학용 사진).
#  김부겸 정부 우상호, 김동연 정부 김용진, 김무성 정부 김학용. 안철수 루트 이태규와 같은 방식 (political_advisor, 비용 0, 내각이 설 때 바로 들인다).
#  초상화: tools/ahn_cab/build.py, 카드: tools/cab_card.py. 다시 돌려도 된다 (# sk_cos 줄을 지우고 다시 넣는다).
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
P = [  # (정부, 이름 키, 한글 이름, 특성, 설명)
 ('kbg', 'woo_sang_ho', '우상호', 'silent_workhorse',
  '§Y대통령 비서실장§!\n\n1962년 강원도 철원에서 태어났습니다. 연세대학교 총학생회장으로 1987년 6월 항쟁 때 학생 운동을 이끌었습니다.\n\n서울 서대문갑에서 네 번 국회의원이 됐고 원내대표와 비상대책위원장을 지냈습니다.\n\n김부겸 정부에서는 개혁의 속도를 두고 매일 밤 집무실 문을 두드리는 사람입니다.'),
 ('kdy', 'kim_yong_jin', '김용진', 'silent_workhorse',
  '§Y대통령 비서실장§!\n\n경기도 이천에서 태어나 세광고와 성균관대를 나왔습니다. 1986년 행정고시에 붙어 기획재정부에서 예산과 공공정책을 맡았고 대변인을 지냈습니다.\n\n한국동서발전 사장을 거쳐 2017년 기획재정부 제2차관이 되어 경제부총리 김동연과 호흡을 맞췄습니다. 그 뒤 국민연금공단 이사장을 지냈고, 2022년 김동연의 경기도지사 선거에서 후보 비서실장을 맡았습니다.\n\n김동연 정부에서는 장부를 대통령만큼 오래 들여다보는 사람입니다.'),
 ('kms', 'kim_hak_yong', '김학용', 'silent_workhorse',
  '§Y대통령 비서실장§!\n\n경기도 안성 사람입니다. 1995년부터 경기도의원을 세 번 지냈고, 안성에서 세 번 국회의원이 됐습니다.\n\n2014년 김무성이 새누리당 대표가 되자 대표 비서실장을 맡았습니다. 김무성은 그를 자기 오른팔이라고 불렀습니다. 국회에서 환경노동위원장과 국방위원장을 지냈습니다.\n\n김무성 정부에서는 서류를 들고 가장 먼저 국회로 달려가는 사람입니다.'),
]
GOV = {'kbg': 'TFRKPHN_sk_kbg_cabinet_set', 'kdy': 'TFRKPHN_sk_kdy_cabinet_set', 'kms': 'TFRKPHN_sk_kms_cabinet_set'}
def esc(t): return t.replace('"', '\\"').replace('\n', '\\n')
ch = '# [안내] 삼김 세 정부 비서실장 (정무 고문). tools/sk_pics/cos.py 가 만든다.\ncharacters = {\n'
loc = ['l_korean:', ' # [안내] tools/sk_pics/cos.py 가 만든다.']
gfx = '# [안내] tools/sk_pics/cos.py 가 만든다.\nspriteTypes = {\n'
for g, k, nm, tr, d in P:
    c = f'KOR_TFRKPHN_{k}_char'
    ch += (f'\t{c} = {{\n\t\tname = {c}\n\t\tportraits = {{ civilian = {{ large = GFX_portrait_TFRKPHN_{k} small = GFX_idea_TFRKPHN_{k} }} }}\n'
           f'\t\tadvisor = {{\n\t\t\tslot = political_advisor\n\t\t\tidea_token = TFRKPHN_sk_cos_{g}\n\t\t\tdesc = {c}_desc\n'
           f'\t\t\tallowed = {{ original_tag = KOR has_country_flag = {GOV[g]} }}\n\t\t\tcost = 0\n\t\t\ttraits = {{ {tr} }}\n\t\t\tai_will_do = {{ factor = 1 }}\n\t\t}}\n\t}}\n')
    loc += [f' {c}:0 "{nm}"', f' {c}_desc:0 "{esc(d)}"', f' TFRKPHN_sk_cos_{g}:0 "{nm}"']
    gfx += f'\tspriteType = {{ name = "GFX_portrait_TFRKPHN_{k}" texturefile = "gfx/leaders/KOR/TFRKPHN_{k}.png" }}\n'
open(R + 'common/characters/TFRKPHN_sk_cos_characters.txt', 'w', encoding='utf-8', newline='\n').write(ch + '}\n')
open(R + 'localisation/korean/TFRKPHN_sk_cos_l_korean.yml', 'w', encoding='utf-8-sig', newline='\n').write('\n'.join(loc) + '\n')
open(R + 'interface/TFRKPHN_sk_cos.gfx', 'w', encoding='utf-8', newline='\n').write(gfx + '}\n')
p = R + 'common/scripted_effects/TFRKPHN_samkim_cabinet_scripted_effects.txt'
s = ''.join(l for l in open(p, encoding='utf-8').read().splitlines(True) if '# sk_cos' not in l)
for g, k, nm, tr, d in P:
    a = f'\t\tset_country_flag = TFRKPHN_sk_{g}_cabinet_set\n'
    assert s.count(a) == 1
    s = s.replace(a, a + f'\t\tif = {{ limit = {{ NOT = {{ has_character = KOR_TFRKPHN_{k}_char }} }} recruit_character = KOR_TFRKPHN_{k}_char }}\t# sk_cos\n'
                  f'\t\tactivate_advisor = TFRKPHN_sk_cos_{g}\t# sk_cos 비서실장 {nm}\n')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ok')
