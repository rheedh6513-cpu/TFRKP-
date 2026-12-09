# -*- coding: utf-8 -*-
# [안내] 2027 대선에서 조원진이 이긴 입구(중립, 패전)를 탄핵 쪽 우공 트리에 합친다 (사용자 2026-12-09 19시 39분 "가로").
#  - 2027 입구 효과: 6개짜리 트리 대신 TFRKPHN_cho_tree 를 불러오고 TFRKPHN_e21_cho, TFRKPHN_cho27 을 세운다. 조원진 내각, 보수 정신.
#  - 국회 해산(09), 여의도 진입(10), 무력 시위(11)는 이 입구에서 숨긴다. 국회 포격 장면 자체는 건드리지 않는다.
#  - 대신 x1 「국민에게 묻는다」 -> x2 「헌법재판소 앞의 두 줄」 -> x3 「두 번째 헌법」 (헌법 제72조 국민투표로 국회를 건너뛴 개헌)
#    x3 은 새 헌법(12) 자리를 맡아, 12 뒤의 가지(건국절, 불하, 연임, 응징, 참전 용사, 천막 국무회의 ...)가 그대로 열린다.
#  - 포격을 전제로 쓴 문장이 있는 뒤쪽 사건은 이 입구에서만 문장을 바꾼 설명(.d27)을 쓴다.
#  글은 Claude가 쓴 해라체(사건)와 합니다체(중점 설명).
import os, re, glob
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
def esc(t): return t.replace('「', '"').replace('」', '"').replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
HDR = '# [안내] 2027 조원진 입구를 우공 트리에 합친다. tools/cho27/build.py 가 만든다.\n'
F = 'TFRKPHN_cho27'

