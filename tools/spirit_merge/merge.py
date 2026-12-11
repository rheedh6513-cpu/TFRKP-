# -*- coding: utf-8 -*-
# [안내] 2026-12-11 "국민정신도 최대한 통합": 한 루트에서 겹쳐 쌓이는 국민정신을 루트마다 동적 국민정신 하나로 모은다.
# 원래 국민정신 정의는 남겨 효과 설명(effect_tooltip)에만 쓰고, 실제로는 변수에 값을 더한다. 한 번만 돌린다.
import re, glob, os
R = '/home/claude/work/'
def rd(p): return open(R+p, encoding='utf-8-sig').read()
def wr(p, s, bom=False): open(R+p, 'w', encoding='utf-8-sig' if bom else 'utf-8').write(s)

G = {
 'kbg': dict(dm='TFRKPHN_spirit_kbg', file='common/dynamic_modifiers/TFRKPHN_spirit_dynamic_modifiers.txt', mode='samkim',
             ideas='sp_kbg_civil_army sp_kbg_real_name sp_kbg_local_era sp_kbg_globalize'),
 'kdy': dict(dm='TFRKPHN_spirit_kdy', file='common/dynamic_modifiers/TFRKPHN_spirit_dynamic_modifiers.txt', mode='samkim',
             ideas='sp_kdy_grand_bargain sp_kdy_venture sp_kdy_broadband sp_kdy_safety_net'),
 'kms': dict(dm='TFRKPHN_spirit_kms', file='common/dynamic_modifiers/TFRKPHN_spirit_dynamic_modifiers.txt', mode='samkim',
             ideas='sp_kms_grand_coalition sp_kms_security_first sp_kms_deregulate sp_kms_coalition_council'),
 'cho': dict(dm='TFRKPHN_cb_mod', file='common/dynamic_modifiers/TFRKPHN_cho_buff_dynamic_modifiers.txt', mode='cb',
             ideas='cw_ci cw_ind cw_win cho_strait cho_kuksan'),
 'nak': dict(dm='TFRKPHN_nak_minsaeng', file='common/dynamic_modifiers/TFRKPHN_nak_dynamic_modifiers.txt', mode='nak',
             ideas='nak_admin nak_united_party'),
 'hong': dict(dm='TFRKPHN_ms_hong', mode='new', icon='GFX_idea_TFRKPHN_true_conservative',
             ideas='true_conservative intel_restore corp_tax_cut kuk_idea hourglass_legacy national_unity_1 national_unity_2'),
 'nec': dict(dm='TFRKPHN_ms_nec', mode='new', icon='GFX_idea_generic_communism_drift_bonus',
             ideas='nec_decree nec_plan nec_free_care nec_redguard nec_end_mil_idea nec_end_bj_idea nec_end_py_idea'),
 'ggg': dict(dm='TFRKPHN_ms_ggg', mode='new', icon='GFX_idea_generic_manpower_bonus', ideas='ggg_local ggg_militia ggg_martial'),
 'sim': dict(dm='TFRKPHN_ms_sim', mode='new', icon='GFX_idea_TFRKPHN_spirit_divedu',
             ideas='sim_divedu sim_disarm sim_idea_4day sim_idea_labor sim_idea_jt sim_def_lax sim_def_pro'),
 'usaf': dict(dm='TFRKPHN_ms_usaf', mode='new', icon='GFX_idea_generic_production_bonus', ideas='opcon_own usk_stay usk_natural'),
}
NAME = {'hong': ('진충보국', '홍준표 정부가 하나씩 쌓아 온 국정의 성과가 이 기조 아래 모여 있습니다.'),
        'nec': ('위원회의 질서', '국가비상위원회가 내린 결정문과 벽에 붙은 계획이 나라를 움직입니다.'),
        'ggg': ('구국군의 후방', '도별 위원회와 향토 예비군이 전선 뒤를 받치고 있습니다.'),
        'sim': ('전환의 시대', '심상정 정부가 내놓은 노동과 교육, 국방의 개혁이 이 기조 아래 모여 있습니다.'),
        'usaf': ('홀로 선 동맹', '전시작전권을 돌려받은 군과 한반도에 남은 미군이 새 질서를 이룹니다.')}

# 국민정신 수치 읽기
MOD = {}
for f in glob.glob(R+'common/ideas/TFRKPHN*.txt'):
    s = open(f, encoding='utf-8-sig').read()
    for m in re.finditer(r'^\t\t(TFRKPHN_\w+)\s*=\s*\{(.*?)^\t\t\}', s, re.M|re.S):
        mm = re.search(r'\bmodifier\s*=\s*\{(.*?)\}', m.group(2), re.S)
        MOD[m.group(1)] = [(k, float(v)) for k, v in re.findall(r'(\w+)\s*=\s*(-?[\d.]+)', mm.group(1))] if mm else []

