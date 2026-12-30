"""Exercise the generated Paradox script, including per-member sprite offsets."""
from build import ROOT, SEATS, P, rosters
import sys, itertools, json, math
sys.path.insert(0,str(ROOT/'tools/chk'))
import pdx
def parse(path):
    tree,err=pdx.parse((ROOT/path).read_text(encoding='utf-8-sig'))
    assert not err,err[:3]
    return tree
rc='TFRKPHN_rc_'
bl='TFRKPHN_bl_'
nodes={node.key:node for filename in ['TFRKPHN_rollcall','TFRKPHN_tnoh_scripted_effects']
       for node in parse('common/scripted_effects/'+filename+'.txt').val}
dec=parse('common/decisions/TFRKPHN_tnoh_decisions.txt').get(bl+'category')
def compile_expr(expr):
    assert '$' not in expr,expr
    return lambda v,args: expr
def val(expr):
    assert '$' not in expr,expr
    try:
        n=float(expr)
        return lambda v,args:n
    except ValueError:
        return lambda v,args:v.get(expr,0)
def test(n):
    k=n.key
    if k=='check_variable':
        a=n.val[0];get=val(a.val)
        import operator
        cmp={'=':operator.eq,'>':operator.gt,'<':operator.lt}[a.op]
        return lambda v,args: cmp(v.get(a.key,0),get(v,args))
    if k in ('has_country_flag','has_global_flag','has_variable'):
        return lambda v,args:n.val in v
    if k=='is_ai':return lambda v,args:n.val=='no'
    parts=[test(a) for a in n.val]
    assert k in ('limit','OR','AND','NOT'),k
    if k=='OR':return lambda v,args:any(f(v,args) for f in parts)
    if k=='NOT':return lambda v,args:not any(f(v,args) for f in parts)
    return lambda v,args:all(f(v,args) for f in parts)
def effect(n):
    k=n.key
    if k in ('set_country_flag','clr_country_flag'):
        if k.startswith('set'):return lambda v,a:v.update({n.val:1})
        return lambda v,a:v.pop(n.val,None)
    if k in ('round_variable','round_temp_variable'):
        return lambda v,a:v.update({n.val:math.floor(v[n.val]+.5000001)})
    if k=='clamp_variable':
        x=n.get('var').val
        return lambda v,a:v.update({x:max(float(n.get('min').val),min(v[x],float(n.get('max').val)))})
    if k.endswith('_variable'):
        x=n.val[0];get=val(x.val);name=compile_expr(x.key)
        op={'set':lambda l,r:r,'add':lambda l,r:l+r,'subtract':lambda l,r:l-r,'divide':lambda l,r:l/r,'multiply':lambda l,r:l*r}[k.split('_')[0]]
        def change(v,a):
            key=name(v,a)
            v[key]=round(op(v.get(key,0),get(v,a)),5)
        return change
    if k=='country_event':return lambda v,a:v.update(event=n.get('id').val)
    if k in nodes:
        assert not n.is_block() and n.val=='yes',(k,'scripted effects take no arguments in HOI4')
        return lambda v,a:run[k](v,{})
    assert k in ('custom_effect_tooltip','add_stability','TFRKPHN_lij_tire_dec','KOR_rerender_NatAsm'),k
    return lambda v,a:None
def block(n):
    seq=[]
    for x in n.val:
        if x.key=='limit':continue
        if x.key in ('if','else_if','else'):
            if x.key=='if':
                group=[]
                def branch(v,a,group=group):
                    for cond,action in group:
                        if cond(v,a):action(v,a);break
                seq.append(branch)
            group.append((test(x.get('limit')) if x.get('limit') else lambda v,a:True,block(x)))
        elif x.key=='hidden_effect':seq.append(block(x))
        else:seq.append(effect(x))
    def go(v,a=None):
        for fn in seq:fn(v,a)
    return go
run={k:block(n) for k,n in nodes.items() if k.startswith(rc) or k in [bl+i for i in ['next','count','daily','add']]}
actions={k:block(dec.get(bl+'d_'+k).get('complete_effect').get('hidden_effect')) for k in ['whip','dp','small','tv','pm']}
# The prime minister's balance-of-power change is independent of the vote.
run['TFRKPHN_pq_shift']=lambda v,a:None
def seats(v,t):
    for p,s in zip(P,SEATS[t]):v['KOR_NatAsm_'+p+'_seats']=s
    if t>=2:v['TFRKPHN_ge2024_done']=1
    if t==1:v['TFRKPHN_le22_seats']=1
