# -*- coding: utf-8 -*-
# [안내] 홍준표 루트의 조갑제 칼럼 셋 (사용자 2026-12-09 12시 53분 "홍 루트에서도 3개정도 넣어 / 3각 홍준표 이인제 오세훈").
# 김문수 7305처럼 대통령이 물러날 때 마지막으로 나오는 칼럼. 글은 Claude가 2024년 이후 조갑제 문체로 쓴 것.
#   7588 홍준표 퇴임: 2027 대선 뒤 이인제나 오세훈 트리가 들어서면 사흘 뒤. 전쟁 결과에 따라 한 문단이 바뀐다.
#   7589 이인제 퇴임: 중점 「백두에서 한라를 걷네」(통일 결말 561) 사흘 뒤.
#   7590 오세훈 퇴임: 중점 「미래」 또는 「끝까지」 가운데 먼저 끝난 쪽 사흘 뒤.
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
HDR = '# [안내] 홍준표 루트 조갑제 칼럼 셋. tools/cho_gj/hong3.py 가 만든다.\n'
BY = '§g조갑제닷컴 대표 조갑제§!'
END = '§g조갑제닷컴§!'

def wr(p, s, bom=False):
    with open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n') as f: f.write(s)

EV = {
 7588: dict(t='말은 잊히고 기록은 남는다', pic=3,
  title='홍준표의 오 년은 말보다 기록으로 남는다',
  body=[
   '홍준표 대통령이 오늘 청와대를 나왔다. 오 년, 1,826일이다. 취임사에서 그는 사법시험 부활과 노동 개혁, 핵공유를 약속했다. 약속은 법안이 되어 국회로 갔고, 청와대와 총리공관은 오 년 내내 줄다리기를 했다.',
   '[TFRKPHN_cgj_hong_war]',
   '홍준표는 말이 많은 대통령이었다. 페이스북 한 줄에 기사가 수십 개 붙었다. 말은 다음 날이면 잊힌다. 기록은 남는다. 국무회의록, 법안 표결 기록, 전사자 명단. 역사는 이 세 가지로 그를 잴 것이다.',
   '그는 광장의 확성기에 마이크를 넘겨주지 않았다. 계엄을 외치는 사람들과 부정선거를 외치는 사람들이 연단을 내달라고 할 때 그는 끝내 내주지 않았다. 보수 대통령이 한 일 가운데 가장 덜 알려진 일이고, 가장 잘한 일이다.',
   '후임 정부가 할 일은 하나다. 전임자의 말을 지우는 것이 아니라 기록을 이어받는 것이다. 헌법, 사실, 상식. 이 셋을 놓치면 오 년 뒤 청와대를 나오는 사람은 다른 당의 대통령일 것이다.'],
  a='기록을 넘겨받는다.', eff='add_political_power = 25'),
 7589: dict(t='가장 늙은 대통령', pic=2,
  title='경선 불복의 사나이가 통일 대통령이 되었다',
  body=[
   '이인제 대통령이 오늘 청와대를 나왔다. 압록강의 포성이 멎었고, 한반도는 하나의 나라가 되었다. 그는 이 나라에서 가장 늙은 대통령이었다.',
   '1997년 그는 당 경선에서 지고 탈당해 대선에 나갔다. 그 뒤 이십 년 동안 그의 이름 앞에는 경선 불복이라는 말이 붙어 다녔다. 당적을 여러 번 바꾼 그를 두고 정치권은 불사조라고 비꼬았다. 그런 사람이 통일 대통령이 되었다. 역사는 가끔 이렇게 농담을 한다.',
   '통일은 끝이 아니다. 청구서의 시작이다. 북쪽의 공장은 멈춰 있고, 철길은 녹슬었고, 주민 장부는 비어 있다. 남쪽이 칠십 년 걸려 만든 것을 북쪽은 몇 년 안에 따라잡으라는 요구를 받을 것이다.',
   '통일 한국의 적은 둘이다. 북쪽을 점령지로 보는 극우, 무너진 체제를 그리워하는 극좌. 둘 다 헌법 제3조와 제4조를 읽지 않은 사람들이다. 영토는 한반도이고, 통일은 자유민주적 기본질서 위에서 한다. 이 두 줄이면 충분하다.',
   '[TFRKPHN_cgj_se_lee]',
   '통일은 북쪽 주민이 처음으로 자유선거에서 표를 던지는 날 끝난다. 그날까지 다음 정부는 승전 기념식을 미뤄야 한다.'],
  a='늙은 대통령이 떠난다.', eff=''),
 7590: dict(t='끝까지 채운 임기', pic=1,
  title='서울시장의 눈으로 나라를 본 대통령',
  body=[
   '오세훈 대통령이 오늘 임기를 마쳤다. 2011년 8월 그는 무상급식 주민투표에서 투표율 33.3퍼센트를 넘기지 못했고, 약속대로 서울시장직을 내놓았다. 투표율은 25.7퍼센트였다. 이번에는 임기를 끝까지 채웠다.',
   '그는 나라를 서울시처럼 운영했다. 다리, 하천, 지하철, 메가시티. 이 방식의 장점은 성과가 숫자로 보인다는 것이다. 단점은 숫자로 보이지 않는 것을 놓친다는 것이다. 지방의 빈집과 공단의 야간조는 준공식 사진에 나오지 않는다.',
   '보수가 그에게 배울 점이 하나 있다. 그는 극우의 표를 구걸하지 않았다. 중도의 표로 이겼다. 수도권에서 이기는 보수만이 정권을 지킨다. 광화문 확성기에 기대는 보수는 영남 몇 곳에서만 이긴다.',
   '[TFRKPHN_cgj_se_oh]'],	# 성적표 결말에 따라 (tools/succ_end/build.py)
  a='지하철을 타고 집으로 간다.', eff=''),
}

