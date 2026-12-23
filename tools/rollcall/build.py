"""Generate Hong's roll call from the fixed scenario rosters. Run from any directory."""
from pathlib import Path
from collections import Counter
import csv, subprocess, sys

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
P = ('PPP', 'DP', 'JP', 'PP', 'ORP', 'Ind')
DEFECTORS = frozenset(('김재섭', '구자룡', '박정훈'))  # 7657 세 장의 탈당계
SEATS = [(103,183,6,3,0,5), (104,182,6,3,0,5), (199,94,3,4,0,0),
         (164,122,4,8,0,2), (138,146,6,8,0,2)]
rows = list(csv.DictReader((HERE/'rosters.tsv').read_text(encoding='utf-8').splitlines(), delimiter='\t'))
rosters = [[r for r in rows if int(r['roster']) == n] for n in range(5)]
for lineup,seats in zip(rosters,SEATS):
    count=Counter(r['party'] for r in lineup)
    assert tuple(count[p] for p in P)==seats
    assert len(lineup)==len(set(r['name'] for r in lineup))==300
    assert all(r['other'] in ('1','2','3') for r in lineup)

def write(path,s):
    # Short prefixes are expanded only in game output.
    s=s.replace('RC_', 'TFRKPHN_rc_').replace('BL_', 'TFRKPHN_bl_')
    assert s.count('{')==s.count('}'),path
    (ROOT/path).write_text(s.rstrip()+'\n', encoding='utf-8-sig' if path.endswith('.yml') else 'utf-8')

def check(a,op,b):
    return f'check_variable = {{ {a} {op} {b} }}'

def any_change(field,source):
    return ' '.join('NOT = { '+check('RC_'+field+p,'=',source.format(p))+' }' for p in P)

def ranks(lineup, split=False):
    # Keep the alphabetical sprite slot fixed. Only the vote order changes.
    def key(i):
        r=lineup[i]
        party='Ind' if split and r['name'] in DEFECTORS else r['party']
        return P.index(party),r['priority'],r['other'],r['seat'],i
    return {slot:rank for rank,slot in enumerate(sorted(range(len(lineup)),key=key))}

def paint_lineup(n,lineup):
    normal=ranks(lineup)
    def cells(indices,slots,indent):
        lines=[]
        for i in slots:
            lines.append(
                f'{indent}set_temp_variable = {{ rc_index = {indices[i]} }} '
                f'set_temp_variable = {{ rc_other = {lineup[i]["other"]} }} '
                f'RC_cell = yes set_variable = {{ RC_frame{i+1} = {1+n*20+i%5*4} }} '
                f'add_to_variable = {{ RC_frame{i+1} = rc_add }}\n')
        return ''.join(lines)
    if n<2:
        return cells(normal,range(len(lineup)),'        ')
    assert {r['name'] for r in lineup if r['party']=='PPP' and r['name'] in DEFECTORS}==DEFECTORS
    split=ranks(lineup,True)
    moved=[i for i in range(len(lineup)) if normal[i]!=split[i]]
    # The flag is set five days before 7657. Only the option changes the
    # independent seat count, which 7655 leaves intact in all four outcomes.
    applied=check('KOR_NatAsm_Ind_seats','=',SEATS[n][-1]+len(DEFECTORS))
    s=cells(normal,[i for i in range(len(lineup)) if normal[i]==split[i]],'        ')
    s+='        if = { limit = { has_country_flag = TFRKPHN_hg_split '+applied+' }\n'
    s+=cells(split,moved,'            ')
    s+='        }\n        else = {\n'
    s+=cells(normal,moved,'            ')
    return s+'        }\n'

