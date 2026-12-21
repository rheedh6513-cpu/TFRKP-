# 홍낙모드 · Codex 작업 안내

이 저장소는 HOI4의 **The Fire Rises → The Fire Rises: Korea Plus → TFRKP Hong Nak** 순서로 불러오는 한국 서브모드다. 2021년 국민의힘 경선에서 홍준표가 승리한 뒤의 대체역사를 다룬다. 작가와 한국어로 대화하고, 사건은 번호와 제목을 함께 적는다.

## 새 작업을 시작할 때

1. 저장소 루트에서 `git status -sb`, `git log -5 --oneline`을 확인한다. 다른 사람의 수정과 미커밋 파일을 보존한다. 원격을 읽을 수 있으면 `git ls-remote --heads origin chatgpt` 또는 GitHub 연결로 기준 커밋을 대조한다.
2. [AI 협업 규칙](tools/AI_협업_규칙.md)을 먼저 읽는다. 이후 변경된 일지 위치와 집필 분량은 아래 기준을 따른다. 모드 개요는 [인수인계](tools/대화기록/인수인계.md), 설치와 로드 순서는 [한국어 안내](README_KO.txt)에 있다.
3. 접근 권한이 있으면 같은 소유자의 비공개 `AI-Bridge`에서 기본 브랜치의 `Shared/worklog.md` 마지막 기록과 최신 `Claude/HANDOFF_*.md`를 읽는다. 설계나 문체가 필요하면 `Claude/project_docs/README.md`에서 해당 문서만 찾는다. 과거 대화 전체를 매번 불러올 필요는 없다.
4. 비공개 자료를 열 수 없으면 [기존 작업일지](tools/대화기록/작업일지.md)와 최근 커밋을 바탕으로 진행한다. 확인할 수 없는 결정은 추측하지 않는다. 문서와 구현이 다르면 현재 브랜치의 실제 동작과 작가가 요청한 변경을 구분한다.
5. "이어서 해"라고 하면 마지막 완료 커밋과 미완료 항목을 대조해 다음 작업을 고른다. 이미 반영된 작업을 반복하지 않는다. "원문 보여줘"는 읽기 요청이다. "교정안 먼저"라면 승인 전까지 파일을 바꾸지 않는다. 여러 루트나 화면 구성을 바꾸는 큰 작업은 예시나 배치도를 먼저 제시한다.

## 브랜치와 작업 범위

- 이 모드에서 Codex와 ChatGPT의 작업 기준과 푸시 대상은 **`chatgpt`**다. `main`, `restore-final93`은 Claude가 관리한다. 직접 커밋, 푸시, 병합하지 않는다.
- Cloud나 별도 작업 트리에서 브랜치 이름이 다르면 `chatgpt`의 최신 커밋이 작업 이력에 포함되는지 확인한다. 기존 브랜치를 초기화하거나 작업 중인 변경을 덮어쓰지 않는다.
- 작가가 맡긴 범위만 수정한다. 관련 없는 포맷 변경과 일괄 재생성을 피한다. 생성 파일은 `tools/`에서 원본 빌더를 찾아 재실행 때 교정본이 사라지지 않는지 확인한다.
- 변경은 작업 단위로 로컬에 커밋한다. 메시지에 바꾼 파일과 이유를 쓴다. "올려"는 GitHub 푸시, "짚"은 배포 ZIP 요청이다. 요청한 작업만 수행한다. 푸시 전 원격 변경을 다시 확인하고 강제 푸시하지 않는다.

## 작업별로 찾아갈 곳

| 작업 | 확인 순서 |
|---|---|
| 중점과 사건 | `common/national_focus/`의 선행 조건과 보상 → `events/`의 ID, 발동 조건, 선택지, 후속 사건 → `localisation/korean/`의 표시 문구 |
| 분기와 효과 | `common/on_actions/`, `common/scripted_effects/`, `common/scripted_triggers/`에서 플래그를 설정하고 해제하는 곳까지 확인 |
| 결정 탭과 UI | `common/decisions/`, `common/scripted_guis/`, `common/scripted_localisation/`과 `interface/`의 GUI, GFX 및 `gfx/`의 실제 그림을 대조 |
| 그림과 라디오 | [그림 지시](tools/그림요청/ChatGPT_그림_지시.md)와 해당 주문서, [라디오 안내](tools/radio/지피티_안내.md)와 `tools/radio/songs.txt` 확인 |

사건 번호만 보고 본문 키를 추정하지 않는다. `title`, `desc`, `option.name`을 읽고 분기별 문구와 `$키$` 참조를 끝까지 푼다. `replace/`가 일반 현지화보다 우선하며 그 안에서는 파일명 순서와 앞의 `z` 개수를 확인한다. 같은 키를 쓰는 다른 사건이 있는지 찾고, 문구 수정 중에는 기존 효과와 발동 조건을 보존한다.

### 이어받을 기준점 · 2026-12-21

아래는 당시 `chatgpt`에 반영된 상태다. 이후 커밋과 최신 일지가 우선한다.

