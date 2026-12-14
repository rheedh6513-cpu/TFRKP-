# 핵이 떨어진 주의 랜드마크를 무너뜨린다 (사용자 2026-12-05 0시 26분 "평양에 핵이터져도 랜드마크가 안부서짐").
# 랜드마크마다 무너지는 모형(_destroyed, 폭발 효과)이 이미 있다(gfx/entities/TFRKPHN_landmarks.asset). 건물이 상해야 그 모형이 나오므로
# damage_factor 를 0에서 1로 올리고, on_nuke_drop(FROM = 핵을 맞은 주)에서 그 주의 랜드마크를 완전히 상하게 한다(지우지 않는다).
# 무너진 랜드마크는 전역 깃발 TFRKPHN_lm_gone_<이름> 을 세운다. 류경호텔, 백두산의 한국 보너스도 깃발이 서면 끊는다.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
LM = [  # 주, 칸, 이름
    (1041, 13692, 'namsan_tower'), (1041, 14245, 'gyeongbokgung'), (1041, 13691, 'icn_tower'), (1041, 14244, 'neatt'),
    (1409, 4056, 'busan_tower'), (1409, 4056, 'busan_port'), (1410, 14235, 'gwangan_bridge'), (1410, 14235, 'goliath'),
    (525, 11977, 'hanbit'), (525, 14238, 'sejong'), (869, 14228, 'acc'), (869, 12085, 'yeosu'), (870, 14237, 'posco'),
    (1043, 13705, 'ryugyong'), (872, 3860, 'paektu'),
]
LM.append((1411, 14234, 'daegu83'))

def eff():
    s = '# [안내] 핵이 떨어진 주의 랜드마크를 무너뜨린다. tools/lm_nuke/build.py 가 만든다.\n# 주 범위에서 부른다.\nTFRKPHN_lm_nuked = {\n'
    for st, pv, nm in LM:
        s += (f'\tif = {{ limit = {{ state = {st} NOT = {{ has_global_flag = TFRKPHN_lm_gone_{nm} }} }} '
              f'damage_building = {{ type = landmark_tfrkphn_{nm} damage = 1 province = {pv} }} set_global_flag = TFRKPHN_lm_gone_{nm} }}\n')
    return s + '}\n'

if __name__ == '__main__':
    open(R + 'common/scripted_effects/TFRKPHN_lm_nuke_scripted_effects.txt', 'w', encoding='utf-8', newline='\n').write(eff())
    open(R + 'common/on_actions/TFRKPHN_lm_nuke_on_actions.txt', 'w', encoding='utf-8', newline='\n').write(
        '# [안내] 핵이 떨어진 주의 랜드마크를 무너뜨린다 (ROOT = 핵을 쏜 나라, FROM = 핵을 맞은 주). tools/lm_nuke/build.py 가 만든다.\n'
        'on_actions = {\n\ton_nuke_drop = { effect = { FROM = { TFRKPHN_lm_nuked = yes } } }\n}\n')
    # 류경호텔, 백두산 보너스: 무너졌으면 붙이지 않고 떼어 낸다
    p = R + 'common/on_actions/TFRKPHN_landmark_nk_on_actions.txt'; s = open(p, encoding='utf-8', newline='').read()
    for nm, st in (('ryugyong', 1043), ('paektu', 872)):
        a = f'if = {{ limit = {{ controls_state = {st} NOT = {{ has_dynamic_modifier = {{ modifier = TFRKPHN_{nm}_kor }} }} }}'
        b = f'if = {{ limit = {{ controls_state = {st} NOT = {{ has_global_flag = TFRKPHN_lm_gone_{nm} }} NOT = {{ has_dynamic_modifier = {{ modifier = TFRKPHN_{nm}_kor }} }} }}'
        if b not in s:
            assert a in s, nm; s = s.replace(a, b)
        a2 = f'if = {{ limit = {{ NOT = {{ controls_state = {st} }} has_dynamic_modifier = {{ modifier = TFRKPHN_{nm}_kor }} }}'
        b2 = f'if = {{ limit = {{ OR = {{ NOT = {{ controls_state = {st} }} has_global_flag = TFRKPHN_lm_gone_{nm} }} has_dynamic_modifier = {{ modifier = TFRKPHN_{nm}_kor }} }}'
        if b2 not in s:
            assert a2 in s, nm; s = s.replace(a2, b2)
    open(p, 'w', encoding='utf-8', newline='').write(s)
    # 이스터에그 7461 은 launch_nuke 로 쏘므로 on_nuke_drop 이 안 불릴 때를 대비해 같은 자리에서 직접 지운다
    p = R + 'events/TFRKPHN_egg_events.txt'
    if os.path.exists(p):
        s = open(p, encoding='utf-8', newline='').read()
        a = 'ROOT = { launch_nuke = { state = PREV nuke_type = thermonuclear_bomb } }'
        if a in s and 'TFRKPHN_lm_nuked' not in s:
            s = s.replace(a, a + ' TFRKPHN_lm_nuked = yes')
            open(p, 'w', encoding='utf-8', newline='').write(s)
    print('ok')