def fresh(t,b):
    v={bl+'q'+str(b):1}
    seats(v,t)
    run[bl+'next'](v)
    return v
def check(v,t):
    assert v[rc+'layout']==t+1
    votes=[]
    for i,r in enumerate(rosters[t]):
        state=int(v[rc+'frame'+str(i+1)])-1-t*20-i%5*4
        assert state in (0,int(r['other'])),(i,state)
        votes.append(state)
    assert [votes.count(c) for c in range(4)]==[v[rc+k] for k in ['yes','no','abst','abs']]
    assert votes.count(0)==v[bl+'yes']==sum(v[rc+'y'+p] for p in P)
    assert 300-votes.count(3)==v[rc+'here']
    assert v[rc+'need']==151
    return votes
def changed(v,t,before,k):
    actions[k](v)
    after=check(v,t)
    for r,x,y in zip(rosters[t],before,after):
        if x==y:continue
        assert y==0 and r['party'] in {'whip':('PPP',),'dp':('DP',),'small':P[2:],'pm':P,'tv':P}[k],(t,k,r,x,y)
    return after
def caucuses(v,t):
    # With exactly one party voting yes, read its membership back from sprites.
    groups={}
    for party in P:
        w=v.copy()
        for p in P:w[bl+'f'+p]=int(p==party)
        run[bl+'count'](w)
        groups[party]={r['name'] for r,x in zip(rosters[t],check(w,t)) if x==0}
        assert len(groups[party])==w['KOR_NatAsm_'+party+'_seats']
    assert len(set.union(*groups.values()))==300
    return groups

def story():
    by_elections={'이재명':('DP','계양구 을'),'김한규':('DP','제주시 을'),
                  '안철수':('PPP','성남시 분당구 갑'),'박정하':('PPP','원주시 갑'),
                  '장동혁':('PPP','보령시·서천군'),'이인선':('PPP','수성구 을'),
                  '김영선':('PPP','창원시 의창구'),'조원진':('PPP','달서구 병')}
    winners={r['name']:(r['party'],r['seat']) for r in rosters[1]}
    assert by_elections.items()<=winners.items()
    assert '김용판' not in winners and all(r['name'] != '조원진' for r in rosters[0])
    assert [next(r['name'] for r in rosters[t] if r['seat']=='달서구 병') for t in (0,1)]==['김용판','조원진']
    # Run the real 7655 and 7657 effects, excluding the base mod's seat diagram.
    effects=parse('common/scripted_effects/TFRKPHN_hong_le26_scripted_effects.txt')
    events=parse('events/TFRKPHN_hong_le26_events.txt')
    event=next(e for e in events.all('country_event') if e.get('id').val=='tfrkphn.7657')
    apply=block(effects.get('TFRKPHN_hg_le26_apply'))
    leave=block(event.get('option').get('hidden_effect'))
    names={'김재섭','구자룡','박정훈'}
    for t in range(2,5):
        lineup=rosters[t]
        assert len({r['seat'] for r in lineup})==300
        assert sum('비례' in r['seat'] for r in lineup)==46
        districts={r['seat']:(r['name'],r['party']) for r in lineup}
        assert districts['경기도 화성시 을']==(('공영운','DP') if t==2 else ('이준석','PPP'))
        assert ('천하람','PP') in {(r['name'],r['party']) for r in lineup}
        assert districts['인천광역시 계양구 을']==('이재명','DP')
        assert districts['경기도 성남시 분당구 갑']==('안철수','PP')
        assert districts['경기도 고양시 갑']==('심상정','JP')
        assert all('비례' not in r['seat'] for r in lineup if r['name'] in names)
        actual={p:{r['name'] for r in lineup if r['party']==p} for p in P}
        for grade,delta in enumerate([-3,-2,0,1],1):
            v=fresh(t,6)
            if t==2:v['KOR_election_of_NA_2024_tw_win']=1
            if t==3:v['TFRKPHN_ge22_war']=1
            v['TFRKPHN_hg_g']=grade
            apply(v)
            assert v['KOR_NatAsm_PPP_seats']==SEATS[t][0]+delta
            before=caucuses(v,t)
            if delta==0:assert before==actual
            assert names|{'윤재옥','윤상현'}|({'이준석'} if t>2 else set())<=before['PPP']
            assert '이재명' in before['DP']
            v['TFRKPHN_hg_split']=1
            assert caucuses(v,t)==before
            run[bl+'count'](v)
            leave(v)
            run[bl+'count'](v)
            check(v,t)
            expected=dict(before,PPP=before['PPP']-names,Ind=before['Ind']|names)
            assert caucuses(v,t)==expected
            # A legacy save with vote frames from the older roster must repaint.
            v.pop('KOR_election_of_NA_2024_tw_win',None)
            v.pop('TFRKPHN_ge22_war',None)
            v.pop(rc+'revision',None)
            v[rc+'frame1']=0
            run[bl+'count'](v)
            check(v,t)
    print('8 by-elections, 3 rosters and 12 post-election party splits OK')