def dm_block(path, dm):
    s = rd(path); i = s.index(dm+' = {'); j = s.index('\n}', i)
    return s, i, j
def fmt(v): return ('%.4f' % v).rstrip('0').rstrip('.')

eff = ['# [안내] tools/spirit_merge/merge.py 가 만든다. 겹쳐 쌓이던 국민정신을 루트마다 동적 국민정신 하나로 모은 것.', '']
dmnew = ['# [안내] tools/spirit_merge/merge.py 가 만든다. 루트마다 모은 국민정신.']
loc = ['l_korean:', ' # [안내] tools/spirit_merge/merge.py 가 만든다.']
hooks = {}
for g, c in G.items():
    ideas = ['TFRKPHN_'+x for x in c['ideas'].split()]
    keys = []
    for x in ideas:
        for k, v in MOD[x]:
            if k not in keys: keys.append(k)
    target = {}   # key -> 변수 (기존 국민정신에서 바로 쓰는 변수)
    if c['mode'] != 'new':
        s, i, j = dm_block(c['file'], c['dm'])
        blk = s[i:j]
        for k, v in re.findall(r'^\t(\w+)\s*=\s*(\S+)', blk, re.M):
            if k in ('icon', 'enable', 'remove_trigger'): continue
            target[k] = v
        add = []
        hk = []
        for k in keys:
            ms = 'TFRKPHN_ms_%s_%s' % (g, k)
            if k not in target:
                add.append('\t%s = %s' % (k, ms)); target[k] = ms
            elif re.match(r'-?[\d.]+$', target[k]):   # 상수 → 변수로
                var = 'TFRKPHN_ms_%s_%s_t' % (g, k)
                blk = re.sub(r'^(\t%s\s*=\s*)\S+' % k, r'\g<1>'+var, blk, flags=re.M)
                hk.append('set_variable = { %s = %s } add_to_variable = { %s = %s }' % (var, target[k], var, ms))
                target[k] = var
            elif c['mode'] in ('samkim', 'nak'):
                hk.append('add_to_variable = { %s = %s }' % (target[k], ms))
        blk = blk + ('\n' + '\n'.join(add) if add else '')
        s = s[:i] + blk + s[j:]; wr(c['file'], s)
        hooks[g] = hk
    else:
        dmnew += ['%s = {' % c['dm'], '\ticon = %s' % c['icon'], '\tenable = { always = yes }']
        dmnew += ['\t%s = TFRKPHN_ms_%s_%s' % (k, g, k) for k in keys] + ['}']
        loc += [' %s:0 "%s"' % (c['dm'], NAME[g][0]), ' %s_desc:0 "%s"' % (c['dm'], NAME[g][1])]
    # 어느 변수에 더하나: 다시 계산하는 국민정신(삼김, 이낙연)은 ms 변수, 그 밖은 바로 대상 변수
    def var(k):
        if c['mode'] in ('cb',) and k in target: return target[k]
        if c['mode'] == 'new': return 'TFRKPHN_ms_%s_%s' % (g, k)
        return 'TFRKPHN_ms_%s_%s' % (g, k)
    if c['mode'] == 'cb':
        pre = 'TFRKPHN_cb_start = yes '
        post = 'if = { limit = { NOT = { has_dynamic_modifier = { modifier = TFRKPHN_cb_mod } } has_country_flag = TFRKPHN_cb_on } add_dynamic_modifier = { modifier = TFRKPHN_cb_mod } } force_update_dynamic_modifier = yes'
    elif c['mode'] == 'nak':
        pre = ''; post = 'TFRKPHN_nak_ms_refresh = yes'
    elif c['mode'] == 'samkim':
        pre = ''; post = ''
    else:
        pre = ''; post = 'if = { limit = { NOT = { has_dynamic_modifier = { modifier = %s } } } add_dynamic_modifier = { modifier = %s } } force_update_dynamic_modifier = yes' % (c['dm'], c['dm'])
    tt = 'TFRKPHN_ms_%s_tt' % g
    nm = NAME[g][0] if g in NAME else None
    for x in ideas:
        adds = ' '.join('add_to_variable = { %s = %s }' % (var(k), fmt(v)) for k, v in MOD[x])
        subs = ' '.join('add_to_variable = { %s = %s }' % (var(k), fmt(-v)) for k, v in MOD[x])
        eff.append('%s = {' % x.replace('TFRKPHN_', 'TFRKPHN_ms_'))
        eff.append('\tif = { limit = { NOT = { has_country_flag = TFRKPHN_msi_%s } }' % x[8:])
        eff.append('\t\tcustom_effect_tooltip = %s effect_tooltip = { add_ideas = %s }' % (tt, x))
        eff.append('\t\thidden_effect = { set_country_flag = TFRKPHN_msi_%s %s%s %s }' % (x[8:], pre, adds, post))
        eff.append('\t}\n}')
        eff.append('%s = {' % x.replace('TFRKPHN_', 'TFRKPHN_ms_rem_'))
        eff.append('\tif = { limit = { has_country_flag = TFRKPHN_msi_%s }' % x[8:])
        eff.append('\t\teffect_tooltip = { remove_ideas = %s }' % x)
        eff.append('\t\thidden_effect = { clr_country_flag = TFRKPHN_msi_%s %s %s }' % (x[8:], subs, post))
        eff.append('\t}\n}')
    dmname = {'kbg': '김부겸 정부의 국정', 'kdy': '김동연 정부의 국정', 'kms': '김무성 정부의 국정', 'cho': '광화문의 동력', 'nak': '민생'}.get(g, nm)
    loc.append(' %s:0 "국민정신 §Y%s§!에 다음 정책이 더해집니다."' % (tt, dmname))

