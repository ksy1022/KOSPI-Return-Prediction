# 데이터

이 폴더는 KOSPI 차월 수익률 예측에 사용되는 원자료와 피처의 로컬 배치 위치입니다. 대용량 자료는 Git 커밋에 포함하지 않고 [v1.0.0 Release](https://github.com/ksy1022/KOSPI-Return-Prediction/releases/tag/v1.0.0)의 `data.zip`으로 제공합니다.

| 경로 | 내용 |
| --- | --- |
| `raw/` | 교수님 제공 월별 금융 자료, 한국은행·금융 공시·시장·EPU 관련 원자료 및 설명 문서 |
| `interim/`, `processed/` | 중간 전처리 결과 및 결합 자료 |
| `final/` | 적격성 기준, 기본 피처와 H1~H4의 최종 피처 표 등 |
| [`../data_manifest.csv`](../data_manifest.csv) | 출처·관측 기간·공개 시점·파일 해시·이용 조건·재수집 절차 |

Release의 `data.zip`에는 제출본의 `data/`와 `data_manifest.csv`가 포함되어 있습니다. 저장소 루트에서 Python 3.12로 다음 명령을 실행하면 데이터·모델·실험 결과 ZIP을 검증하고 배치합니다.

```powershell
py -3.12 -X utf8 scripts/download_release.py
```

이미 ZIP을 받았다면 `--cache-dir`에 해당 폴더를 지정할 수 있습니다. 기존 파일이 다르면 덮어쓰지 않고 중단합니다. 자세한 설명은 [루트 README](../README.md#8-실행-방법) 및 [실행 가이드](../FINAL_RUN_GUIDE.md)를 참고하세요.

이 설명 문서는 연구 입력 데이터가 아니며 데이터 명세 생성 대상에서도 제외합니다.
