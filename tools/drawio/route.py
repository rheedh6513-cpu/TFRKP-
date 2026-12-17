# -*- coding: utf-8 -*-
# [안내] 홍 개입 루트 갈림길을 draw.io 파일로 (2026-12-18 사용자 "드로우아이오 만들어줘"). python3 route.py 출력.drawio
import sys, html
out = sys.argv[1]
C = {'start': '#f8cecc;strokeColor=#b85450', 'win': '#dae8fc;strokeColor=#6c8ebf', 'lee': '#d5e8d4;strokeColor=#82b366', 'oh': '#e1d5e7;strokeColor=#9673a6',
     'lose': '#ffe6cc;strokeColor=#d79b00', 'third': '#fff2cc;strokeColor=#d6b656', 'cho': '#f5f5f5;strokeColor=#666666', 'woo': '#dae8fc;strokeColor=#6c8ebf', 'end': '#ffffff;strokeColor=#b85450;dashed=1'}
N = []  # (id, x, y, w, h, 글, 색)
E = []  # (from, to, 글)
def n(i, x, y, t, c, w=170, h=56): N.append((i, x, y, w, h, t, c))
def e(a, b, t=''): E.append((a, b, t))
# 시작
n('s0', 900, 20, '홍준표 대통령 (2022)', 'start', 200)
n('s1', 900, 110, '대만 개입<br>대만지원법, 양안전쟁 참전', 'start', 220, 60)
e('s0', 's1')
# 승전
n('w0', 420, 220, '승전<br>승리의 날', 'win')
n('w1', 420, 310, '진, 충, 보, 국 네 갈래<br>홍준표 트리 80칸', 'win', 190)
n('w2', 420, 400, '개헌 논의<br>대쪽의 조언 (이회창)', 'win', 190)
n('w3', 420, 490, '2027 경선<br>당내 저울: 친홍계 대 소장파', 'win', 220)
n('w4', 680, 490, '빈 대표 자리<br>윤한홍 / 유승민', 'win')
n('w5', 680, 400, '달성의 사저 (박근혜)', 'win')
e('s1', 'w0', '이기면'); e('w0', 'w1'); e('w1', 'w2'); e('w2', 'w3'); e('w3', 'w4', '이준석 출마'); e('w0', 'w5', '전쟁 뒤')
# 이인제
n('l0', 220, 600, '이인제 정부<br>제21대 대통령', 'lee')
n('l1', 120, 690, '북진과 통일<br>대아대전', 'lee')
n('l2', 320, 690, '맞상대 이재명<br>참패 시 정청래, 김민석', 'lee', 190)
n('l3', 120, 780, '대통령의 건강<br>과로 100', 'lee')
n('l4', 120, 870, '국가장<br>정진석 권한대행', 'end')
n('l5', 320, 780, '백두에서 한라를 걷네<br>(통일 결말)', 'end', 190)
e('w3', 'l0', '봉투 속 이름: 이인제'); e('l0', 'l1'); e('l0', 'l2'); e('l1', 'l3'); e('l3', 'l4', '쓰러지면'); e('l2', 'l5')
# 오세훈
n('o0', 620, 600, '오세훈 정부<br>제21대 대통령', 'oh')
n('o1', 520, 690, '다시 성장<br>2030 대아대전', 'oh')
n('o2', 730, 690, '내가 건 비상, 부르면 간다<br>(홍준표 전 대통령)', 'oh', 200)
n('o3', 520, 780, '동대문의 오후<br>피습 시도', 'oh')
n('o4', 520, 870, '탄핵소추안<br>가결 / 부결', 'oh')
n('o5', 730, 780, '끝까지 채운 임기<br>(결말)', 'end')
e('w3', 'o0', '봉투 속 이름: 오세훈'); e('o0', 'o1'); e('o0', 'o2'); e('o1', 'o3'); e('o3', 'o4'); e('o2', 'o5')
# 패전
n('d0', 1380, 220, '패전<br>최악의 결과', 'lose')
n('d1', 1380, 310, '책임회피 / 역공', 'lose')
n('d2', 1380, 400, '탄핵소추안 가결<br>찬성 200표', 'lose')
n('d3', 1380, 490, '제21대 대통령 선거<br>(조기 대선)', 'lose', 190)
e('s1', 'd0', '지면'); e('d0', 'd1'); e('d1', 'd2'); e('d2', 'd3')
# 제3지대
n('t0', 1090, 600, '제3지대 단일화', 'third')
n('a0', 990, 690, '안철수 정부<br>제3지대 대통령', 'third')
n('a1', 990, 780, '결말 다섯<br>제3의 길, 또 하나의 여당,<br>원점, 흡수, 히든(아리스)', 'end', 190, 70)
n('m0', 1200, 690, '심상정 정부<br>10대 개혁', 'third')
n('m1', 1200, 780, '시지프스의 바위<br>결말 넷', 'end')
e('d3', 't0', '협상 성공'); e('t0', 'a0', '안철수'); e('t0', 'm0', '심상정'); e('a0', 'a1'); e('m0', 'm1')
# 조원진
n('c0', 1560, 600, '조원진 정부<br>우리공화당', 'cho')
n('c1', 1560, 690, '광화문의 대통령<br>민주당 강제 해산', 'cho')
n('c2', 1560, 780, '국회 해산 명령<br>국회의장 담화, 봉쇄', 'cho')
n('c3', 1400, 880, '여의도 진입<br>국회 포격', 'cho')
n('c4', 1400, 970, '장기 집권<br>김진태 / 김문수', 'cho')
n('c5', 1400, 1060, '발포 명령을 내리지 않는다<br>인정 (결말)', 'end', 200)
n('c6', 1720, 880, '물러선 대통령<br>파면', 'cho')
e('d3', 'c0', '협상 실패'); e('c0', 'c1'); e('c1', 'c2'); e('c2', 'c3', '진입'); e('c3', 'c4'); e('c4', 'c5'); e('c2', 'c6', '물러섬')
# 헌정 회복과 삼김
n('u0', 1720, 970, '우원식<br>헌정 회복을 위한 임시 지도자', 'woo', 210)
n('u1', 1720, 1060, '여의도 협약, 국민 헌법', 'woo', 190)
n('k0', 1720, 1150, '세 사람의 시대<br>신민당, 단일화 협상', 'woo', 190)
n('k1', 1530, 1250, '김부겸<br>개혁의 칼', 'woo')
n('k2', 1720, 1250, '김동연<br>빚을 갚는 나라', 'woo')
n('k3', 1910, 1250, '김무성<br>내각제의 꿈', 'woo')
n('k4', 1720, 1350, '다음 대통령 다섯', 'end')
e('c6', 'u0'); e('u0', 'u1'); e('u1', 'k0'); e('k0', 'k1'); e('k0', 'k2'); e('k0', 'k3'); e('k1', 'k4'); e('k2', 'k4'); e('k3', 'k4')

cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
cells.append('<mxCell id="title" value="TFR Korea Plus: Hong Nak, 홍 개입 루트 갈림길" style="text;html=1;fontSize=22;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="20" y="20" width="520" height="40" as="geometry"/></mxCell>')
for i, x, y, w, h, t, c in N:
    st = 'rounded=1;whiteSpace=wrap;html=1;fontSize=12;fillColor=%s;' % C[c]
    cells.append('<mxCell id="%s" value="%s" style="%s" vertex="1" parent="1"><mxGeometry x="%d" y="%d" width="%d" height="%d" as="geometry"/></mxCell>' % (i, html.escape(t, quote=True), st, x - w // 2, y, w, h))
for k, (a, b, t) in enumerate(E):
    st = 'edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;endArrow=block;fontSize=10;'
    cells.append('<mxCell id="e%d" value="%s" style="%s" edge="1" parent="1" source="%s" target="%s"><mxGeometry relative="1" as="geometry"/></mxCell>' % (k, html.escape(t, quote=True), st, a, b))
xml = '<mxfile host="app.diagrams.net"><diagram name="홍 개입 루트"><mxGraphModel dx="1600" dy="1000" grid="1" gridSize="10" page="1" pageScale="1" pageWidth="2100" pageHeight="1500"><root>%s</root></mxGraphModel></diagram></mxfile>' % ''.join(cells)
open(out, 'w', encoding='utf-8').write(xml)
print(len(N), len(E))