wr('common/scripted_effects/TFRKPHN_ms_scripted_effects.txt', '\n'.join(eff) + '\n')
wr('common/dynamic_modifiers/TFRKPHN_ms_dynamic_modifiers.txt', '\n'.join(dmnew) + '\n')
wr('localisation/korean/TFRKPHN_ms_l_korean.yml', '\n'.join(loc) + '\n', bom=True)

# 삼김: 매주 다시 계산한 뒤 정책 몫을 더한다
p = 'common/on_actions/TFRKPHN_skx_on_actions.txt'; s = rd(p)
s = re.sub(r'^\t\t\tif = \{ limit = \{ has_country_flag = TFRKPHN_samkim_end has_idea = TFRKPHN_sp_\w+ \} remove_ideas = TFRKPHN_sp_\w+ \}\n', '', s, flags=re.M)
for g in ('kbg', 'kdy', 'kms'):
    last = [m for m in re.finditer(r'^(\t+)if = \{ limit = \{ has_completed_focus = \w+ NOT = \{ has_idea = TFRKPHN_sp_%s_\w+ \} \} add_ideas = TFRKPHN_sp_%s_\w+ \}\n' % (g, g), s, re.M)][-1]
    ind = last.group(1)
    s = s[:last.end()] + ''.join(ind + h + '\n' for h in hooks[g]) + ind + 'force_update_dynamic_modifier = yes\n' + s[last.end():]
wr(p, s)
# 이낙연: 민생 값을 다시 계산할 때 정책 몫을 더한다
p = 'common/scripted_effects/TFRKPHN_nak_scripted_effects.txt'; s = rd(p)
a = '\t\tif = { limit = { NOT = { has_dynamic_modifier = { modifier = TFRKPHN_nak_minsaeng } } }'
assert s.count(a) == 1
s = s.replace(a, ''.join('\t\t' + h + '\n' for h in hooks['nak']) + a); wr(p, s)

# 부르는 곳 바꾸기
allx = ['TFRKPHN_'+x for c in G.values() for x in c['ideas'].split()]
pat_add = re.compile(r'\badd_ideas\s*=\s*(%s)\b' % '|'.join(allx))
pat_has = re.compile(r'\bhas_idea\s*=\s*(%s)\b' % '|'.join(allx))
n = 0
for f in glob.glob(R+'common/**/*.txt', recursive=True) + glob.glob(R+'events/*.txt'):
    if '/common/ideas/' in f or f.endswith('TFRKPHN_ms_scripted_effects.txt'): continue
    raw = open(f, 'rb').read(); bom = raw.startswith(b'\xef\xbb\xbf'); s = raw.decode('utf-8-sig')
    t = s.replace('swap_ideas = { remove_idea = TFRKPHN_national_unity_1 add_idea = TFRKPHN_national_unity_2 }',
                  'TFRKPHN_ms_rem_national_unity_1 = yes TFRKPHN_ms_national_unity_2 = yes')
    t = pat_add.sub(lambda m: m.group(1).replace('TFRKPHN_', 'TFRKPHN_ms_') + ' = yes', t)
    t = pat_has.sub(lambda m: 'has_country_flag = TFRKPHN_msi_' + m.group(1)[8:], t)
    if t != s:
        n += 1; open(f, 'wb').write((b'\xef\xbb\xbf' if bom else b'') + t.encode('utf-8')); print('고침', f[len(R):])
print(n, '파일')
