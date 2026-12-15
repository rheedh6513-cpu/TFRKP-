W='/home/claude/work/'
def edit(p,f):
    raw=open(p,'rb').read(); bom=raw[:3]==b'\xef\xbb\xbf'; s=raw.decode('utf-8-sig'); s2=f(s)
    if s2!=s: open(p,'wb').write((b'\xef\xbb\xbf' if bom else b'')+s2.encode())
G=' NOT = { has_country_flag = TFRKPHN_hjr_formed } NOT = { has_country_flag = TFRKPHN_dpk_dissolved } NOT = { has_country_flag = TFRKPHN_woo_pres }'
def oa(s):
    a='if = { limit = { original_tag = KOR date > 2026.4.3 date < 2026.6.1 NOT = { has_country_flag = TFRKPHN_l6_started } has_country_flag = TFRKPHN_gj_merged }'
    if 'TFRKPHN_gj_merged'+G in s: return s
    assert s.count(a)==1
    return s.replace(a,a[:-2]+G+' }',1)
edit(W+'common/on_actions/TFRKPHN_on_actions.txt',oa)
def tri(s):
    a='NOT = { has_country_flag = TFRKPHN_l6_started } OR = { AND = { has_country_flag = TFRKPHN_e21_ahn'
    if G.strip() in s: return s
    assert s.count(a)==1
    return s.replace(a,'NOT = { has_country_flag = TFRKPHN_l6_started }'+G+' OR = { AND = { has_country_flag = TFRKPHN_e21_ahn',1)
edit(W+'common/on_actions/TFRKPHN_tri_local_on_actions.txt',tri)
print('ok')