def logic():
    # Keep the single rounded chamber total. Don't round every caucus separately.
    # On a rate increase freeze prior supporters and every unaffected caucus.
    s='''# tools/rollcall/build.py
RC_sync = {
    if = {
        limit = { has_country_flag = BL_on BL_VALID }
        set_temp_variable = { rc_layout = 1 }
        if = { limit = { OR = { has_country_flag = TFRKPHN_ge2024_done has_country_flag = KOR_election_of_NA_2024 } }
            if = { limit = { has_country_flag = KOR_election_of_NA_2024_tw_win } set_temp_variable = { rc_layout = 3 } }
            else_if = { limit = { has_country_flag = TFRKPHN_ge22_war } set_temp_variable = { rc_layout = 4 } }
            else = {
                # Legacy saves without route flags. Events 7655 and 7657 only move seats within this sum.
                set_temp_variable = { rc_core = KOR_NatAsm_PPP_seats }
                add_to_temp_variable = { rc_core = KOR_NatAsm_DP_seats }
                add_to_temp_variable = { rc_core = KOR_NatAsm_Ind_seats }
                if = { limit = { OR = { check_variable = { KOR_NatAsm_PPP_seats = 199 } check_variable = { rc_core = 293 } } } set_temp_variable = { rc_layout = 3 } }
                else_if = { limit = { OR = { check_variable = { KOR_NatAsm_PPP_seats = 164 } check_variable = { rc_core = 288 } } } set_temp_variable = { rc_layout = 4 } }
                else = { set_temp_variable = { rc_layout = 5 } }
            }
        }
        else_if = { limit = { OR = { has_global_flag = TFRKPHN_le22_seats check_variable = { KOR_NatAsm_PPP_seats = 104 } } } set_temp_variable = { rc_layout = 2 } }
        set_temp_variable = { rc_reset = 0 }
        if = { limit = { OR = {
            NOT = { has_country_flag = RC_ready }
            NOT = { check_variable = { RC_revision = 3 } }
            NOT = { check_variable = { RC_bill = BL_cur } }
            NOT = { check_variable = { RC_layout = rc_layout } }
            NOT = { check_variable = { RC_status = 0 } }
            SEAT_CHANGE
        } } set_temp_variable = { rc_reset = 1 } }
        if = { limit = { OR = { check_variable = { rc_reset = 1 } RATE_CHANGE } }
            set_variable = { RC_revision = 3 }
            set_variable = { RC_layout = rc_layout }
            set_variable = { RC_bill = BL_cur }
            set_variable = { RC_status = 0 }
            set_variable = { RC_term = 21 }
            if = { limit = { check_variable = { rc_layout > 2 } } set_variable = { RC_term = 22 } }
            RC_allocate = yes
            RC_paint = yes
            set_country_flag = RC_ready
        }
        else = { set_variable = { BL_yes = RC_yes } }
    }
    else_if = { limit = { has_country_flag = BL_on } clr_country_flag = RC_ready clr_country_flag = RC_open }
}
RC_finish = {
    if = { limit = { has_country_flag = RC_ready }
        if = { limit = { is_ai = no } set_country_flag = RC_open }
        set_variable = { RC_status = 1 }
        if = { limit = { check_variable = { BL_yes < BL_need } } set_variable = { RC_status = 2 } }
    }
}
RC_allocate = {
    set_temp_variable = { rc_gap = BL_yes }
'''.replace('BL_VALID','check_variable = { BL_all = 300 } OR = { '+' '.join(check('KOR_NatAsm_'+p+'_seats','>',0) for p in P)+' }').replace('SEAT_CHANGE',any_change('seats','KOR_NatAsm_{}_seats')).replace('RATE_CHANGE',any_change('rate','BL_f{}'))
    for p in P:
        s+=f'''    set_variable = {{ RC_seats{p} = KOR_NatAsm_{p}_seats }}
    set_temp_variable = {{ rc_raw{p} = KOR_NatAsm_{p}_seats }}
    multiply_temp_variable = {{ rc_raw{p} = BL_f{p} }}
    set_temp_variable = {{ rc_min{p} = RC_y{p} }}
    set_temp_variable = {{ rc_max{p} = RC_y{p} }}
    if = {{ limit = {{ check_variable = {{ rc_reset = 1 }} }}
        set_temp_variable = {{ rc_min{p} = 0 }}
        set_temp_variable = {{ rc_max{p} = KOR_NatAsm_{p}_seats }}
    }}
    else_if = {{ limit = {{ check_variable = {{ BL_f{p} > RC_rate{p} }} }} set_temp_variable = {{ rc_max{p} = KOR_NatAsm_{p}_seats }} }}
    else_if = {{ limit = {{ check_variable = {{ BL_f{p} < RC_rate{p} }} }} set_temp_variable = {{ rc_min{p} = 0 }} }}
    set_variable = {{ RC_rate{p} = BL_f{p} }}
    set_variable = {{ RC_y{p} = rc_raw{p} }}
    round_variable = RC_y{p}
    if = {{ limit = {{ check_variable = {{ RC_y{p} < rc_min{p} }} }} set_variable = {{ RC_y{p} = rc_min{p} }} }}
    if = {{ limit = {{ check_variable = {{ RC_y{p} > rc_max{p} }} }} set_variable = {{ RC_y{p} = rc_max{p} }} }}
    subtract_from_temp_variable = {{ rc_gap = RC_y{p} }}
    set_temp_variable = {{ rc_diff{p} = rc_raw{p} }}
    subtract_from_temp_variable = {{ rc_diff{p} = RC_y{p} }}
'''
    for direction,op in [('up','>'),('down','<')]:
        s+=('    if = { limit = { check_variable = { rc_gap '+op+' 0 } } RC_'+direction+' = yes }\n')*6
    s+='''    # If the target caucus is saturated keep other parties locked.
    subtract_from_variable = { BL_yes = rc_gap }
    set_variable = { RC_yes = BL_yes }
    set_variable = { RC_rest = RC_yes }
    subtract_from_variable = { RC_rest = RC_yPPP }
    subtract_from_variable = { RC_rest = RC_yDP }
    set_variable = { RC_need = BL_need }
    set_temp_variable = { rc_cursor = 0 }
'''
    for p in P:
        s+=f'''    set_temp_variable = {{ rc_endyes{p} = rc_cursor }}
    add_to_temp_variable = {{ rc_endyes{p} = RC_y{p} }}
    add_to_temp_variable = {{ rc_cursor = KOR_NatAsm_{p}_seats }}
    set_temp_variable = {{ rc_end{p} = rc_cursor }}
'''
    s+='}\n'
    for direction,op,limit,cmp,base,delta in [('up','>','max','<',-301,1),('down','<','min','>',301,-1)]:
        s+=f'RC_{direction} = {{\n    set_temp_variable = {{ rc_best = {base} }}\n    set_temp_variable = {{ rc_choice = 0 }}\n'
        for i,p in enumerate(P,1):
            s+=f'''    if = {{ limit = {{ check_variable = {{ RC_y{p} {cmp} rc_{limit}{p} }} check_variable = {{ rc_diff{p} {op} rc_best }} }}
        set_temp_variable = {{ rc_choice = {i} }} set_temp_variable = {{ rc_best = rc_diff{p} }}
    }}
'''
        for i,p in enumerate(P,1):
            s+=f'''    if = {{ limit = {{ check_variable = {{ rc_choice = {i} }} }}
        add_to_variable = {{ RC_y{p} = {delta} }} add_to_temp_variable = {{ rc_diff{p} = {-delta} }} add_to_temp_variable = {{ rc_gap = {-delta} }}
    }}
'''
        s+='}\n'
    # HOI4 scripted effects take no arguments ($NAME$ is rejected at load), so RC_paint puts the
    # member's place and fallback vote in rc_index and rc_other, and RC_cell answers in rc_add.
    s+='''RC_cell = {
    set_temp_variable = { rc_add = 0 }
    if = { limit = { NOT = { OR = {
'''
    for i,p in enumerate(P):
        lo='NOT = { '+check('rc_end'+P[i-1],'>','rc_index')+' } ' if i else ''
        s+='        AND = { '+lo+check('rc_endyes'+p,'>','rc_index')+' }\n'
    s+='''    } } }
        set_temp_variable = { rc_add = rc_other }
        if = { limit = { check_variable = { rc_other = 3 } } add_to_variable = { RC_abs = 1 } }
        else_if = { limit = { check_variable = { rc_other = 2 } } add_to_variable = { RC_abst = 1 } }
        else = { add_to_variable = { RC_no = 1 } }
    }
}
RC_paint = {
    set_variable = { RC_abs = 0 }
    set_variable = { RC_abst = 0 }
    set_variable = { RC_no = 0 }
'''
    for n,lineup in enumerate(rosters):
        s+='    '+('else_if' if n else 'if')+' = { limit = { check_variable = { RC_layout = '+str(n+1)+' } }\n'
        s+=paint_lineup(n,lineup)
        s+='    }\n'
    s+='''    set_variable = { RC_here = 300 }
    subtract_from_variable = { RC_here = RC_abs }
    set_variable = { RC_gap = RC_yes }
    subtract_from_variable = { RC_gap = RC_need }
    if = { limit = { check_variable = { RC_gap < 0 } } multiply_variable = { RC_gap = -1 } }
}
'''
    return s

