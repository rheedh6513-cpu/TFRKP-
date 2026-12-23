"""홍낙 심상정 분기만 정적으로 읽어 판정. HOI4 엔진 구동 검사가 아니다."""
from pathlib import Path
import collections, itertools, datetime, re, struct, subprocess, sys
root=Path(sys.argv[1] if len(sys.argv)>1 else ".").resolve()
def load(f):
    return (root/f).read_text(encoding='utf-8-sig')
def parse(s):
    tok=iter(re.findall(r'"[^"]*"|[{}=<>]|[^\s{}=<>]+',re.sub(r'#.*','',s)))
    def obj():
        out=[]
        for k in tok:
            if k=='}':return out
            op,v=next(tok),next(tok)
            out.append((k,op,obj() if v=='{' else v))
        return out
    return obj()
def val(body,k):
    return next(v for key,op,v in body if key==k)
def datev(x):return datetime.date(*map(int,x.split('.')))
tr=parse(load('common/scripted_triggers/TFRKPHN_sim_coda.txt'))
on=val(parse(load('common/on_actions/TFRKPHN_sim_coda.txt')),'on_actions')
daily=val(val(on,'on_daily_KOR'),'effect')
weekly=val(val(on,'on_weekly_KOR'),'effect')
file=load('events/TFRKPHN_sim_coda_events.txt')
events={val(e,'id'):e for k,op,e in parse(file) if k=='country_event'}
assert len(events)==15
class Campaign:
    def __init__(self,r,p):
        self.flags={'TFRKPHN_e21_sim_pres','TFRKPHN_sim_reform_open'}
        self.vars={'TFRKPHN_sim_rock':r,'TFRKPHN_sim_people':p}
        self.queue=[]
        self.day=datev('2025.1.1')
        self.leader=True
        self.timeout={}
        self.focus=set()
    def match(self,x):
        k,op,v=x
        if k in ('has_country_flag','has_global_flag'):return v in self.flags
        if k=='has_completed_focus':return v in self.focus
        if k=='original_tag':return v=='KOR'
        if k=='has_focus_tree':return v=='TFRKPHN_sim_tree'
        if k=='has_country_leader':return self.leader and val(v,'character')=='KOR_sim_sang_jung_char'
        if k=='date':return self.day>datev(v) if op=='>' else self.day<datev(v)
        if k=='check_variable':
            (name,comp,num),=v
            assert comp in ('<','>')
            return self.vars[name]>float(num) if comp=='>' else self.vars[name]<float(num)
        if k in ('AND','OR','NOT'):
            return {'AND':all,'OR':any,'NOT':lambda vs:not any(vs)}[k](self.match(y) for y in v)
        if k.startswith('TFRKPHN_sx_'):return all(map(self.match,val(tr,k)))==(v=='yes')
        raise ValueError(x)
    def execute(self,body):
        taken=False
        for k,op,v in body:
            if k=='limit':continue
            if k=='if':taken=False
            if k in ('if','else_if','else'):
                if not taken and (k=='else' or all(map(self.match,val(v,'limit')))):
                    taken=True
                    self.execute(v)
            elif k=='set_country_flag':
                if isinstance(v,str):self.flags.add(v)
                else:
                    self.flags.add(val(v,'flag'))
                    self.timeout[val(v,'flag')]=self.day+datetime.timedelta(days=int(val(v,'days')))
            elif k=='country_event':self.queue.append(val(v,'id'))
            elif k!='add_ideas':raise ValueError(k)
    def cycle(self):
        for k,d in self.timeout.items():
            if d<=self.day:self.flags.discard(k)
        self.execute(weekly)
        for eid in self.queue:
            opts=[o for k,op,o in events[eid] if k=='option' and all(all(map(self.match,v)) for a,_,v in o if a=='trigger')]
            assert len(opts)==(2 if eid=='tfrkphn.7932' else 1)
            for k,op,v in val(opts[0],'hidden_effect'):
                if k=='set_country_flag':self.flags.add(v)
        self.day+=datetime.timedelta(days=7)
counts=collections.Counter()
for gov,gas,r,p in itertools.product(range(7650,7654),['refused','allowed','none'],[0,0.5,3.5,4,5,5.5,6,6.5,9,10],[0,30,44,45,49,50,55,100]):
    c=Campaign(r,p)
    if gas!='none':c.flags.update({'TFRKPHN_sx_sent_7932','TFRKPHN_sx_'+gas})
    c.flags.add('TFRKPHN_sim_ge28_done')
    c.execute(daily)
    assert not c.queue
    # Cabinet handoff is delayed. Changing support here must not affect the frozen result.
    c.vars['TFRKPHN_sim_people']=100-p
    c.flags.update({'TFRKPHN_sim_end_'+str(gov),'TFRKPHN_sim_ended'})
    c.leader=False
    for i in range(3):c.execute(daily)
    c.execute(weekly)
    expect=7945 if gas=='allowed' else 7938 if r<6 or p<50 else 7944 if gas=='refused' else 7946
    assert c.queue==['tfrkphn.'+str(expect)],(c.queue,gov,gas,r,p)
    counts[expect]+=1
