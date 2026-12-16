# [안내] 삼김(김부겸·김동연·김무성) 버프 (2026-12-16, 사용자 "1,2로 일단하고").
# 1) 셋이 함께 받는 헌정 회복 국민정신 1~5단계: 각 나무에서 헌정 회복 사건(tfrkphn.78xx)을 띄우는 중점 여섯 개 가운데 끝낸 수로 단계가 오른다.
#    5단계에 처음 닿으면 해외 투자(나라 밖 공장) 3개를 한 번 받는다.
# 2) 사람마다 다른 국민정신 하나: 나무 첫 중점을 끝내면 붙는다. 김부겸은 받을 때 핵심주마다 공장 칸 +1 (한 번).
# 다시 만들기: python3 tools/hcr_buff/build.py
import re,os
W='/home/claude/work/'
FOC={}
for t in ('kbg','kdy','kms'):
    s=open(W+'common/national_focus/TFRKPHN_%s_focus.txt'%t,encoding='utf-8-sig').read()
    FOC[t]=[re.search(r'id = (\w+)',b).group(1) for b in re.split(r'\n\tfocus = \{',s)[1:] if 'tfrkphn.78' in b]
    assert len(FOC[t])==6,(t,FOC[t])
ST=[ # 단계별 수치
 dict(stability_factor=0.03,political_power_factor=0.05),
 dict(stability_factor=0.06,political_power_factor=0.08,consumer_goods_factor=-0.02),
 dict(stability_factor=0.09,political_power_factor=0.10,consumer_goods_factor=-0.03,industrial_capacity_factory=0.03),
 dict(stability_factor=0.12,political_power_factor=0.12,consumer_goods_factor=-0.04,industrial_capacity_factory=0.05),
 dict(stability_factor=0.15,political_power_factor=0.15,consumer_goods_factor=-0.05,industrial_capacity_factory=0.08),
]
TH=[1,2,3,4,6]   # 끝낸 중점 수 → 단계
PER={
 'kdy':('한 장의 계산서',dict(industrial_capacity_factory=0.12,production_speed_buildings_factor=0.10,consumer_goods_factor=-0.03),
        '김동연 정부는 나라 빚과 전쟁 국채를 한 장에 모아 매달 공개합니다. 숨긴 숫자가 없으니 시장이 정부를 믿고, 공장과 건설 현장이 먼저 움직입니다.'),
 'kbg':('분권형 개헌',dict(stability_factor=0.10,war_support_factor=0.05,trade_opinion_factor=0.25),
        '김부겸 정부는 서울에 몰린 권한을 지방으로 나눕니다. 망명 시절 쌓은 PDTO 회원국들과의 인맥은 교역에서도 힘이 됩니다.'),
 'kms':('연정 정부',dict(political_power_factor=0.15,stability_factor=0.05,army_org_factor=0.05),
        '김무성 정부는 여러 당이 함께 내각을 꾸립니다. 국회의 감시 아래 들어간 군은 정치에서 손을 떼고 본업에 집중합니다.'),
}
NAME={'kbg':'김부겸','kdy':'김동연','kms':'김무성'}
def mod(d): return ''.join('\t\t\t\t%s = %s\n'%(k,v) for k,v in d.items())
I=['# [안내] 삼김 버프 국민정신. tools/hcr_buff/build.py 가 만든다.\nideas = {\n\tcountry = {\n']
for i,d in enumerate(ST,1):
    I.append('\t\tTFRKPHN_hcr_%d = {\n\t\t\tpicture = generic_democratic_drift_bonus\n\t\t\tallowed = { original_tag = KOR }\n\t\t\tremoval_cost = -1\n\t\t\tmodifier = {\n%s\t\t\t}\n\t\t}\n'%(i,mod(d)))
for t,(n,d,_) in PER.items():
    I.append('\t\tTFRKPHN_hcr_%s = {\n\t\t\tpicture = TFRKPHN_spirit_%s\n\t\t\tallowed = { original_tag = KOR }\n\t\t\tremoval_cost = -1\n\t\t\tmodifier = {\n%s\t\t\t}\n\t\t}\n'%(t,t,mod(d)))
