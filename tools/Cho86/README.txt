홍낙모드   |   조원진 편 0.59   |   고향으로

이 파일은 기존 홍낙모드 위에 올리는 별도 시험판입니다.
선행 모드 두 개와 홍낙 본편을 먼저 설치하세요.
본편 주소  https://github.com/rheedh6513-cpu/TFRKP-/tree/chatgpt
본편 ZIP을 받아 쓴다면 압축을 풀고 descriptor.mod 옆의 install.bat을 실행하세요.

01  설치
게임과 Paradox 런처를 종료하세요. 압축을 전부 풀고 Install-Cho059.cmd를 더블클릭하세요.
설치 파일을 검증하고 문서 폴더에 복사한 다음 Steam으로 HOI4를 엽니다.
별도 PowerShell 창에서는 압축을 푼 폴더에서 아래 명령을 써도 됩니다.

powershell.exe -NoProfile -ExecutionPolicy Bypass -File ".\Install-Cho059.ps1" -Launch

설치 없이 점검하려면 -Launch 대신 -CheckOnly를 씁니다.
문서 위치를 직접 지정하려면 -DocsDir "D:\Documents"를 추가하세요.
수동 설치 시에는 문서 아래 Paradox Interactive\Hearts of Iron IV\mod에
Cho86 폴더와 Cho86.mod 파일을 나란히 놓으세요. 예전 폴더에 덮어쓰지 마세요.
자동 설치는 기존 두 항목을 Hearts of Iron IV\Cho86-backups 아래에 옮깁니다.
되돌리려면 게임과 런처를 끄고 새 두 항목을 따로 옮긴 뒤 백업 폴더 안의 두 항목을 mod로 돌려놓으세요.
세이브는 자동으로 백업하지 않습니다.

02  런처 플레이세트
The Fire Rises
The Fire Rises: Korea Plus
TFRKP Hong Nak
HongNak Cho 86 Test

이 순서로 켜고 중복되는 구판은 끄세요. 설치 스크립트는 플레이세트를 변경하지 않습니다.

03  처음 시작
조원진 취임 직후 대한민국(KOR)으로 국가중점을 진행하지 않는 상태에서 별도 이름으로 저장하세요.
철인 모드가 아닌 단독 플레이에서 콘솔 키를 누르고 아래 명령을 한 번만 입력하세요.

event chogovtest.1 KOR

첫 선택지 '시험용 86개 중점을 불러온다.'는 기존 중점과 완료 기록을 교체합니다.
기존 시험판을 진행 중이면 시작 명령을 다시 쓰지 마세요. 예전 사건은 소급해서 뜨지 않습니다.
41번 「승전국 대한민국」의 선택지를 누르면 162번 「고향으로」가 한 번 열립니다.
42번 「마지막 토요일」은 이후 기존 중점대로 진행합니다. 두 엔딩과 다섯 당선 분기는 유지했습니다.
실제 게임에서 화면과 세이브 호환성, 재생 여부는 아직 확인하지 못했습니다.

04  음원
공개판에는 음원과 재생 명령이 없습니다. 엔딩 선택지의 제작진과 곡명은 유지했습니다.
전체 원고는 저장소의 tools/Cho86/reference/조원진_059_전체원고.html에서 볼 수 있습니다.
