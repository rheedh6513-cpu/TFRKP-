# 류호정 갤러리 인사글 사건 7440 (2026-12-04 사용자가 글, 사진, 날짜, 확인창 문구를 줌).
# [사람이 씀] 본문, 제목, 확인창 문구는 사용자 글. 글꼴에 없는 글자만 바꿈 (둥근 따옴표는 ', ㅎㅎ 는 하하).
# 2021년 12월 14일에 한국에 한 번 뜬다. 그림은 tools/ryu/src.jpg 를 500x250 으로 (gfx/event_pictures/TFRKPHN_ryu_post.png).
import os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
def wr(p, s, bom=False): open(R + p, 'w', encoding='utf-8-sig' if bom else 'utf-8', newline='\n').write(s)
ID = 7440
TITLE = '안녕하세요, 정의당 류호정입니다'
OPT = '개념 6,384 비추 175,393'
BODY = """갤러리 이용자 여러분, 안녕하세요?

국회에서 일하고 있는 류호정이라고 합니다. 정의당 소속이고, 정치하는 사람입니다.

저 잘 모르실 겁니다. 혹시 아시는 분들은 싫어서 기억하고 계실지 모르겠네요. 아무튼 처음으로 인사드려요. 반갑습니다! ㅎㅎ

‘N번방 방지법’이 불편한 분이 많다고 들었습니다. XX 같은 법이라고 하는 게시물도 몇 개 봤습니다. 이 법이 N번방을 완전히 막지 못한다는 건 저도 압니다. 그렇지만 이 ‘전기통신사업법 개정’은 꼭 필요한 최소한의 규제입니다. 꼭 설명해 드리고 싶은 부분이 있어서 왔습니다. 많이 읽고 퍼 날라 주세요. 욕하셔도 좋습니다.

이 법은 부가통신사업자에게 불법 촬영물을 삭제하고 접속을 차단하는 등 조처 의무를 부여하는 법입니다. 불법 촬영물 피해자를 보호하고, 범죄를 예방하기 위해서죠. 시행 첫날인 10일, 네이버와 카카오, 주요 인터넷 커뮤니티가 ‘필터링’을 시작했습니다. 이미 불법 촬영물이라고 확인된 영상의 ‘코드’를 공개된 채팅방, 게시판에 올라온 코드와 비교해 걸러내는 겁니다. 예전부터 웹하드에서 하는 걸 확대 적용했다고 보시면 됩니다. 사적 대화방은 적용 대상도 아닙니다.

우리 게임할 때 욕하잖아요? 제 욕 영상도 찾아보시면 있습니다. 채팅창에 욕을 입력하면 ‘????’, ‘****’라고 표기되는 게임이 있습니다. 그걸 떠올리시면 됩니다. 유튜브에 영상 업로드할 때도 저작권이 있는 영상 베껴서 올리면 필터링에 걸려요. 그것도 비슷하겠네요. 누구도 이런 것을 두고 표현의 자유, 통신의 자유를 침해한다고 하지 않습니다. 만약 코드에 오류가 있거나, 판단이 자의적이라면 문제겠습니다. 그런데 방송통신위원회는 이용자 신고, 경찰 수사 등을 통해 접수된 정보 중 불법 촬영물로 의결한 정보의 데이터베이스를 구축했고, 디지털 특징정보로 코드화했다고 합니다. 고양이 영상이나 사진이 차단된 적도 없고, 그럴 가능성도 없다는 겁니다.

N번방 사태 기억하시죠? 세계 최대 아동 성착취물 운영자가 있었고, 운영자와 이용자에 대한 솜방망이 처벌이 있었고, 수만 명의 N번방 유저가 있었습니다. 불법 촬영물의 피해자는 모든 게 망가졌을 테고요. 당시 국민의힘(미래통합당)은 N번방 방지법에 앞장서겠다고 했고 제가 있던 정의당도 그랬습니다. 다시는 같은 일이 발생해서는 안 된다는 일치단결된 각오 아래, 충돌하는 여러 법익 사이에서 고민하고 조율하여 만들어진 법입니다. 우리 헌법이 기본권을 잘 보장하고 있기 때문에 겨우 이 정도 법이 만들어진 겁니다. 그것도 불편하다면 어쩔 수 없지만요.

XX 같은 법은 아닙니다. 누군가에게는 최소한의 안전망일 수 있습니다.

또 오겠습니다. 좋은 하루 보내세요!"""
def fix(s): return s.replace('‘', "'").replace('’', "'").replace('ㅎㅎ', '하하').replace('"', '\\"').replace('\n', '\\n')
EV = f'''# [안내] 류호정 갤러리 인사글 (2021년 12월 14일). tools/ryu/build.py 가 만든다. 글은 사용자가 씀.
add_namespace = tfrkphn
country_event = {{
	id = tfrkphn.{ID}
	title = tfrkphn.{ID}.t
	desc = tfrkphn.{ID}.d
	picture = GFX_TFRKPHN_ryu_post
	is_triggered_only = yes
	option = {{
		name = tfrkphn.{ID}.a
	}}
}}
'''
ON = f'''# [안내] 류호정 갤러리 인사글. tools/ryu/build.py 가 만든다.
on_actions = {{
	on_daily_KOR = {{
		effect = {{
			if = {{ limit = {{ date > 2021.12.13 NOT = {{ has_global_flag = TFRKPHN_ryu_post }} }} set_global_flag = TFRKPHN_ryu_post country_event = {{ id = tfrkphn.{ID} }} }}
		}}
	}}
}}
'''
GFX = 'spriteTypes = {\n\tspriteType = { name = "GFX_TFRKPHN_ryu_post" texturefile = "gfx/event_pictures/TFRKPHN_ryu_post.png" }\n}\n'
LOC = f'l_korean:\n # [안내] [사람이 씀] 류호정 갤러리 인사글 (2026-12-04 사용자 글). tools/ryu/build.py 가 만든다.\n tfrkphn.{ID}.t:0 "{fix(TITLE)}"\n tfrkphn.{ID}.d:0 "{fix(BODY)}"\n tfrkphn.{ID}.a:0 "{fix(OPT)}"\n'
if __name__ == '__main__':
    wr('events/TFRKPHN_ryu_events.txt', EV)
    wr('common/on_actions/TFRKPHN_ryu_on_actions.txt', ON)
    wr('interface/TFRKPHN_ryu.gfx', GFX)
    wr('localisation/korean/TFRKPHN_ryu_l_korean.yml', LOC, bom=True)
    print('ok', len(BODY))
