# -*- coding: utf-8 -*-
# [안내] 국방부 탭 국민정신 네 개(국방개혁: 육군/해군/공군/해병대)를 「국방개혁」 하나로 합친다
#  (사용자 2026-12-13 "국방개혁을 국방개혁 하나에 통합", "국민정신임"). 한 번 돌린다.
#  새 보정치 TFRKPHN_mndx, 변수 TFRKPHN_mndx_<보정치 이름>. 예전 저장 파일은 TFRKPHN_mndx_merge 가 한 번 옮긴다.
import re, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
DM = R + 'common/dynamic_modifiers/TFRKPHN_mndx_dynamic_modifiers.txt'
SE = R + 'common/scripted_effects/TFRKPHN_mndx_scripted_effects.txt'
LO = R + 'localisation/korean/TFRKPHN_mndx_l_korean.yml'
ON = R + 'common/on_actions/TFRKPHN_on_actions.txt'
BR = ['army', 'navy', 'air', 'marine']
dm = open(DM, encoding='utf-8').read()
old = {}   # branch -> [attr]
for b in BR:
    blk = re.search(r'TFRKPHN_mndx_%s = \{(.*?)\n\}' % b, dm, re.S).group(1)
    old[b] = re.findall(r'\n\t(\w+) = TFRKPHN_mndx_%s_\1' % b, blk)
attrs = []
for b in BR:
    for a in old[b]:
        if a not in attrs: attrs.append(a)
icon = re.search(r'icon = (\S+)', dm).group(1)
out = ['# [안내] 국방부 탭 통합 국민정신 「국방개혁」. 수치는 사업을 끝낼 때마다 변수로 쌓인다.',
       '# 2026-12-13 육군/해군/공군/해병대 네 개를 하나로 합침 (tools/mndx/merge1.py).',
       'TFRKPHN_mndx = {', '\ticon = %s' % icon]
out += ['\t%s = TFRKPHN_mndx_%s' % (a, a) for a in attrs]
out += ['}', '']
open(DM, 'w', encoding='utf-8').write('\n'.join(out))
se = open(SE, encoding='utf-8').read()
se = re.sub(r'TFRKPHN_mndx_(?:army|navy|air|marine)_(\w+?) = ', lambda m: 'TFRKPHN_mndx_%s = ' % m.group(1), se)
se = re.sub(r'modifier = TFRKPHN_mndx_(?:army|navy|air|marine) \}', 'modifier = TFRKPHN_mndx }', se)
mg = ['', '# 예전 저장 파일: 네 개로 나뉘어 있던 국방개혁 국민정신의 수치를 「국방개혁」 하나로 옮긴다 (2026-12-13).', 'TFRKPHN_mndx_merge = {']
for b in BR:
    mg.append('\tif = { limit = { has_dynamic_modifier = { modifier = TFRKPHN_mndx_%s } }' % b)
    for a in old[b]:
        mg.append('\t\tadd_to_variable = { TFRKPHN_mndx_%s = TFRKPHN_mndx_%s_%s }' % (a, b, a))
        mg.append('\t\tclear_variable = TFRKPHN_mndx_%s_%s' % (b, a))
    mg.append('\t\tremove_dynamic_modifier = { modifier = TFRKPHN_mndx_%s }' % b)
    mg.append('\t\tif = { limit = { NOT = { has_dynamic_modifier = { modifier = TFRKPHN_mndx } } } add_dynamic_modifier = { modifier = TFRKPHN_mndx } }')
    mg.append('\t}')
mg += ['\tforce_update_dynamic_modifier = yes', '}', '']
open(SE, 'w', encoding='utf-8').write(se.rstrip('\n') + '\n' + '\n'.join(mg))
lo = open(LO, encoding='utf-8-sig').read()
lo = re.sub(r' TFRKPHN_mndx_(army|navy|air|marine)(_desc)?:0 "[^\n]*\n', '', lo)
lo = re.sub(r'§Y국방개혁: (육군|해군|공군|해병대)§!', '§Y국방개혁§!', lo)
lo = lo.replace(' # 국방부 탭 통합 국민정신. mndx_build.py가 만든다.\n',
  ' # 국방부 탭 통합 국민정신. 2026-12-13 네 개를 하나로 합침 (tools/mndx/merge1.py).\n'
  ' TFRKPHN_mndx:0 "국방개혁"\n'
  ' TFRKPHN_mndx_desc:0 "국방부가 끝낸 육군, 해군, 공군, 해병대 사업들의 효과를 한데 모은 것입니다. 사업을 하나 끝낼 때마다 수치가 더해집니다."\n')
open(LO, 'w', encoding='utf-8-sig').write(lo)
on = open(ON, encoding='utf-8').read()
a = 'if = { limit = { NOT = { has_country_flag = TFRKPHN_mndx_migrated } } set_country_flag = TFRKPHN_mndx_migrated TFRKPHN_mndx_migrate = yes }\n'
assert on.count(a) == 1
on = on.replace(a, a + 'if = { limit = { NOT = { has_country_flag = TFRKPHN_mndx_merged } } set_country_flag = TFRKPHN_mndx_merged TFRKPHN_mndx_merge = yes }	# 네 개를 「국방개혁」 하나로 (2026-12-13)\n')
open(ON, 'w', encoding='utf-8').write(on)
print(attrs)