EV = {
 7682: ('국민에게 묻는다', 'GFX_TFRKPHN_hp_7682', '투표 날짜를 공고한다.', 'add_political_power = 50 add_stability = -0.03',
  '취임하고 한 해가 지나도록 국회는 대통령의 법안을 하나도 통과시키지 않았다. 거부권과 대통령령이 오가는 사이 예산은 석 달씩 묶였고, 장관 열두 명이 탄핵소추로 직무가 멈춘 채 해를 넘겼다. 광화문 천막에서 열린 토요일 국무회의에서 조원진은 국회를 거치지 않는 길을 꺼냈다.\n\n'
  '헌법 제72조는 대통령이 외교, 국방, 통일 그 밖에 국가 안위에 관한 중요 정책을 국민투표에 부칠 수 있다고 적고 있었다. 법무부는 패전 뒤의 나라를 다시 세우는 일이 바로 국가 안위에 관한 일이라는 의견서를 올렸다. 헌법학자들은 거의 한목소리로 그 조항으로는 헌법을 고칠 수 없다고 했다. 헌법을 고치려면 국회 재적 3분의 2의 의결이 먼저라는 것은 법대 일 학년 교과서 첫 장에 나오는 이야기였다.\n\n'
  '대통령실은 학자들과 다투지 않았다. 대신 질문을 하나로 줄였다. 국회가 나라를 멈춰 세우는 지금의 헌법을 바꿀 것인가. 개헌안 본문은 투표용지에 넣지 않고 관보에 따로 실었다. 광장의 확성기는 그 한 줄을 하루에도 수십 번 읽었다.'),
 7683: ('헌법재판소 앞의 두 줄', 'GFX_TFRKPHN_hp_7683', '결정문을 기다린다.', 'add_stability = -0.03 add_war_support = 0.03',
  '야당 의원 백여 명이 국민투표 공고를 멈춰 달라며 헌법재판소에 권한쟁의 심판과 가처분을 냈다. 그날부터 재동 헌법재판소 앞 골목에는 천막이 두 줄로 섰다. 한 줄은 헌법을 지키라는 손팻말을, 다른 줄은 국민이 주인이라는 태극기를 들었다. 경찰은 두 줄 사이에 버스를 세웠다.\n\n'
  '재판관들은 출근길마다 두 줄 사이를 지나야 했다. 노란 완장을 찬 청년 애국단은 재판관의 차가 지날 때마다 국민투표라는 네 글자를 외쳤다. 재판소 누리집에는 하루 수만 건의 글이 올라왔고, 재판소는 끝내 게시판을 닫았다.\n\n'
  '가처분 결정은 공고된 투표일 이틀 전에야 나왔다. 기각이었다. 재판관들은 위헌인지는 본안에서 따로 판단하겠다고 했지만, 투표가 먼저 치러지고 나면 본안이 무슨 뜻을 갖는지는 아무도 말하지 않았다. 결정문이 읽히는 동안 골목 한쪽에서는 만세 소리가, 다른 쪽에서는 긴 침묵이 흘렀다. 그날 밤 두 줄의 천막 가운데 먼저 걷힌 것은 손팻말 쪽이었다.'),
 7684: ('두 번째 헌법', 'GFX_TFRKPHN_hp_7684', '관보에 싣는다.', 'add_political_power = 50 add_stability = 0.02',
  '투표율은 오십일 퍼센트였다. 야당은 투표 거부 운동을 벌였고 대도시 청년들 상당수가 그 말을 따랐다. 찬성은 칠십팔 퍼센트로 나왔다. 대통령실은 투표한 국민 열에 여덟이 새 헌법을 골랐다고 발표했고, 야당은 유권자 열에 넷만 찬성했다고 발표했다. 두 숫자는 모두 맞았다.\n\n'
  '새 헌법은 국회의 예산 심의 기간을 줄이고, 국회가 기한 안에 예산을 의결하지 않으면 정부안이 그대로 집행되게 했다. 장관 탄핵소추에는 재적 3분의 2가 필요해졌고, 대통령에게는 국회를 한 번 해산할 권한이 생겼다. 대통령 임기는 다섯 해 한 번으로 그대로 남았다. 새 헌법에 따른 총선이 같은 날 치러졌다.\n\n'
  '여의도에는 군인 한 명 들어오지 않았다. 본회의장 문은 열려 있었고, 야당 의원들은 그 안에서 새 헌법을 따를 수 없다는 결의문을 읽었다. 결의문은 관보에 실리지 않았다. 외국 신문들은 이 일을 두고 한참을 고민한 끝에 조용한 쿠데타라는 말을 골랐다.'),
}
FOC = [  # id, 이름, 설명, x, y, cost, 선행, 아이콘, 사건
 ('x1', '국민에게 묻는다', '국회를 거치지 않고 헌법 제72조의 국민투표로 헌법을 바꾸려 합니다. 학자들은 그 조항으로 헌법을 고칠 수 없다고 말합니다.', 11, 4, 3, 'TFRKPHN_cho_08', 'GFX_goal_generic_political_pressure', 7682),
 ('x2', '헌법재판소 앞의 두 줄', '야당이 헌법재판소에 국민투표를 멈춰 달라고 청구합니다. 재판소 앞 골목에 천막이 두 줄로 섭니다.', 11, 5, 3, 'TFRKPHN_cho_x1', 'GFX_goal_generic_scales', 7683),
 ('x3', '두 번째 헌법', '국회에 군대를 보내지 않고 새 헌법을 만듭니다. 이 중점은 새 헌법(포격 쪽)과 같은 자리를 맡아 뒤의 가지를 엽니다.', 10, 6, 5, 'TFRKPHN_cho_x2', 'GFX_goal_generic_national_unity', 7684),
]
# 이 입구에서 문장을 바꿔 쓸 뒤쪽 사건: (사건, [(찾을 말, 바꿀 말)])
D27 = {
 7285: [('포격과 탄핵 책임을 두고', '국회를 건너뛴 개헌과 패전 책임을 두고')],
 7395: [('서울에서 국회 돔이 그을린 지 넉 달째였기에', '서울에서 국회를 건너뛴 개헌 투표가 끝난 지 넉 달째였기에'), ('국회 포격을 두고', '국회를 건너뛴 개헌을 두고')],
 7399: [('국회 포격 뒤', '개헌 국민투표 뒤')],
 7403: [('국회 포격 뒤 의원직을 내려놓은', '개헌 국민투표에 항의해 의원직을 내려놓은')],
 7404: [('국회 포격 뒤에도', '국회를 건너뛴 개헌 뒤에도'), ('포격 뒤 여당과', '개헌 투표 뒤 여당과')],
 7441: [('포격 뒤 잡혀간 의원과', '개헌 투표 뒤 잡혀간 의원과')],
 7276: [('국회의사당 돔의 그을음 위로 담쟁이가 자랐습니다.', '국회 본회의장의 빈자리는 그해에도 채워지지 않았습니다.')],
 7675: [('국회 정문은 아직 바리케이드로 막혀 있었다.', '국회 본회의장은 새 헌법이 공포된 뒤 한 번도 정족수를 채우지 못했다.'), ('국회에 전차를 보낸 정부를', '국회를 건너뛰고 헌법을 바꾼 정부를')],
}

