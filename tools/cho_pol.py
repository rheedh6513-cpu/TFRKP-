# 조원진 정부 정치 중점 여섯 (2026-12-04 사용자 "조원진 정치중점 좀만 늘려 연구나 사단 공방도주고").
# 중점 한 칸의 너비는 x 두 칸이다. 처음에 x 4와 5에 두었다가 겹쳐서 2와 4로 옮겼다 (2026-12-04 사용자 화면).
# 새 헌법(12) 뒤 왼쪽 빈자리 두 줄: 국정(p1~p3)과 과학 국방(p4~p6). 값은 cho_buff.py 가 광화문의 동력에 더한다.
# 다시 돌려도 된다 (# cho_pol 표시). 이것을 돌린 뒤 cho_buff.py 를 돌린다.
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MARK = '# cho_pol'
FOCUS = 'common/national_focus/TFRKPHN_cho_focus.txt'
def rd(p): return open(R + p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
AV = 'available = { NOT = { has_country_flag = TFRKPHN_kjt_pres } NOT = { has_country_flag = TFRKPHN_kmu_pres } }'
# (키, x, y, 선행, 그림, 이름, 설명, 한 번 보상)
P = [
    ('p1', 2, 7, '12', 'GFX_goal_generic_political_pressure', '천막 국무회의',
     '첫 국무회의를 광화문 천막에서 엽니다. 장관들은 방석에 앉고, 카메라는 그 모습을 그대로 찍습니다.',
     'add_political_power = 60\n\t\t\tadd_stability = 0.02'),
    ('p2', 2, 8, 'p1', 'GFX_goal_generic_propaganda', '대통령 직통 민원',
     '청와대에 전화 백 대를 놓고 국민 누구나 대통령실과 바로 통화하게 합니다. 받는 사람은 대부분 행정관이지만, 걸려 온 전화는 모두 기록에 남습니다.',
     'add_stability = 0.03'),
    ('p3', 2, 9, 'p2', 'GFX_goal_generic_secret_police', '공직 기강 감찰',
     '감사원과 총리실에 특별 감찰반을 두고 부처마다 늦어진 결재를 들춥니다. 공무원들은 퇴근 시간이 한 시간 늦어졌다고 투덜댑니다.',
     'add_political_power = 80\n\t\t\tadd_stability = -0.01'),
    ('p4', 4, 7, '12', 'GFX_goal_generic_scientific_exchange', '과학기술 비상회의',
     '대덕의 연구소장들을 청와대로 불러 밤샘 회의를 엽니다. 전쟁에 쓸 기술부터 예산을 몰아준다는 약속이 나옵니다.',
     'add_tech_bonus = { name = TFRKPHN_cho_p4 bonus = 1 uses = 1 category = electronics }'),
    ('p5', 4, 8, 'p4', 'GFX_goal_generic_army_doctrines', '국방과학연구소 증원',
     '국방과학연구소의 정원을 늘리고 퇴직한 기술자들을 다시 부릅니다. 시험장의 불이 밤에도 꺼지지 않습니다.',
     'add_tech_bonus = { name = TFRKPHN_cho_p5 bonus = 1 uses = 1 category = infantry_weapons }'),
    ('p6', 4, 9, 'p5', 'GFX_goal_generic_military_sphere', '사단 전투력 점검',
     '전방 사단마다 불시 검열을 보내 훈련 기록과 탄약고를 뒤집니다. 낙제한 사단장은 그 주에 바뀝니다.',
     'add_tech_bonus = { name = TFRKPHN_cho_p6 bonus = 1 uses = 1 category = land_doctrine }\n\t\t\tarmy_experience = 25'),
]
def fid(k): return f'TFRKPHN_cho_{k}'
def block(p):
    k, x, y, pre, icon, *_r, rew = p
    return (f'\tfocus = {{\t{MARK} {p[5]}\n\t\tid = {fid(k)}\n\t\ticon = {icon}\n\t\tx = {x}\n\t\ty = {y}\n\t\tcost = 5\t# 35일\n'
            f'\t\tprerequisite = {{ focus = {fid(pre)} }}\n\t\t{AV}\n\t\tai_will_do = {{ factor = 1 }}\n'
            f'\t\tcompletion_reward = {{\n\t\t\t{rew}\n\t\t}}\n\t}}\n')
if __name__ == '__main__':
    t = rd(FOCUS)
    if MARK not in t:
        a = '\t# Korea Plus 원본의 국방개혁 가지'
        assert t.count(a) == 1
        t = t.replace(a, ''.join(block(p) for p in P) + a, 1)
        wr(FOCUS, t)
    L = ['l_korean:', ' # [안내] 조원진 정부 정치 중점 (2026-12-04). tools/cho_pol.py 가 만든다.']
    for p in P:
        L.append(f' {fid(p[0])}:0 "{p[5]}"')
        L.append(f' {fid(p[0])}_desc:0 "{p[6]}"')
    wr('localisation/korean/TFRKPHN_cho_pol_l_korean.yml', '\n'.join(L) + '\n', bom=True)
    print('ok')