- `9a6c590`까지 삼김 7061의 파일 우선순위, 전당대회 89의 간접화법, 시도지사 참조, 7380 교정본 보존을 처리했다.
- `8b684d7`에서 801 청년의 꿈 플랫폼과 202 진력을 반영했다. 801은 `tfrkphn.801.merged`와 전용 선택지 `tfrkphn.801.story_a`를 쓴다. 구버전 201의 선택지는 별도다.
- 202의 선택지가 323 화개장터를 호출한다. `e752607`에서 323을 반영했다. 33줄이 게임 창에서 끝까지 보이는지는 실행 확인이 남았다.
- 홍준표 중립과 이낙연의 미완성 경로는 의도적으로 막아 두었다. 안철수와 심상정은 개발 중이다. 디버그 사건 7990과 7991은 바벨탑 시험용이다. 진입 불가나 자동 호출 부재만으로 버그라고 판단하지 않는다.

## 작가 원고와 게임 파일 보호

- [협업 규칙](tools/AI_협업_규칙.md)의 보호 파일과 [청와대 변환 도구](tools/bluehouse/build.py)의 `HUMAN`, `SHELL` 목록을 확인한다. 작가 직접 집필 표시, 별도 승인본, 국회 포격 사건은 명시적으로 요청한 해당 부분 외에는 원문과 구두점을 보존한다. 다른 파일의 같은 키로도 덮어쓰지 않는다.
- `localisation/korean/TFRKP_HN_l_korean.yml`, `zzz_user_l_korean.yml`, 이름에 `zzzTFRKPHN_replace` 또는 `zzz_TFRKPHN_replace`가 든 파일은 수정하지 않는다. 개인용 `*_my_fix_*`, `*_my_poem_*`은 수정·삭제·배포하지 않는다. 공개 저장소에 개인 자료, 비공개 대화, 인증 정보를 넣지 않는다.
- 새 일반 사건 본문은 630자 이상 해라체로 쓴다. 결말·툴팁·세계 뉴스는 합니다체를 쓴다. 작가가 확정한 짧은 문안은 분량에 맞추려고 늘리지 않는다. 실존 인물의 이력을 확인하고 가상 발언은 간접화법으로 처리한다. 선택 결과를 미리 확정하지 않는다. 세계관의 청와대와 PDTO 설정을 유지한다.
- 게임 현지화 `.yml`은 UTF-8 BOM 포함, 게임 스크립트 `.txt`, `.gui`, `.gfx`는 UTF-8 BOM 없이 저장한다. 기존 줄바꿈을 유지한다. 현지화는 `l_korean:` 아래 ` 키:0 "본문"` 형식이다. 문단은 `\n\n`, 본문 따옴표는 `\"`로 저장한다. `$...$`, `[...]`, `§Y...§!` 등 게임 표기를 보존한다. 새 문구에는 게임 글꼴이 지원하지 않는 기호를 피한다.

## 검증

문서만 바꾸면 경로·명령·링크와 변경 범위를 확인한다. 게임 파일을 바꾸면 아래 기본 검사를 실행하고 관련 기능을 추가 점검한다. 루트에서 Linux 또는 WSL의 Bash와 Python 3을 사용한다. 검사 도구의 고정 경로는 임시 사본에서만 바꾼다.

```bash
python3 - <<'PY'
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

root = Path.cwd()
src = root / "tools" / "chk"
checks = ["idx", "c1_parse", "c8_loc"]
with TemporaryDirectory() as tmp:
    for file in src.glob("*.py"):
        code = file.read_text(encoding="utf-8")
        code = code.replace("'/home/claude/work'", repr(str(root)))
        code = code.replace("/home/claude/chk", ".")
        (Path(tmp) / file.name).write_text(code, encoding="utf-8")
    for check in checks:
        subprocess.run([sys.executable, "-B", check + ".py"], cwd=tmp, check=True)
PY
```

- 사건 연결은 위 `checks`에 `"c3_refs", "c4_events", "c5_merge", "c10_reach"`를 이 순서로 추가한다. 중점 배치는 `"c6_focus"`도 확인한다. 앞 단계의 임시 파일을 다음 단계가 읽으므로 같은 실행 안에서 돌린다.
- 종료 코드만 믿지 말고 출력에서 `locerr`, `issues`, `chars outside font`, `color unbalanced`를 확인한다. 목표는 각각 0건이다. 기존 경고와 새 문제를 구분한다. 7380의 따옴표 두 글자와 801·201 선택지 차이는 기존 기록을 참조한다. 경고를 없애려고 승인 원고를 고치지 않는다.
- 선택한 본문·선택지와 실제 연결을 다시 대조한다. 빌더는 사본에서 재생성 차이를 확인한다. 부분 체크아웃이나 본편 의존으로 빠진 파일과 실제 누락을 구분한다. 게임을 실행하지 않았으면 화면과 플레이를 검증했다고 쓰지 않는다.

## 마무리

1. `git diff --check`, `git diff --cached --check`, `git status -sb`로 점검한다. 관련 경로만 스테이징하고 푸시했다면 원격 커밋과 파일을 확인한다.
2. ZIP 요청 시 개발 문서와 `tools/`, 캐시, 개인 파일을 제외한다. `.gitignore`로 빠지는 라디오 음원은 실제 포함 여부를 확인해 알린다.
3. 협업 일지는 비공개 `AI-Bridge`의 `Shared/worklog.md`에만 추가한다. 작성 직전 다시 읽고 기존 내용을 보존한다. 날짜·담당·브랜치·커밋·변경 파일·검증 결과·남은 일을 간단히 기록한다. 접근할 수 없으면 사용자에게 기록할 요점을 전달한다.
4. 작가에게 완료한 작업, 확인한 범위, 남은 문제를 짧게 보고한다. 로컬 커밋과 GitHub 반영을 구분한다.
