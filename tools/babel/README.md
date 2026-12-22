# 대전 국가 초지능 연구소

한국이 주 525를 소유하고 통제하는 동안 매일 완료 플래그를 6단계부터 역순으로 확인한다. 대전 11977에 해당 건물이 없으면 그곳의 이전 단계만 지우고 새 모델을 세운다. 건물에 별도 보상은 없다. 한빛탑의 배치 지점을 유지하고 같은 주의 기존 랜드마크 좌표를 dam_spawn에도 등록한다. 모델 중심은 한빛탑에서 지도 단위 6.3만큼 떨어져 있다. 주 525의 지형이나 댐 배치가 바뀌면 다시 확인한다.

## 다시 빌드하기

저장소 루트에서 Python 3, NumPy, Pillow, ImageMagick 7, Blender 4.3과 Bash를 사용한다.

```bash
python -B tools/babel/model.py
python -B tools/babel/register.py
bash tools/babel/icons.sh /tmp/babel-preview
python -B tools/babel/check.py
```

일반 진행은 연구 결정이 끝날 때마다 하루를 넘겨 확인한다. 시험용 저장본에서 한국으로 `event tfrkphn.7990`을 쓰면 탭이 열린다. `event tfrkphn.7991`은 5단계까지 건너뛴다. 6단계는 깨어남 결정을 완료해야 한다. 시험 사건은 정치력과 중점을 변경하므로 진행 중인 저장본과 분리한다.

기존 결정 탭의 여의도 사진, 서울연구데이터서비스의 [63빌딩](https://data.si.re.kr/photo/06t00105ba32000), 네이버의 [각 세종](https://datacenter.navercorp.com/gak/gak-sejong) 전경을 외형 구상에 참고했다. 건물 형상은 코드로 작성했으며 기존 포스코타워 송도와 정부세종청사, 한빛탑의 공용 랜드마크 재질을 그대로 사용한다.
