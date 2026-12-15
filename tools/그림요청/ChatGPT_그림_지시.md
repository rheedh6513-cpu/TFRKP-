# ChatGPT 그림 만들기 지시 (2026-12-13, 2026-12-15 갱신)

ChatGPT는 홍낙 모드의 그림을 만든다. 만든 그림은 작가가 받아서 Claude에게 주고, Claude가 크기를 맞춰 모드에 넣는다. ChatGPT가 저장소에 그림을 직접 올리지 않아도 된다.

## 1. 지금 필요한 그림: 조원진 트리 중점 아이콘 (79개 가운데 22개 완료, 남은 57개)

- 이미 넣은 것: 17, 22, 26, 24, 23, 25, t1, t3, q1, q6, q4, q8, 27, kl0, ef0, eh1, kl1, eh3, eh4, kl2, eh5, eh6. `조원진_중점_내용.md`에 [완료]로 표시되어 있다. 넣은 그림 모음은 `완료_아이콘_모음.png`.
- 4칸 한 장으로 여러 개를 그려도 된다 (Claude가 잘라 넣는다). 칸마다 번호를 작게 적어 준다.
- 실존 인물을 넣어 달라고 작가가 요청한 칸(예: 87 김진태)은 본편 아이콘처럼 그림 풍으로 그린다. 실존 인물이 체포되는 장면 같은 실제로 없던 일은 얼굴 없는 가상 인물로 그린다 (60번 귀국편을 이렇게 다시 그렸다).

- 목록: `tools/그림요청/조원진_아이콘_남은것.md` (번호, 칸, 이름)
- 트리 그림: `tools/그림요청/조원진_아이콘_남은것.png` (주황 칸이 필요한 칸, 왼쪽 위 숫자가 번호)
- 각 중점의 설명, 효과, 이어지는 사건 본문: `tools/그림요청/조원진_중점_내용.md`. 그리기 전에 그 번호의 내용을 읽고, 사건이 그리는 장면과 분위기에 맞춘다. 사건이 밝은 면과 어두운 면을 함께 그리면 그림도 한쪽으로만 기울지 않게 한다.
- 그림에 큰 제목 글자는 넣지 않는다 (명패, 표지판처럼 물건에 적힌 글자는 괜찮다).
- **결의 기준은 본편(Korea Plus)의 중점 아이콘이다.** 작가가 올려 준 본편 그림 압축(`KP_그림_interface.zip` 안의 `gfx/interface/goals`)을 보고 그 결을 따른다. 본편 아이콘의 크기, 구도, 색감, 테두리 처리, 그림자를 맞춘다.
- `tools/그림요청/조원진_아이콘_본보기.png` 는 앞서 ChatGPT가 만든 그림이다. 이미 들어간 칸과 겹치지 않게 확인하는 용도로만 보고, 결은 본편을 따른다.

### 규격
- 투명 배경 PNG, 가로가 조금 긴 비율(약 17:15). 크기는 넉넉하게(예: 1020×900) 만들면 Claude가 170×150 으로 줄인다.
- 작게 줄여도 알아보이게 굵고 단순하게. 잔글씨는 피한다.
- 한글은 맞춤법을 확인한다.

### 주의
- 실존 인물을 넣을 때는 본편 아이콘처럼 그림 풍으로만. 실제로 일어나지 않은 장면을 진짜 사진처럼 만들지 않는다.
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