def main():
    story()
    for filename in ['interface/TFRKPHN_rollcall.gui','interface/TFRKPHN_rollcall.gfx','common/scripted_guis/TFRKPHN_rollcall.txt','common/scripted_localisation/TFRKPHN_rollcall.txt']:parse(filename)
    for t,b in itertools.product(range(5),range(1,12)):
        v=fresh(t,b)
        before=check(v,t)
        assert v[bl+'yes']==math.floor(.500001+sum(v[bl+'f'+p]*s for p,s in zip(P,SEATS[t])))
        run[bl+'count'](v)
        assert before==check(v,t)
        assert before==check(fresh(t,b),t)
        for k in actions:changed(v.copy(),t,before,k)
        for k in ('whip','dp','small','tv','pm','whip','dp','whip'):
            before=changed(v,t,before,k)
        if b==6:
            w=fresh(t,6);nums=[w[bl+'yes']]
            print('layout',t+1,'q6', [w[rc+k] for k in ['yes','no','abst','abs']])
            for k in ['whip','dp']:actions[k](w);nums.append(w[bl+'yes'])
            if t==1:assert nums==[138,147,168],nums
            if t==2:assert nums[0]==195
    for t,b,days,event in [(1,6,1,7384),(2,6,45,7385),(1,6,1,7385)]:
        v=fresh(t,b)
        if t==1 and event==7385:actions['dp'](v)
        v[bl+'days']=days
        run[bl+'daily'](v)
        assert v['event']=='tfrkphn.'+str(event) and rc+'open' in v
        assert v[rc+'status']==(1 if event==7385 else 2)
        assert bl+'on' not in v
        v[bl+'cur']=0;v[bl+'q6']=1
        run[bl+'next'](v)
        assert v[rc+'status']==0 and check(v,t)==check(fresh(t,b),t)
    for target,b,steps in [(150,6,['pm']),(151,6,['small','pm']),(179,2,['tv','pm']),(180,9,['whip','tv'])]:
        v=fresh(0,b)
        for k in steps:actions[k](v)
        assert v[bl+'yes']==target
        run[bl+'daily'](v)
        assert ('event' in v)==(target==180)
        if target<180:
            assert v[bl+'days']==44
            v[bl+'days']=1
            run[bl+'daily'](v)
        assert v['event']==('tfrkphn.7385' if target>=151 else 'tfrkphn.7384')
    # A rounded extra vote cannot come from a different party when all
    # members of the party being whipped already support the bill.
    v=fresh(0,3)
    old=check(v,0)
    for _ in range(3):old=changed(v,0,old,'whip')
    assert v[rc+'yPPP']==103
    run[bl+'daily'](v)
    assert check(v,0)==old
    # An existing save with a debate but no roll call should initialise on tick.
    v=fresh(1,6)
    for key in list(v):
        if key.startswith(rc) or key.startswith('rc_'):del v[key]
    run[bl+'daily'](v)
    assert check(v,1)==check(fresh(1,6),1)
    w=fresh(0,6)
    for t in [1,2]:
        seats(w,t);run[bl+'count'](w)
        assert check(w,t)==check(fresh(t,6),t)
    print('55 initial votes, 275 decision checks, 440 cumulative decisions and rollovers OK')
    if len(sys.argv)>1:
        v=fresh(1,6);stages=[v.copy()]
        for k in ['whip','dp']:actions[k](v);stages.append(v.copy())
        stages.append(fresh(2,6));run[bl+'daily'](stages[-1])
        open(sys.argv[1],'w').write(json.dumps(stages))
if __name__=='__main__':main()
