홍낙모드 지방선거 개표방송 | 사이클링

모드 설정에 맞춘 가상 개표 영상입니다. 실황이나 실제 선거 결과가 아닙니다. 서울·부산·대구 순으로 5.5초씩 재생한 뒤 서울로 돌아옵니다. 실사풍 장면에 맞춘 페달과 다리의 3D 동작, 상체와 손 동작, 지역별 결과 자막이 포함됩니다. 게임 설치 파일과 음원은 포함하지 않았습니다.

렌더링한 뒤 preview/의 wide0~2.png는 전신, 0~2.png는 득표율 화면입니다.
stills/의 인물 그림은 기존 모드 초상화를 참고한 생성 이미지이며 cities.png는 생성한 지역별 배경입니다.
cast/masks.cjs에서 여섯 명의 상체와 핸들 경계를 지정합니다.
cast/cycle.cpp에서 페달 회전, 신발과 무릎, 상체 움직임, 구도와 카메라 전환을 계산합니다. rate 배열은 화면 왼쪽, 오른쪽 순의 초당 페달 회전수입니다.
cast/result.cjs의 races 배열에서 지역과 후보별 수치를 변경합니다. 소속별 당선 수는 strip 함수에서 별도로 바꿉니다. 당선자가 바뀌면 승리 포즈가 맞도록 별도 원본과 경계도 교체하세요.

재생성
리눅스 환경의 Node.js, g++(C++17, OpenMP), Bash, FFmpeg, ImageMagick과 Noto Sans CJK KR, Inter 글꼴이 필요합니다. 임시 렌더에 약 2.4GB를 사용합니다.
cast 폴더에서 다음 순서로 실행하세요.

npm install @napi-rs/canvas@0.1.100
bash render.sh
bash video.sh

자막만 변경했다면 bash video.sh만 다시 실행하면 됩니다. 임시 파일은 cast/work에 저장됩니다.
