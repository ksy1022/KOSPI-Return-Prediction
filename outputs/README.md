# 실험 결과 및 실행 산출물

이 폴더에는 모델 선정 기록과 가설별 검증 결과, 최종 예측 결과 등이 저장됩니다. 일부 팀 공유용 요약 자료는 Git에서 추적하며, 제출본의 전체 산출물은 [v1.0.0 Release의 outputs.zip](https://github.com/ksy1022/KOSPI-Return-Prediction/releases/download/v1.0.0/outputs.zip)으로 제공합니다.

| 경로 | 내용 |
| --- | --- |
| `model_results/` | 가설 및 후보 모델별 실험 결과 |
| `tuning/` | 최종 모델과 입력 구성 선정 기록 |
| `final/` | 최종 예측, 평가, 실행 요약 및 해시 기록 |
| `../predictions_self_test.csv` | 제출본 2022~2025 자체 테스트 예측 (outputs.zip에 포함) |

루트에서 아래 명령으로 Release 자료 전체를 다운로드하고 검증 및 배치합니다.

```powershell
py -3.12 -X utf8 scripts/download_release.py
```

실행 후 생성되는 요약과 예측 결과는 로컬에서 관리합니다. 기존 실행 결과가 제출본과 다를 경우 다운로드 스크립트는 자동으로 덮어쓰지 않습니다. 제출본을 그대로 확인하려면 새 Clone에서 배치하세요. 연구 성과, 평가 기간 및 해석은 [루트 README](../README.md#6-가설별-모델-기여-및-통합-결과)에 정리되어 있습니다.