I.append('\t}\n}\n')
open(W+'common/ideas/TFRKPHN_hcr_ideas.txt','w',encoding='utf-8',newline='\n').write(''.join(I))
# 매주 단계 계산
E=['# [안내] 삼김 버프 단계 계산 (매주). tools/hcr_buff/build.py 가 만든다.\non_actions = {\n\ton_weekly_KOR = {\n\t\teffect = {\n']
for t,fs in FOC.items():
    E.append('\t\t\tif = {\n\t\t\t\tlimit = { has_focus_tree = TFRKPHN_%s_tree }\n\t\t\t\tset_variable = { TFRKPHN_hcr_n = 0 }\n'%t)
    for f in fs: E.append('\t\t\t\tif = { limit = { has_completed_focus = %s } add_to_variable = { TFRKPHN_hcr_n = 1 } }\n'%f)
    # 사람 버프
    first='TFRKPHN_%s_t_01'%t
    E.append('\t\t\t\tif = {\n\t\t\t\t\tlimit = { has_completed_focus = %s NOT = { has_idea = TFRKPHN_hcr_%s } NOT = { has_country_flag = TFRKPHN_hcr_%s_got } }\n\t\t\t\t\tset_country_flag = TFRKPHN_hcr_%s_got\n\t\t\t\t\tadd_ideas = TFRKPHN_hcr_%s\n'%(first,t,t,t,t))
    if t=='kbg': E.append('\t\t\t\t\tevery_owned_state = { limit = { is_core_of = ROOT } add_extra_state_shared_building_slots = 1 }\n')
    E.append('\t\t\t\t}\n')
    # 단계
    for i in range(5,0,-1):
        others=' '.join('has_idea = TFRKPHN_hcr_%d'%j for j in range(1,6) if j!=i)
        up='' if i==5 else ' check_variable = { TFRKPHN_hcr_n < %s }'%(TH[i]-0.5)
        E.append('\t\t\t\tif = {\n\t\t\t\t\tlimit = { check_variable = { TFRKPHN_hcr_n > %s }%s NOT = { has_idea = TFRKPHN_hcr_%d } }\n'%(TH[i-1]-0.5,up,i))
        for j in range(1,6):
            if j!=i: E.append('\t\t\t\t\tif = { limit = { has_idea = TFRKPHN_hcr_%d } remove_ideas = TFRKPHN_hcr_%d }\n'%(j,j))
        E.append('\t\t\t\t\tadd_ideas = TFRKPHN_hcr_%d\n'%i)
        if i==5: E.append('\t\t\t\t\tif = { limit = { NOT = { has_country_flag = TFRKPHN_hcr_invest } } set_country_flag = TFRKPHN_hcr_invest add_offsite_building = { type = industrial_complex level = 3 } }\n')
        E.append('\t\t\t\t}\n')
    E.append('\t\t\t}\n')
E.append('\t\t}\n\t}\n}\n')
open(W+'common/on_actions/TFRKPHN_hcr_on_actions.txt','w',encoding='utf-8',newline='\n').write(''.join(E))
# 글
SN=['헌정 회복: 첫걸음','헌정 회복: 되살아난 국회','헌정 회복: 돌아온 신뢰','헌정 회복: 바로 선 제도','헌정 회복: 민주 정부']
SD=['조원진 정부가 무너진 자리에서 새 정부가 첫 개혁을 시작했습니다. 아직 갈 길은 멀지만, 사람들은 다시 정부의 말을 듣기 시작했습니다.',
    '국회가 다시 열리고 법안이 제 길을 따라 오갑니다. 대통령령 대신 법률로 나라가 움직입니다.',
    '정부가 숫자를 숨기지 않고 약속한 날짜를 지키자 시장과 시민이 함께 돌아옵니다.',
    '선거와 군, 검찰과 언론이 제자리를 찾았습니다. 다음 정부가 바뀌어도 쉽게 되돌릴 수 없는 제도가 섰습니다.',
    '헌정 회복이 끝났습니다. 바깥 나라들은 한국을 다시 믿고 거래할 수 있는 민주 정부로 대하며, 해외 기업들이 공장을 짓겠다고 찾아옵니다.']
L=['﻿l_korean:\n # [안내] 삼김 버프 이름과 설명. tools/hcr_buff/build.py 가 만든다.\n']
for i in range(5):
    d=SD[i]+'\\n\\n헌정 회복 사건이 나오는 중점을 끝낼수록 단계가 오릅니다.'
    if i==4: d+=' 처음 이 단계에 닿으면 해외 투자 공장 3개를 받습니다.'
    L.append(' TFRKPHN_hcr_%d:0 "%s"\n TFRKPHN_hcr_%d_desc:0 "%s"\n'%(i+1,SN[i],i+1,d))
for t,(n,_,d) in PER.items():
    if t=='kbg': d+='\\n\\n받을 때 핵심주마다 공장 칸이 하나씩 늘어납니다.'
    L.append(' TFRKPHN_hcr_%s:0 "%s"\n TFRKPHN_hcr_%s_desc:0 "%s"\n'%(t,n,t,d))
open(W+'localisation/korean/TFRKPHN_hcr_l_korean.yml','w',encoding='utf-8',newline='\n').write(''.join(L))
print('ok',FOC)