def interface():
    gui='''guiTypes = {
    containerWindowType = {
        name = "RC_controls"
        size = { width = 500 height = 44 }
        buttonType = { name = "RC_toggle" position = { x = 5 y = 2 } spriteType = "GFX_RC_switch" clicksound = click_default pdx_tooltip = "RC_hint" }
    }
    containerWindowType = {
        name = "RC_board"
        orientation = center_up
        position = { x = -580 y = 100 }
        size = { width = 1160 height = 586 }
        moveable = yes
        background = { name = "background" spriteType = "GFX_RC_board" }
        buttonType = { name = "RC_close" position = { x = 1045 y = 539 } spriteType = "GFX_RC_close" clicksound = click_default }
'''
    sg='''scripted_gui = {
    RC_panel = {
        context_type = decision_category
        window_name = "RC_controls"
        ai_enabled = { always = no }
        triggers = {
            RC_toggle_click_enabled = { OR = { has_country_flag = BL_on has_country_flag = RC_ready } }
        }
        effects = {
            RC_toggle_click = {
                if = { limit = { has_country_flag = RC_open } clr_country_flag = RC_open }
                else = {
                    if = { limit = { has_country_flag = BL_on } BL_count = yes }
                    if = { limit = { has_country_flag = RC_ready } set_country_flag = RC_open }
                }
            }
        }
    }
    RC_window = {
        context_type = player_context
        parent_window_token = top_bar
        window_name = "RC_board"
        visible = { original_tag = KOR has_country_flag = RC_ready has_country_flag = RC_open has_country_flag = TFRKP_HN_hong_president }
        ai_enabled = { always = no }
        effects = { RC_close_click = { clr_country_flag = RC_open } }
        properties = {
'''
    gfx='spriteTypes = {\n'
    for name in ['board','switch','close']+[f'strip{i}' for i in range(60)]:
        frames=' noOfFrames = 100' if name.startswith('strip') else ''
        gfx+=f'    spriteType = {{ name = "GFX_RC_{name}" texturefile = "gfx/interface/TFRKPHN_rollcall/{name}.png"{frames} }}\n'
    def box(key,x,y,w,font=18,align='left'):
        return f'        instantTextBoxType = {{ name = "RC_{key}" position = {{ x = {x} y = {y} }} text = "RC_{key}" font = "hoi_{font}mbs" format = {align} maxWidth = {w} maxHeight = 26 alwaystransparent = yes }}\n'
    gui+=box('heading',217,16,620)+box('title',28,60,800)+box('state',916,60,212,18,'right')
    for i,key in enumerate(['total','here','yes','no','abst']):
        gui+=box('text_'+key,16+226*i,106,224,18,'center')
    for i in range(300):
        x=18+(i%10)*56+(i//150)*569
        y=145+(i%150//10)*25
        gui+=f'        iconType = {{ name = "RC_member{i+1}" position = {{ x = {x} y = {y} }} spriteType = "GFX_RC_strip{i//5}" alwaystransparent = yes }}\n'
        sg+=f'            RC_member{i+1} = {{ frame = RC_frame{i+1} }}\n'
    gui+=box('absent',28,547,151)+box('threshold',195,547,190)+box('distance',400,547,163)+box('parties',572,548,451,16,'right')
    write('interface/TFRKPHN_rollcall.gui',gui+'    }\n}\n')
    write('interface/TFRKPHN_rollcall.gfx',gfx+'}\n')
    write('common/scripted_guis/TFRKPHN_rollcall.txt',sg+'        }\n    }\n}\n')
    sl='defined_text = {\n    name = RC_billname\n'
    for n in range(1,12):
        sl+=f'    text = {{ trigger = {{ check_variable = {{ RC_bill = {n} }} }} localization_key = BL_name_{n} }}\n'
    sl+='''    text = { localization_key = BL_name_0 }
}
defined_text = {
    name = RC_result
    text = { trigger = { check_variable = { RC_status = 1 } } localization_key = RC_pass }
    text = { trigger = { check_variable = { RC_status = 2 } } localization_key = RC_fail }
    text = { localization_key = RC_live }
}
defined_text = {
    name = RC_balance
    text = { trigger = { check_variable = { RC_yes < RC_need } } localization_key = RC_short }
    text = { trigger = { check_variable = { RC_yes = RC_need } } localization_key = RC_exact }
    text = { localization_key = RC_over }
}
'''
    write('common/scripted_localisation/TFRKPHN_rollcall.txt',sl)
    write('localisation/korean/TFRKPHN_rollcall_l_korean.yml','''l_korean:
 RC_hint:0 "토론 중인 법안의 예상 표결이나 마지막 표결 결과를 봅니다. 협상으로 찬성표를 확보하면 해당 의원의 이름이 녹색으로 바뀝니다."
 RC_heading:0 "제[?RC_term|0]대 국회    /    홍준표 정부"
 RC_title:0 "제[?RC_bill|0]호    [RC_billname]"
 RC_state:0 "[RC_result]"
 RC_pass:0 "§G가결§!"
 RC_fail:0 "§R부결§!"
 RC_live:0 "토론 중    [?BL_days|0]일 남음"
 RC_text_total:0 "재적   300인"
 RC_text_here:0 "재석   [?RC_here|0]인"
 RC_text_yes:0 "§G찬성   [?RC_yes|0]인§!"
 RC_text_no:0 "§R반대   [?RC_no|0]인§!"
 RC_text_abst:0 "§Y기권   [?RC_abst|0]인§!"
 RC_absent:0 "불참   [?RC_abs|0]인"
 RC_threshold:0 "가결 기준   [?RC_need|0]표"
 RC_distance:0 "[RC_balance]"
 RC_short:0 "§R[?RC_gap|0]표 부족§!"
 RC_exact:0 "§G가결선 도달§!"
 RC_over:0 "§G[?RC_gap|0]표 초과§!"
 RC_parties:0 "찬성    국민의힘 [?RC_yPPP|0]    민주당 [?RC_yDP|0]    그 외 [?RC_rest|0]"
''')

if __name__=='__main__':
    write('common/scripted_effects/TFRKPHN_rollcall.txt',logic())
    interface()
    if '--scripts-only' not in sys.argv:
        subprocess.run(['node',str(HERE/'assets.cjs')],check=True)
