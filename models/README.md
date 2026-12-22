# 학습 모델

이 폴더는 저장된 학습 모델과 입력 변환기의 로컬 배치 위치입니다. 실제 모델 파일은 [v1.0.0 Release의 models.zip](https://github.com/ksy1022/KOSPI-Return-Prediction/releases/download/v1.0.0/models.zip)으로 제공합니다. 모델 구현 코드는 [src/models/](../src/models/)에 있습니다.

| 경로 | 내용 |
| --- | --- |
| `final/` | 제출한 GPU 학습 모델과 관련 파일 |
| `final_cpu/` | 동일한 설정으로 CPU에서 학습한 비교용 모델 |

최종 선택 모델은 XGBoost Pairwise Ranking이며 입력은 기본 24개 + H1 3개 + H3 1개 + H4 2개, 총 30개입니다. H2는 별도 연구 실험을 진행했으나 최종 입력에서는 제외했습니다.

루트에서 아래 명령으로 Release 자료 전체를 다운로드하고 검증 및 배치합니다.

```powershell
py -3.12 -X utf8 scripts/download_release.py
```

환경 설치 후 `predict` 프리셋은 저장된 모델로 예측하므로 재학습하지 않습니다. 재학습 및 장치별 차이는 [실행 가이드](../FINAL_RUN_GUIDE.md)를 확인하세요.
