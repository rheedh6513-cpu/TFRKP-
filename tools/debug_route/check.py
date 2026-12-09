# -*- coding: utf-8 -*-
# [안내] 우공 후계 엔딩 갈래 정적 점검. 실제 파일의 갈림 조건과 중점 allow_branch 를 읽어,
#  수치 격자 전체에서 엔딩 줄기 첫 칸이 정확히 하나만 보이는지 확인한다. 게임을 돌리지 않는 근사 점검이다.
import os, re, itertools
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
F = open(R + 'common/national_focus/TFRKPHN_cho_focus.txt', encoding='utf-8-sig').read()
E3 = open(R + 'events/TFRKPHN_cho3_events.txt', encoding='utf-8').read()
EK = open(R + 'events/TFRKPHN_kmu_events.txt', encoding='utf-8').read()

def block(text, start, op='{', cl='}'):
    i = text.index(op, start); d = 0
    for j in range(i, len(text)):
        d += (text[j] == op) - (text[j] == cl)
        if d == 0: return text[i + 1:j]

def allow(fid):
    i = F.index(f'\t\tid = TFRKPHN_cho_{fid}\n'); j = F.index('allow_branch =', i)
    return block(F, j)

def ev_cond(c, flags, v):
    """아주 작은 평가기: has_country_flag, has_variable, check_variable, NOT, OR, AND, has_global_flag(거짓)."""
    c = c.strip(); i = 0; res = True
    toks = re.findall(r'NOT = \{|OR = \{|AND = \{|has_country_flag = \w+|has_global_flag = \w+|has_variable = \w+|check_variable = \{[^}]*\}', c)
    # 괄호 구조를 재귀로 처리
    def parse(s):
        out = []; k = 0
        while k < len(s):
            m = re.match(r'\s*(NOT|OR|AND) = \{', s[k:])
            if m:
                st = k + m.end() - 1; inner = block(s, st); out.append((m.group(1), parse(inner))); k = st + len(inner) + 2; continue
            m = re.match(r'\s*has_country_flag = (\w+)', s[k:])
            if m: out.append(('F', m.group(1))); k += m.end(); continue
            m = re.match(r'\s*has_global_flag = (\w+)', s[k:])
            if m: out.append(('G', m.group(1))); k += m.end(); continue
            m = re.match(r'\s*has_variable = (\w+)', s[k:])
            if m: out.append(('V', m.group(1))); k += m.end(); continue
            m = re.match(r'\s*check_variable = \{ (\w+) ([<>]) ([\d.]+) \}', s[k:])
            if m: out.append(('C', m.groups())); k += m.end(); continue
            k += 1
        return out
    def ev(n):
        t, a = n
        if t == 'F': return a in flags
        if t == 'G': return False
        if t == 'V': return a in v
        if t == 'C': x = v.get(a[0], 0); return x > float(a[2]) if a[1] == '>' else x < float(a[2])
        if t == 'NOT': return not all(ev(x) for x in a)
        if t == 'OR': return any(ev(x) for x in a)
        if t == 'AND': return all(ev(x) for x in a)
    return all(ev(n) for n in parse(c))

def opt_blocks(text, eid):
    i = text.index(f'id = tfrkphn.{eid}\n'); body = block(text, i - 20 if False else text.index('{', text.rindex('country_event', 0, i)))
    return [block(body, m.start()) for m in re.finditer(r'option = \{', body)]

def run_effect(eff, flags, v):
    """option 또는 hidden_effect 안의 set_country_flag 를, if/else 를 따라 적용한다."""
    k = 0; prev = None
    while k < len(eff):
        m = re.match(r'\s*(if|else_if|else) = \{', eff[k:])
        if m:
            st = k + m.end() - 1; inner = block(eff, st); kind = m.group(1)
            if kind == 'if' or (kind == 'else_if' and prev is False):
                lim = re.match(r'\s*limit = \{', inner); lb = block(inner, inner.index('{')) if lim else ''
                ok = ev_cond(lb, flags, v); rest = inner[inner.index(lb) + len(lb) + 1:] if lim else inner
                if ok: run_effect(rest, flags, v)
                prev = ok
            elif kind == 'else' and prev is False:
                run_effect(inner, flags, v); prev = True
            k = st + len(inner) + 2; continue
        m = re.match(r'\s*hidden_effect = \{', eff[k:])
        if m:
            st = k + m.end() - 1; inner = block(eff, st); run_effect(inner, flags, v); k = st + len(inner) + 2; continue
        m = re.match(r'\s*set_country_flag = (\w+)', eff[k:])
        if m: flags.add(m.group(1)); k += m.end(); continue
        m = re.match(r'\s*clr_country_flag = (\w+)', eff[k:])
        if m: flags.discard(m.group(1)); k += m.end(); continue
        k += 1

def visible(starts, flags):
    return [s for s in starts if ev_cond(allow(s), flags | {'TFRKPHN_gaw_end_test'}, {})]

bad = 0; seen = {}
# 김진태: 7180 의 각 선택지
KJT = ['eh0', 'pp0', 'ef0', 'kl0']
ru = re.search(r'TFRKPHN_ru_hold = \{(.*?)\n\}', open(R + 'common/scripted_triggers/TFRKPHN_ru_end_scripted_triggers.txt', encoding='utf-8').read(), re.S).group(1)
for real, cr, cut in itertools.product(range(15, 70, 1), range(20, 90, 5), (0, 1)):
    v = {'TFRKPHN_kp_real': real, 'TFRKPHN_cr': cr, 'TFRKPHN_kp_show': 70}
    base = {'TFRKPHN_kjt_line_cut'} if cut else set()
    hold = ev_cond(ru, base, v)
    for o in opt_blocks(E3, 7180):
        tr = re.search(r'trigger = \{', o)
        if tr:
            tb = block(o, tr.start() + len('trigger = ') - 1)
            ok = hold if 'TFRKPHN_ru_hold = yes' in tb and 'NOT' not in tb else (not hold) if 'TFRKPHN_ru_hold' in tb else ev_cond(tb, base, v)
            if not ok: continue
        fl = set(base); run_effect(o, fl, v)
        vis = visible(KJT, fl)
        name = re.search(r'name = (\S+)', o).group(1)
        seen.setdefault(tuple(vis), set()).add(name)
        if len(vis) != 1: bad += 1; print('김진태 이상', real, cr, cut, name, vis)
print('김진태 줄기:', {k: sorted(v) for k, v in seen.items()})
# 김문수: 7291
KMU = ['kh0', 'ky0', 'kf0', 'km0', 'ka0', 'kd0']; seen = {}
o = opt_blocks(EK, 7291)[0]
for vote, lab, cr, debt, chalk, signed in itertools.product((40, 55), range(10, 90, 4), range(20, 90, 5), (30, 70, 90), (0, 1), (0, 1)):
    v = {'TFRKPHN_kv_vote': vote, 'TFRKPHN_kv_labor': lab, 'TFRKPHN_cr': cr, 'TFRKPHN_kb_debt': debt}
    fl = {'TFRKPHN_kv_init'} | ({'TFRKPHN_kmu_chalk'} if chalk else set()) | ({'TFRKPHN_kmu_ml_signed'} if signed else set())
    run_effect(o, fl, v)
    vis = visible(KMU, fl)
    seen.setdefault(tuple(vis), 0); seen[tuple(vis)] += 1
    if len(vis) != 1: bad += 1; print('김문수 이상', vote, lab, cr, debt, chalk, signed, vis, sorted(x for x in fl if 'path' in x))
print('김문수 줄기 (경우 수):', seen)
print('문제', bad)