print('personal endings by ID',dict(counts),'cases',sum(counts.values()))
for r,p,slow in itertools.product([3.5,4,6],[44,45,50],[False,True]):
    c=Campaign(r,p)
    c.flags.update(['TFRKPHN_sim_fd_passed','TFRKPHN_sim_lb_7_done'])
    if slow:c.flags.add('TFRKPHN_sim_too_slow')
    c.focus.update(['TFRKPHN_sim_nf','TFRKPHN_sim_09','TFRKPHN_sim_t0'])
    while c.day<datev('2028.4.12'):c.cycle()
    ids=[int(e.split('.')[1]) for e in c.queue]
    assert len(set(ids))==len(ids) and len(ids)==10+int(p<45 or slow and r<4)
    assert (7932 in ids)==(p<45 or slow and r<4)
    assert ids.index(7947)<ids.index(7948)<ids.index(7940)<ids.index(7936)<ids.index(7941)
    assert max(ids.index(7935),ids.index(7937))<ids.index(7939)
c=Campaign(0,0)
c.leader=False
for _ in range(188):c.cycle()
assert not c.queue
c=Campaign(0,0)
for _ in range(188):c.cycle()
assert not set(c.queue).intersection({'tfrkphn.'+str(i) for i in [7933,7934,7935,7937,7939]})
print('weekly schedules 18 + 2 negative controls OK')
f='common/national_focus/TFRKPHN_sim_focus.txt'
text=load(f)
baseline=subprocess.check_output(['git','-C',str(root),'show','8312ab4:'+f]).decode()
norm=lambda x:re.sub(r'icon = \w+','icon = CHECKED',x).splitlines()
assert norm(text)==norm(baseline)
gfiles=list((root/'interface').glob('*.gfx'))
gfx='\n'.join(x.read_text(encoding='utf-8-sig',errors='replace') for x in gfiles)
names=collections.Counter(re.findall(r'\bname\s*=\s*"(GFX_\w+)"',gfx))
focus=re.findall(r'icon = (GFX_focus_TFRKPHN_sim_\w+)',text)
assert len(set(focus))==57 and all(names[x]==1 for x in focus)
allpics=[]
for suffix in ('focus','7932_portraits','coda'):
    for key,name in re.findall(r'name = "([^"]+)"\s+texturefile = "([^"]+)"',load(f'interface/TFRKPHN_sim_{suffix}.gfx')):
        assert names[key]==1,key
        data=(root/name).read_bytes()
        assert data.startswith(b'\x89PNG\r\n\x1a\n') and data[25]==6
        width,height=struct.unpack('>II',data[16:24])
        expect=next(dim for path,dim in [('leaders/',(156,210)),('event_pictures/',(500,250)),('super_events/',(982,564)),('ideas/',(64,64)),('goals/',(170,150))] if path in name)
        assert (width,height)==expect,(name,width,height)
        allpics.append(name)
assert len(set(allpics))==78
locfile='localisation/korean/TFRKPHN_sim_coda_l_korean.yml'
assert (root/locfile).read_bytes()[:3]==b'\xef\xbb\xbf'
loc=dict(re.findall(r'^ (\S+):0 "(.*)"$',load(locfile),re.M))
keys=re.findall(r'(?:name|title|desc|text|custom_effect_tooltip) = ([\w.]+)',file)
assert all(a in loc for a in keys)
assert all(names[pic]==1 for pic in re.findall(r'picture = (\w+)',file))
assert all(len(loc[eid+'.d'])>=630 for eid in events)
assert 'tfrkphn.7944.d_first' in loc
for suffix,song in (('STONE','05'),('BUS','11'),('LIGHTS','08'),('TIME','07')):
    token='TFRKPHN_SE_SIM_'+suffix
    assert all(token+ext in loc for ext in ('','_D','_A')) and names['GFX_'+token]==1
    songkey='TFRKPHN_RADIO_TFRKPHN_RADIO_'+song
    assert token in load('common/synchronized_dynamic_tokens/TFRKPHN_tokens.txt').split() and token+' = {}' in load('common/ideas/TFRKPHN_super_events.txt')
    assert re.search('token:'+token+r'\s*}\s+scoped_play_song = "'+songkey+'"',file)
    assert re.search('name = "'+songkey+r'"\s+file = "tfrkphn_radio_'+song+r'\.ogg"',load('music/TFRKPHN_radio/TFRKPHN_radio.asset'))
for g in range(7650,7654):
    assert f'set_country_flag = TFRKPHN_sim_end_{g}' in load('events/TFRKPHN_sim_end_events.txt')
print('15 events, 57 focus icons, 78 textures, 4 music references OK. Original focus effects preserved.')