def eff_loc():
    d = {}
    fs = sorted(glob.glob(R + 'localisation/korean/*.yml')) + sorted(glob.glob(R + 'localisation/korean/replace/*.yml'))
    for f in fs:
        if '.bak' in f or f.endswith('TFRKP_HN_l_korean.yml') or 'cho27' in f: continue
        for m in re.finditer(r'^ (tfrkphn\.\d+\.d):\d? "(.*)"\s*$', open(f, encoding='utf-8-sig', errors='ignore').read(), re.M): d[m.group(1)] = m.group(2)
    return d

def build():
    ev = HDR + 'add_namespace = tfrkphn\n'
    L = ['l_korean:', ' # [안내] tools/cho27/build.py 가 만든다. Claude가 쓴 글과, 2027 입구에서만 쓰는 바꾼 문장.']
    for eid, (t, pic, opt, eff, d) in EV.items():
        assert len(d) >= 450, (eid, len(d))
        hid = ''
        if eid == 7684:
            hid = ('\t\tcustom_effect_tooltip = TFRKPHN_cho_newconst_tt\n\t\tcustom_effect_tooltip = TFRKPHN_7166_seat_tt\n'
                   '\t\tset_country_flag = TFRKPHN_cho_new_const\n\t\thidden_effect = { TFRKPHN_ge7166 = yes mark_focus_tree_layout_dirty = yes }\n')
        ev += (f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n\tpicture = {pic}\n\tis_triggered_only = yes\n'
               f'\toption = {{\n\t\tname = tfrkphn.{eid}.a\n\t\t{eff}\n{hid}\t}}\n}}\n')
        L += [f' tfrkphn.{eid}.t:0 "{esc(t)}"', f' tfrkphn.{eid}.d:0 "{esc(d)}"', f' tfrkphn.{eid}.a:0 "{esc(opt)}"']
    for k, n, ds, *_ in FOC:
        L += [f' TFRKPHN_cho_{k}:0 "{esc(n)}"', f' TFRKPHN_cho_{k}_desc:0 "{esc(ds)}"']
    loc = eff_loc()
    for eid, subs in D27.items():
        s = loc[f'tfrkphn.{eid}.d']
        for a, b in subs:
            assert a in s, (eid, a)
            s = s.replace(a, b)
        L.append(f' tfrkphn.{eid}.d27:0 "{s}"')
    L.append(' TFRKPHN_cho27_tt:0 "§Y탄핵 쪽 우리공화당 트리§!로 이어집니다. 국회 포격 대신 §Y국민투표 개헌§!으로 새 헌법을 만듭니다."')
    wr('events/TFRKPHN_cho27_events.txt', ev)
    wr('localisation/korean/TFRKPHN_cho27_l_korean.yml', '\n'.join(L) + '\n', bom=True)