WAR = [
 ('has_country_flag = KOR_lee_taiwan_war_victory', '대만 해협의 전쟁에서 이겼다. 이긴 전쟁에도 청구서는 온다. 전쟁 빚, 보훈 부담, 대만 재건 약속이 다음 정부의 책상에 고스란히 남았다. 승전 기념식의 박수는 한 달이면 그친다. 이자는 그치지 않는다.'),
 ('has_country_flag = KOR_lee_taiwan_war_defeat', '대만 해협의 전쟁에서 졌다. 탄핵소추안이 국회 문턱까지 갔다가 돌아섰다. 그가 백 일을 버틴 것은 그의 능력 덕분이 아니라 헌법 절차 덕분이었다. 패전의 책임은 탄핵이 아니라 기록이 물을 것이다.'),
 ('always = yes', '대만 해협의 전쟁은 그의 임기를 둘로 갈랐다. 전쟁 전의 대통령과 전쟁 뒤의 대통령은 같은 사람이 아니었다.'),
]

COND = {
 7588: 'OR = { has_focus_tree = TFRKPHN_lee_in_je_tree has_focus_tree = TFRKPHN_oh_se_hoon_tree }',
 7589: 'has_completed_focus = TFRKPHN_lee_in_je_g4 NOT = { has_country_flag = TFRKPHN_hmp_pres }',
 7590: 'OR = { has_completed_focus = TFRKPHN_oh_se_hoon_g2 has_completed_focus = TFRKPHN_oh_se_hoon_w4 }',
}

def esc(s): return s.replace('\n', '\\n')

def main():
    ev = HDR + 'add_namespace = tfrkphn\n'
    on = HDR + 'on_actions = {\n\ton_weekly_KOR = {\n\t\teffect = {\n'
    loc = ['l_korean:', ' # [안내] tools/cho_gj/hong3.py 가 만든다. Claude가 쓴 글 (조갑제 2024년 이후 문체).']
    for eid, d in EV.items():
        eff = f'\t\t{d["eff"]}\n' if d['eff'] else ''
        ev += (f'country_event = {{\n\tid = tfrkphn.{eid}\n\ttitle = tfrkphn.{eid}.t\n\tdesc = tfrkphn.{eid}.d\n'
               f'\tpicture = GFX_TFRKPHN_ph_cho_gj_{d["pic"]}\n\tis_triggered_only = yes\n\tfire_only_once = yes\n'
               f'\toption = {{\n\t\tname = tfrkphn.{eid}.a\n{eff}\t}}\n}}\n')
        on += (f'\t\t\tif = {{ limit = {{ original_tag = KOR {COND[eid]} NOT = {{ has_country_flag = TFRKPHN_cgj_{eid} }} }}\n'
               f'\t\t\t\tset_country_flag = TFRKPHN_cgj_{eid}\n\t\t\t\tcountry_event = {{ id = tfrkphn.{eid} days = 3 }}\n\t\t\t}}\n')
        desc = f'§Y[칼럼] {d["title"]}§!\n{BY}\n\n' + '\n\n'.join(d['body']) + f'\n\n{END}'
        loc += [f' tfrkphn.{eid}.t:0 "{d["t"]}"', f' tfrkphn.{eid}.d:0 "{esc(desc)}"', f' tfrkphn.{eid}.a:0 "{d["a"]}"']
    on += '\t\t}\n\t}\n}\n'
    for i, (c, txt) in enumerate(WAR, 1):
        loc.append(f' TFRKPHN_cgj_hong_war_{i}:0 "{txt}"')
    sl = HDR + 'defined_text = {\n\tname = TFRKPHN_cgj_hong_war\n'
    for i, (c, txt) in enumerate(WAR, 1):
        sl += f'\ttext = {{ trigger = {{ {c} }} localization_key = TFRKPHN_cgj_hong_war_{i} }}\n'
    sl += '}\n'
    wr('events/TFRKPHN_cho_gj_hong_events.txt', ev)
    wr('common/on_actions/TFRKPHN_cho_gj_hong_on_actions.txt', on)
    wr('common/scripted_localisation/TFRKPHN_cho_gj_hong_scripted_loc.txt', sl)
    wr('localisation/korean/TFRKPHN_cho_gj_hong_l_korean.yml', '\n'.join(loc) + '\n', bom=True)
    print('ok')

if __name__ == '__main__':
    main()
