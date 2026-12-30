"""홍낙모드 조원진 리워크 삭제 대상과 선거 분기 점검. 모드 루트에서 실행."""
from pathlib import Path
import json, re, sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else '.').resolve()
sys.dont_write_bytecode = True
sys.path.insert(0, str(root/'tools/chk'))
from pdx import parse

def script(path):
    content = (root/path).read_text(encoding='utf-8-sig')
    tree, errors = parse(content, path)
    assert not errors, (path, errors)
    return tree

def ids(block):
    return {x.get('id').val for x in block.walk() if x.key=='country_event' and x.get('id')}

def flags(block):
    return {x.val for x in block.walk() if x.key=='set_country_flag' and not x.is_block()}

retired = re.compile(r'\btfrkphn\.(?:7170|7171|7179|7183)\b|\bTFRKPHN_orp_floor(?:_on)?\b')
for folder in ['common','events']:
    for path in (root/folder).rglob('*.txt'):
        assert not retired.search(path.read_text(encoding='utf-8-sig',errors='replace')), path
local = {}
for path in sorted((root/'localisation/korean').rglob('*.yml'),key=lambda f: ('replace/' in str(f),f.name)):
    if '_my_' in path.name:
        continue
    for key,v in re.findall(r'^ (\S+):[0-9]* "(.*)"',path.read_text(encoding='utf-8-sig',errors='replace'),re.M):
        assert not retired.match(key), (key,path)
        local[key] = v

focus = script('common/national_focus/TFRKPHN_cho_focus.txt')
nodes = {node.get('id').val:node for tree in focus.all('focus_tree') for node in tree.all('focus')}
def calls(n):
    return ids(nodes['TFRKPHN_cho_'+n])
assert 'tfrkphn.7954' in calls('16') and 'tfrkphn.7404' in calls('17')
assert {'tfrkphn.7955','tfrkphn.7950'} <= calls('19')
assert {'tfrkphn.7894','tfrkphn.7173'} <= calls('20')
assert calls('21')==calls('k21')=={'tfrkphn.7972'}
assert 'TFRKPHN_cho_handover' in nodes
for prefix,flag in [('', 'kjt'), ('k','kmu')]:
    children=[n for n in nodes.values() if any(f.val=='TFRKPHN_cho_'+prefix+'21' for x in n.all('prerequisite') for f in x.all('focus'))]
    assert len(children)==4 and all(n.get('available').get('has_country_flag').val=='TFRKPHN_'+flag+'_pres' for n in children)

events={}
for filename in ['cho2','cho4','impeach','cho','cho3','kmu','cho_succession','heir_scale','cho_curtain','cho_yeltsin']:
    path=root/'events'/('TFRKPHN_'+filename+'_events.txt')
    if not path.exists():
        continue
    for node in script(path).all('country_event'):
        key=int(node.get('id').val.split('.')[-1])
        assert key not in events,key
        events[key]=node
for src,dst in [(7041,7971),(7166,7271),(7955,7950),(7950,7951),(7951,7952),(7952,7734),(7734,7735),(7735,7172),(7894,7284)]:
    if src in events:
        assert f'tfrkphn.{dst}' in ids(events[src]),(src,dst)
assert 'TFRKPHN_dpk_split' in flags(events[7131])
assert all(c.key!='set_variable' or not c.get('KOR_NatAsm_DP_seats') for c in events[7131].walk())
assert any(c.key=='TFRKPHN_ge7166' for c in events[7166].walk())
assert not any('floor' in f for f in flags(script('common/scripted_effects/TFRKPHN_orp_floor_scripted_effects.txt')))
assert '다른 선거가 있어도' not in local['TFRKPHN_7166_seat_tt']
opts=events[7972].all('option')
assert len(opts)==3 and all(o.get('name').val in local for o in opts)
a,b,c=opts
assert a.get('trigger').get('NOT').get('has_country_flag').val==b.get('trigger').get('has_country_flag').val=='TFRKPHN_kmu_route'
assert not c.get('trigger')
pending='TFRKPHN_cho_kbg_elected'
for opt in opts:
    effects=opt.get('hidden_effect')
    assert ids(opt)=={'tfrkphn.7983'}
    assert [n.key for n in effects.val]==(['set_country_flag'] if opt is c else [])+['country_event']
    assert flags(opt)==({pending} if opt is c else set())
last=events[7983]
assert last.get('fire_only_once').val==last.get('is_triggered_only').val=='yes'
assert local[last.get('title').val]=='동지'
assert '대표님은 어느 당에 내십니까?' in local[last.get('desc').val]
answer,=last.all('option')
assert local[answer.get('name').val]=='그러게요. 내가 나갔지요.'
handover=answer.get('hidden_effect')
opposition=handover.get('if')
assert opposition.get('limit').get('has_country_flag').val==pending
assert pending in {n.val for n in opposition.all('clr_country_flag')}
assert not ids(opposition) and opposition.get('TFRKPHN_lead_kbg_char').val=='yes'
assert {'TFRKPHN_cho_removed','TFRKPHN_cho2_end','TFRKPHN_cho_handover_end'}<=flags(opposition)
assert opposition.get('load_focus_tree').get('tree').val=='TFRKPHN_cho_handover_tree'
incumbent=handover.get('else')
assert incumbent.get('if').get('limit').get('has_country_flag').val=='TFRKPHN_kmu_route'
for block,num,unit,delay in [(incumbent.get('if'),7285,'hours',6),(incumbent.get('else'),7174,'days',1),(incumbent,7524,'days',3)]:
    event,=block.all('country_event')
    assert event.get('id').val==f'tfrkphn.{num}' and event.get(unit).val==str(delay)
for k in [7073,7172,7173,7187,7203,7284,7972]:
    v=json.loads('"'+local[f'tfrkphn.{k}.d']+'"')
    assert not any(s in v for s in ['질산','단임 제한을 풀어','폭력 사태의 책임','경찰서 한쪽에 사무실']),k
for k in ['tfrkphn.7285.d','tfrkphn.7285.d27','tfrkphn.7174.d','TFRKPHN_pe_kjt_tt','TFRKPHN_pe_kmu_tt']:
    assert not re.search(r'5[38](?:퍼센트|%)|3분의 2를 넘는 의석',local[k]),k
assert len(local['tfrkphn.7972.d'])>=630
print('OK: retired IDs, localizations, first election, succession, three result paths and focus gates')
