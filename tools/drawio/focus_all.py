# -*- coding: utf-8 -*-
# [안내] 홍낙의 모든 중점 트리를 draw.io 한 파일에 트리마다 한 쪽씩 (2026-12-18 사용자 "모든 중점 다 넣어서 만들어줘").
# python3 focus_all.py 출력.drawio . 본편 한국 트리(TFR_national_focus_KOR)는 뺀다.
import re, sys, html
W0 = '/home/claude/work/'
sys.path.insert(0, W0 + 'tools/woo_le26')
exec(open(W0 + 'tools/bluehouse/build.py', encoding='utf-8').read().split("L=load(); out=[]")[0].replace("or f==OUT", ""))
L = load()
PAGES = [('hong', '01 홍준표', '#f8cecc;strokeColor=#b85450'), ('lee_in_je', '02 이인제', '#d5e8d4;strokeColor=#82b366'), ('hmp', '03 홍문표', '#d5e8d4;strokeColor=#82b366'),
         ('oh_se_hoon', '04 오세훈', '#e1d5e7;strokeColor=#9673a6'), ('rok_gaw', '05 대아대전', '#f8cecc;strokeColor=#b85450'), ('ljh', '06 이정현 (임시)', '#d5e8d4;strokeColor=#82b366'),
         ('cho_won_jin', '07 조원진 (패전 직후)', '#f5f5f5;strokeColor=#666666'), ('cho', '08 조원진', '#f5f5f5;strokeColor=#666666'), ('hwang_kyo_ahn', '09 황교안', '#f5f5f5;strokeColor=#666666'),
         ('ahn_cheol_soo', '10 안철수', '#fff2cc;strokeColor=#d6b656'), ('sim', '11 심상정', '#ffe6cc;strokeColor=#d79b00'), ('nec', '12 국가비상위원회', '#fff2cc;strokeColor=#d6b656'),
         ('woo_init', '13 우원식 초기', '#dae8fc;strokeColor=#6c8ebf'), ('woo', '14 우원식', '#dae8fc;strokeColor=#6c8ebf'), ('kbg', '15 김부겸', '#dae8fc;strokeColor=#6c8ebf'),
         ('kdy', '16 김동연', '#dae8fc;strokeColor=#6c8ebf'), ('kms', '17 김무성', '#dae8fc;strokeColor=#6c8ebf'), ('n2kbg', '18 다음 대통령 김부겸', '#dae8fc;strokeColor=#6c8ebf'),
         ('n2kdy', '19 다음 대통령 김동연', '#dae8fc;strokeColor=#6c8ebf'), ('n2hng', '20 다음 대통령 홍남기', '#dae8fc;strokeColor=#6c8ebf'), ('n2ijs', '21 다음 대통령 임종석', '#dae8fc;strokeColor=#6c8ebf'),
         ('n2kys', '22 다음 대통령 (소수 여당)', '#dae8fc;strokeColor=#6c8ebf'), ('nak', '23 이낙연', '#dae8fc;strokeColor=#6c8ebf'), ('chung_acting', '24 정진석 권한대행', '#d5e8d4;strokeColor=#82b366'),
         ('ggg', '25 구국군 비상지휘부', '#f5f5f5;strokeColor=#666666')]
CW, CH, BW, BH = 190, 120, 172, 70
def parse(path):
    raw = open(path, encoding='utf-8-sig').read(); F = {}
    for m in re.finditer(r'\n\t(?:focus|shared_focus)\s*=\s*\{', raw):
        i = m.end(); d = 1
        while d: d += (raw[i] == '{') - (raw[i] == '}'); i += 1
        b = re.sub(r'#[^\n]*', '', raw[m.end():i]); fid = re.search(r'\bid\s*=\s*(\S+)', b).group(1)
        g = lambda k, dv=None: (re.search(r'\b%s\s*=\s*(-?[\d.]+)' % k, b) or [None, dv])[1]
        F[fid] = dict(x=int(float(g('x', 0))), y=int(float(g('y', 0))), cost=float(g('cost', 10)),
                      rel=(re.search(r'relative_position_id\s*=\s*(\S+)', b) or [None, None])[1],
                      pre=[re.findall(r'focus\s*=\s*(\S+)', x) for x in re.findall(r'prerequisite\s*=\s*\{([^}]*)\}', b)],
                      mx=re.findall(r'focus\s*=\s*(\S+)', ' '.join(re.findall(r'mutually_exclusive\s*=\s*\{([^}]*)\}', b))))
    def ab(k, seen=()):
        v = F[k]
        if v['rel'] and v['rel'] in F and k not in seen:
            px, py = ab(v['rel'], seen + (k,)); return px + v['x'], py + v['y']
        return v['x'], v['y']
    for k in F: F[k]['ax'], F[k]['ay'] = ab(k)
    return F
diagrams = []; total = 0
for key, title, col in PAGES:
    F = parse(W0 + 'common/national_focus/TFRKPHN_%s_focus.txt' % key); total += len(F)
    x0 = min(v['ax'] for v in F.values()); y0 = min(v['ay'] for v in F.values())
    ids = {k: 'f%d' % n for n, k in enumerate(F)}
    cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>',
             '<mxCell id="t" value="%s (%d칸)" style="text;html=1;fontSize=20;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="20" y="10" width="600" height="36" as="geometry"/></mxCell>' % (html.escape(title), len(F))]
    for k, v in F.items():
        nm = L.get(k, k); short = re.sub(r'^TFRKP_?HN_(%s_)?' % key, '', k)
        val = '<b>%s</b><br><font style="font-size:10px;color:#555555">%s · %d일</font>' % (html.escape(nm), html.escape(short), int(v['cost'] * 7))
        st = 'rounded=1;whiteSpace=wrap;html=1;fontSize=12;fillColor=%s;' % col
        cells.append('<mxCell id="%s" value="%s" style="%s" vertex="1" parent="1"><mxGeometry x="%d" y="%d" width="%d" height="%d" as="geometry"/></mxCell>' % (ids[k], html.escape(val, quote=True), st, 20 + (v['ax'] - x0) * CW, 70 + (v['ay'] - y0) * CH, BW, BH))
    ec = 0
    for k, v in F.items():
        for g in v['pre']:
            for p in g:
                if p not in F: continue
                st = 'edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;endArrow=block;' + ('' if len(g) == 1 else 'dashed=1;strokeColor=#3c78d8;')
                cells.append('<mxCell id="e%d" style="%s" edge="1" parent="1" source="%s" target="%s"><mxGeometry relative="1" as="geometry"/></mxCell>' % (ec, st, ids[p], ids[k])); ec += 1
        for o in v['mx']:
            if o in F and o > k:
                cells.append('<mxCell id="e%d" style="endArrow=none;html=1;strokeColor=#cc0000;dashed=1;strokeWidth=2;" edge="1" parent="1" source="%s" target="%s"><mxGeometry relative="1" as="geometry"/></mxCell>' % (ec, ids[k], ids[o])); ec += 1
    pw = 60 + (max(v['ax'] for v in F.values()) - x0 + 1) * CW; ph = 120 + (max(v['ay'] for v in F.values()) - y0 + 1) * CH
    diagrams.append('<diagram name="%s"><mxGraphModel grid="1" gridSize="10" page="1" pageWidth="%d" pageHeight="%d"><root>%s</root></mxGraphModel></diagram>' % (html.escape(title, quote=True), pw, ph, ''.join(cells)))
    print(title, len(F))
open(sys.argv[1], 'w', encoding='utf-8').write('<mxfile host="app.diagrams.net">%s</mxfile>' % ''.join(diagrams))
print('합계', total)
