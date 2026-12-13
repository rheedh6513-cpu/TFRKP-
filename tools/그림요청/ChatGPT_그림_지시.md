# ChatGPT 그림 만들기 지시 (2026-12-13)

ChatGPT는 홍낙 모드의 그림을 만든다. 만든 그림은 작가가 받아서 Claude에게 주고, Claude가 크기를 맞춰 모드에 넣는다. ChatGPT가 저장소에 그림을 직접 올리지 않아도 된다.

## 1. 지금 필요한 그림: 조원진 트리 중점 아이콘 79개

- 목록: `tools/그림요청/조원진_아이콘_남은것.md` (번호, 칸, 이름)
- 트리 그림: `tools/그림요청/조원진_아이콘_남은것.png` (주황 칸이 필요한 칸, 왼쪽 위 숫자가 번호)
- 본보기: `tools/그림요청/조원진_아이콘_본보기.png` (작가가 먼저 만든 8장. 이 결을 따른다)
- 중점 이름과 설명 글: `localisation/korean/` 의 `TFRKPHN_cho_<칸>` 와 `TFRKPHN_cho_<칸>_desc` 키, 관련 사건 글

### 본보기의 결
- 투명 배경에 떠 있는 스티커 같은 그림. 사각 틀이나 배경 풍경 없음.
- 사진 같은 질감에 가까운 일러스트, 진한 그림자, 또렷한 윤곽.
- 한 장에 한 가지 장면이나 사물. 필요하면 짧은 한글 팻말이나 현수막.
- 태극기, 전차, 국회의사당, 광장, 확성기, 서류처럼 중점 내용을 한눈에 알리는 소재.

### 규격
- 투명 배경 PNG, 가로가 조금 긴 비율(약 17:15). 크기는 넉넉하게(예: 1020×900) 만들면 Claude가 170×150 으로 줄인다.
- 작게 줄여도 알아보이게 굵고 단순하게. 잔글씨는 피한다.
- 한글은 맞춤법을 확인한다.

### 주의
- 실존 인물을 넣을 때는 본보기처럼 만화 스티커 풍으로만. 실제로 일어나지 않은 장면을 진짜 사진처럼 만들지 않는다.
- 실존 정당 로고, 언론사 로고를 그대로 베끼지 않는다.
- 다른 게임이나 영화, 캐릭터를 그리지 않는다.

### 넘길 때
- 파일 이름을 번호와 이름으로: 예) `1_국회해산명령.png`
- 여러 장이면 압축해서 작가에게 준다.

## 2. 다른 그림 규격 (요청이 있을 때)

| 종류 | 최종 크기 | 비고 |
|---|---|---|
| 중점 아이콘 | 170×150 투명 | 위와 같음 |
| 이념 아이콘 | 68×68 투명 | 둥근 문장(紋章) 꼴. 우공 루트는 금속 문장 본보기가 있음 (`gfx/interface/ideologies/TFRKPHN_orp_ideology.png`) |
| 국민정신 아이콘 | 본편 국민정신 그림 크기에 맞춤 | 본편 `gfx/interface/ideas` 참고 |
| 사건 그림 | 500×250 | 사진이나 사진풍 장면. Claude가 넣을 때 작가가 정한 필터(가장자리 어둡게, 세로줄)를 얹으니 ChatGPT는 필터를 넣지 않는다 |
| 지도자 초상화 | 156×210 | 작가가 준 사진을 고치는 방식만. 새로 그리지 않는다. 지시문은 아래 |

### 초상화 고치기 지시 (작가가 사진 한 장을 올릴 때)
```
Edit this photo into an official ID portrait. This is an edit, not a new image.
Keep exactly the same: the face, age, wrinkles, hairstyle, hair colour, glasses, and the clothing (do not add a tie, badge or medal).
Change only:
1. Background: one flat chroma-key green #00B140, no gradient or shadow, clean hair edges.
2. Framing: 3:4, head and shoulders, facing the camera, eyes at about 40% of the height.
3. Skin: warm, slightly tanned and matte, close to #976D5B (lips #9D6A5D, cheeks #916052).
4. Light: even soft studio light from the front.
Realistic photo. Do not beautify or make younger. No text, no frame.
```