def patch():
    # 1) 2027 입구 효과
    p = 'common/scripted_effects/TFRKPHN_scripted_effects.txt'; s = rd(p)
    a = '\tload_focus_tree = { tree = TFRKPHN_cho_won_jin_tree keep_completed = no }\n'
    if '# cho27' not in s:
        assert s.count(a) == 1
        s = s.replace(a, '\tset_country_flag = TFRKPHN_e21_cho set_country_flag = TFRKPHN_cho27\t# cho27 탄핵 쪽 우공 트리로 합친다\n'
                         '\tif = { limit = { NOT = { has_idea = KOR_conservation_idea } } add_ideas = KOR_conservation_idea }\n'
                         '\tTFRKPHN_clear_all_ministers = yes TFRKPHN_cho_cabinet_appoint = yes\n'
                         '\tload_focus_tree = { tree = TFRKPHN_cho_tree keep_completed = no }\n\tmark_focus_tree_layout_dirty = yes\n')
        wr(p, s)
    p = 'events/TFRKP_HN_ge2027_events.txt'; s = rd(p)
    a = '\t\tcustom_effect_tooltip = TFRKPHN_ge2027_cho_won_jin_tt\n'
    if 'TFRKPHN_cho27_tt' not in s:
        assert s.count(a) == 1
        s = s.replace(a, a + '\t\tcustom_effect_tooltip = TFRKPHN_cho27_tt\t# cho27\n'); wr(p, s)
    # 2) 트리
    p = 'common/national_focus/TFRKPHN_cho_focus.txt'; s = rd(p)
    if 'TFRKPHN_cho_x1' not in s:
        for k in ('09', '10', '11'):
            a = f'\t\tid = TFRKPHN_cho_{k}\n'; assert s.count(a) == 1
            s = s.replace(a, a + f'\t\tallow_branch = {{ NOT = {{ has_country_flag = {F} }} }}\t# cho27 국민투표 개헌 쪽에서는 숨긴다\n')
        n = s.count('prerequisite = { focus = TFRKPHN_cho_12 }'); assert n == 9, n
        s = s.replace('prerequisite = { focus = TFRKPHN_cho_12 }', 'prerequisite = { focus = TFRKPHN_cho_12 focus = TFRKPHN_cho_x3 }')
        s = s.replace('allow_branch = { has_country_flag = TFRKPHN_cho_shell_fired }\n',
                      f'allow_branch = {{ OR = {{ has_country_flag = TFRKPHN_cho_shell_fired has_country_flag = {F} }} }}\n')
        s = s.replace('allow_branch = { has_country_flag = TFRKPHN_cho_shell_fired }\t# 포격 전에는 숨긴다',
                      'allow_branch = { has_country_flag = TFRKPHN_cho_shell_fired NOT = { has_country_flag = TFRKPHN_cho27 } }\t# 포격 전에는 숨긴다')
        add = ''
        for k, n_, ds, x, y, c, pre, ic, eid in FOC:
            rew = f'hidden_effect = {{ country_event = {{ id = tfrkphn.{eid} days = 1 }} }}'
            add += (f'\tfocus = {{\t# cho27\n\t\tid = TFRKPHN_cho_{k}\n\t\tallow_branch = {{ has_country_flag = {F} }}\n\t\ticon = {ic}\n\t\tx = {x}\n\t\ty = {y}\n\t\tcost = {c}\n'
                    f'\t\tprerequisite = {{ focus = {pre} }}\n\t\tai_will_do = {{ factor = 1 }}\n\t\tcompletion_reward = {{\n\t\t\t{rew}\n\t\t}}\n\t}}\n')
        i = s.rindex('}'); s = s[:i] + add + s[i:]
        wr(p, s)
    p = 'common/scripted_guis/TFRKPHN_cho_quote_scripted_guis.txt'; s = rd(p)
    if 'TFRKPHN_cho_x3' not in s:
        s = s.replace('has_completed_focus = TFRKPHN_cho_12', 'OR = { has_completed_focus = TFRKPHN_cho_12 has_completed_focus = TFRKPHN_cho_x3 }'); wr(p, s)
    # 3) 바꾼 문장
    for eid in D27:
        for f in glob.glob(R + 'events/*.txt'):
            s = open(f, encoding='utf-8').read()
            a = f'\tdesc = tfrkphn.{eid}.d\n'
            if f'id = tfrkphn.{eid}\n' in s and a in s:
                s = s.replace(a, f'\tdesc = {{ trigger = {{ NOT = {{ has_country_flag = {F} }} }} text = tfrkphn.{eid}.d }}\n\tdesc = {{ trigger = {{ has_country_flag = {F} }} text = tfrkphn.{eid}.d27 }}\n')
                open(f, 'w', encoding='utf-8', newline='\n').write(s)

if __name__ == '__main__':
    build(); patch(); print('ok')
