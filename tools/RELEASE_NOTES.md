# 짚(압축파일) 만들 때 주의

- 압축파일에서 빼는 파일: `common/terrain/00_terrain.txt`, `map/definition.csv`, `*CPK.tga`, `*TFRKPHN_kpa_ct.tga`, `localisation/korean/TFRKP_HN_l_korean.yml`(과 `.bak`), `tools/`, `assets/`.
- `localisation/korean/replace/zzz_user_l_korean.yml`은 **넣는다** (키를 쓰거나 덮지만 않는다).
- 빼는 파일들은 사용자 모드 폴더에 이미 있고, 게임에 꼭 필요하다. 국회 탭 이름은 `TFRKP_HN_l_korean.yml`에, 도시 지형(강릉, 서울, 부산 등)과 그 설명은 `definition.csv`와 `00_terrain.txt`에 달려 있다.
- 그래서 **설치 코드는 모드 폴더를 지우면 안 된다.** 덮어 풀거나, 지운다면 위 파일들을 먼저 보관했다가 되돌려야 한다.
  2026-12-04 final101에서 폴더를 통째로 지우는 설치 코드를 줬다가 국회 탭 이름과 도시 지형 설명이 사라졌다.
