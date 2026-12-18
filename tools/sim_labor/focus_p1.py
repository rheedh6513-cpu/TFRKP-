# 심상정 중점 TFRKPHN_sim_p1 「노동존중사회」 효과를 사용자 원안으로 (2026-12-18): 사건 6411 + 개혁 결정 열림(결정 visible 이 이 중점을 본다).
# sim_br2/build.py 를 다시 돌린 뒤에는 이것도 다시 돌린다.
import re
p='/home/claude/work/common/national_focus/TFRKPHN_sim_focus.txt'
raw=open(p,'rb').read(); bom=raw.startswith(b'\xef\xbb\xbf'); s=raw.decode('utf-8-sig'); nl='\r\n' if '\r\n' in s else '\n'; s=s.replace('\r\n','\n')
i=s.index('id = TFRKPHN_sim_p1\t'); a=s.index('completion_reward = {',i); j=s.index('{',a); d=0
while True:
    c=s[j]; d+= c=='{'; d-= c=='}'
    if c=='}' and d==0: break
    j+=1
s=s[:a]+'completion_reward = {\n\t\t\tcustom_effect_tooltip = TFRKPHN_sim_p1_new_tt\n\t\t\thidden_effect = { country_event = { id = tfrkphn.6411 } }\n\t\t}'+s[j+1:]
open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+s.replace('\n',nl).encode('utf-8'))
print('ok')
