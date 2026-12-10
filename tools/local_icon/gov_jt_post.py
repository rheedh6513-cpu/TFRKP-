# gov_jt.py 를 다시 돌린 뒤 덧붙이는 손질 (2026-12-10). gov_jt.py 끝에서 부른다.
#  1) 서울, 부산 국민의힘/민주당 당선자가 공석으로 뜨던 것: 이 모드가 직접 그린다 (TFRKPHN_mayor_jtp/jtd, TFRKPHN_busan_jtp/jtd)
#  2) 예전 저장 고치기용 TFRKPHN_gov_jt_mayor_fix
#  3) 정의당이 떠난 뒤의 연합 후보 (nojp.py)
import os, runpy
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def rd(p): return open(R + p, encoding='utf-8').read()
def wr(p, s): open(R + p, 'w', encoding='utf-8', newline='\n').write(s)
p = 'common/scripted_effects/TFRKPHN_gov_jt_scripted_effects.txt'; s = rd(p)
if 'TFRKPHN_gov_jt_mayor_fix' not in s:
    s = s.replace('\tset_country_flag = TFRKPHN_gov_jt_done\n', '\tset_country_flag = TFRKPHN_gov_jt_done set_country_flag = TFRKPHN_gov_jt_mfix\n', 1)
    sb = [l for l in s.split('\n') if 'TFRKPHN_jt_w1_' in l or 'TFRKPHN_jt_w2_' in l]
    s = s.rstrip('\n') + '\n# 서울, 부산 시장만 다시 적는다 (2026-12-10: 국민의힘, 민주당 당선자가 공석으로 뜨던 저장 고치기)\nTFRKPHN_gov_jt_mayor_fix = {\n\tset_country_flag = TFRKPHN_gov_jt_mfix\n' + '\n'.join(sb) + '\n}\n'
    wr(p, s)
p = 'common/scripted_localisation/TFRKPHN_mayor_scripted_loc.txt'; s = rd(p)
if 'TFRKPHN_mayor_jtp' not in s:
    a = '\ttext = { trigger = { KOR = { has_country_flag = TFRKPHN_mayor_jtu } } localization_key = TFRKPHN_mayor_jtu_txt }\t# gov_jt\n'; assert a in s
    s = s.replace(a, a + '\ttext = { trigger = { KOR = { has_country_flag = TFRKPHN_mayor_jtp } } localization_key = KOR_seoul_city_mayor_oh_sehoon }\t# gov_jt 국민의힘 당선 (본편 글)\n\ttext = { trigger = { KOR = { has_country_flag = TFRKPHN_mayor_jtd } } localization_key = KOR_seoul_city_mayor_jeong_wonoh }\t# gov_jt 민주당 당선 (본편 글)\n')
    wr(p, s)
p = 'common/scripted_localisation/TFRKPHN_gov_scripted_loc.txt'; s = rd(p)
if 'TFRKPHN_busan_jtp' not in s:
    a = '\ttext = { trigger = { KOR = { has_country_flag = TFRKPHN_gov_jt_done has_country_flag = TFRKPHN_busan_jtu } } localization_key = TFRKPHN_busan_jtu }\t# gov_jt\n'; assert a in s
    s = s.replace(a, a + '\ttext = { trigger = { KOR = { has_country_flag = TFRKPHN_busan_jtp } } localization_key = KOR_busan_city_mayor_park_heongjoon }\t# gov_jt 국민의힘 당선 (본편 글)\n\ttext = { trigger = { KOR = { has_country_flag = TFRKPHN_busan_jtd } } localization_key = KOR_busan_city_mayor_jeon_jaesoo }\t# gov_jt 민주당 당선 (본편 글)\n')
    wr(p, s)
runpy.run_path(R + 'tools/local_icon/nojp.py', run_name='__main__')
