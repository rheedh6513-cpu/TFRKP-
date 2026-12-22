"""Bind independent, real-time presentation windows to the existing election results."""
from pathlib import Path
from collections import OrderedDict
root=Path(__file__).resolve().parents[2]
prefix='TFRKPHN_ge22_tv'
def save(where,text):
    assert text.count('{')==text.count('}')
    (root/where).write_text(text.replace('TV_',prefix+'_'),encoding='utf-8')
gfx=OrderedDict()
gui=['guiTypes = {']
sg=['scripted_gui = {']
def sprite(key,n=1,fps=0):
    ty='frameAnimatedSpriteType' if fps else 'spriteType'
    anim=f' noOfFrames = {n} animation_rate_fps = {fps} looping = no play_on_show = yes pause_on_loop = 0.0' if fps else ''
    gfx[key]=f'    {ty} = {{ name = "GFX_TV_{key}" texturefile = "gfx/interface/{prefix}/{key}.png"{anim} }}'
def window(route,final):
    ident='TV_'+str(route)+('_final' if final else '_play')
    def icon(texture,x,y,n=1,fps=0,button=False):
        sprite(texture,n,fps)
        type_='buttonType' if button else 'iconType'
        tail='clicksound = click_default' if button else 'alwaystransparent = yes'
        gui.append(f'        {type_} = {{ name = "{ident}_{texture}" position = {{ x = {x} y = {y} }} spriteType = "GFX_TV_{texture}" {tail} }}')
    gui.append(f'''    containerWindowType = {{
        name = "{ident}_window"
        orientation = center_up
        position = {{ x = -544 y = 64 }}
        size = {{ width = 1088 height = 654 }}
        moveable = yes
        background = {{ name = "background" spriteType = "GFX_TV_result{route}" }}''')
    sprite(f'result{route}')
    if final:
        icon(f'result{route}',0,0)
    else:
        for j in range(8):icon(f'show{route}_{j}',136*j,0,40,1)
        for j in range(64):icon('crawl'+f'_{j}',17*j,584,320,8)
    icon('footer',0,612)
    action='replay' if final else 'skip'
    icon(action,846,617,button=True)
    icon('exit',994,617,button=True)
    gui.append('    }')
    see='has_country_flag = TV_final' if final else 'NOT = { has_country_flag = TV_final }'
    change='clr_country_flag' if final else 'set_country_flag'
    sg.append(f'''    {ident} = {{
        context_type = player_context
        parent_window_token = top_bar
        window_name = "{ident}_window"
        visible = {{ original_tag = KOR has_country_flag = TV_open check_variable = {{ TV_route = {route} }} {see} }}
        ai_enabled = {{ always = no }}
        effects = {{
            {ident}_{action}_click = {{ {change} = TV_final }}
            {ident}_exit_click = {{ clr_country_flag = TV_open clr_country_flag = TV_final }}
        }}
    }}''')
for route in [2,3,4]:
    for final in [False,True]:
        window(route,final)
save(f'interface/{prefix}.gfx','spriteTypes = {\n'+'\n'.join(gfx.values())+'\n}\n')
save(f'interface/{prefix}.gui','\n'.join(gui)+'\n}\n')
save(f'common/scripted_guis/{prefix}.txt','\n'.join(sg)+'\n}\n')
# Gate every route on the actual result. No election flags, balance changes or timeouts in the GUI.
from collections import Counter
import csv
with (root/'tools/rollcall/rosters.tsv').open(encoding='utf-8') as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
effect=['''TV_start = {
    if = {
        limit = { original_tag = KOR is_ai = no has_country_flag = TFRKP_HN_hong_president NOT = { has_country_flag = TV_seen } }
        set_variable = { TV_route = 0 }''']
for route in [2,3,4]:
    counts=Counter(r['party'] for r in rows if r['roster']==str(route))
    assert sum(counts.values())==300
    checks='\n'.join(f'                check_variable = {{ KOR_NatAsm_{p}_seats = {counts[p]} }}' for p in ['PPP','DP','PP','JP','Ind'])
    effect.append('''        if = {
            limit = {
                OR = { NOT = { has_variable = KOR_NatAsm_ORP_seats } check_variable = { KOR_NatAsm_ORP_seats = 0 } }
'''+checks+'\n            }\n            set_variable = { TV_route = '+str(route)+' }\n        }')
effect.append('''        if = {
            limit = { check_variable = { TV_route > 0 } }
            set_country_flag = TV_seen
            clr_country_flag = TV_final
            set_country_flag = TV_open
        }
    }
}
''')
save(f'common/scripted_effects/{prefix}.txt','\n'.join(effect))
