# KOSPI 차월 수익률 예측

기업의 재무·시장 특성과 거시경제 정보를 활용해 **KOSPI 보통주의 다음 달 수익률 상대순위**를 예측하는 머신러닝 연구 프로젝트입니다. 네 가지 금융 가설(H1~H4)을 검토하고, 가설별 추가 예측력을 시계열 검증으로 비교하여 최종 모델을 선정했습니다. 원천 자료에서 피처 생성, 예측, 평가까지 연결하는 재현 가능한 파이프라인을 구축했습니다.

- **프로젝트 유형:** 2026년 2학기 금융데이터인텔리전스 팀 프로젝트
- **개인 역할:** 김성엽 — H1~H4 가설별 변수 조합 검토 및 모델 선정, 공동 모델 실험·평가, H2 연구와 데이터 구축, 전체 파이프라인 통합 및 재현성 검증
- **최종 모델:** XGBoost Pairwise Ranking
- **연구 재현 자료:** [v1.0.0 Release](https://github.com/ksy1022/KOSPI-Return-Prediction/releases/tag/v1.0.0) · [원본 팀 저장소](https://github.com/JiunShin1214/finance_analytics)

## 1. 핵심 성과

| 평가 항목 | 결과 |
| :--- | ---: |
| 개발 검증 평균 Rank IC (2006~2021, 192개월) | **0.1170** |
| 기본 피처 대비 개발 검증 Rank IC | **+0.0104 (+9.76%)** |
| 자체 테스트 평균 Rank IC (2022~2025, 48개월) | **0.1636** |
| 자체 테스트 ICIR | **1.2589** |
| 단위 테스트 | **416개 통과 / 3개 Skip / 실패 0개** |
| 데이터 무결성 검사 | **117개 해시 일치 / 불일치 0개 / 검사 제외 1개, 누락 0개** |
| 저장된 모델 예측 재현 | **제출본과 SHA-256 완전 일치** |

> Rank IC는 같은 달의 종목별 예측 순위와 실제 수익률 순위 사이의 Spearman 순위 상관계수이며, ICIR은 월별 IC의 평균을 표준편차로 나눈 값입니다. 실제 운용 수익률이나 분류 정확도를 뜻하지 않습니다.

최종 모델은 개발 검증 성능을 기준으로 고정했습니다. 개발 검증에서는 가설 피처를 추가한 모델이 기본 모델보다 우수했으나, 자체 테스트에서는 기본 피처 모델의 평균 IC가 근소하게 더 높았습니다. 유리한 결과뿐 아니라 모델 선택 과정에서 나타난 한계까지 정리했습니다.

## 2. 개인 기여

H2 데이터 구축과 피처 연구를 주요 영역으로 수행했으며, 팀원들과 H1~H4의 가설별 모델 실험, 변수 조합 비교 및 최종 모델 선정에 함께 참여했습니다. 가설별 구현 결과를 공통 실행 흐름으로 연결하는 파이프라인 통합과 재현성 검증도 진행했습니다.

| 영역 | 수행 내용 |
| :--- | :--- |
| **가설별 연구 및 모델 선정** | H1~H4 각각의 가설에 적합한 모델과 변수 조합을 팀원들과 공동 검토하고, 시계열 검증 결과를 바탕으로 가설별 후보 모델과 피처 구성을 비교·선정 |
| **공동 모델 학습 및 비교 실험** | OLS, Ridge, ElasticNet, Random Forest, LightGBM, XGBoost 등 여러 후보 모델을 팀원들과 공동으로 학습·검증하고 예측 성능과 연도별 안정성을 비교 |
| **금융 데이터 구축** | 한국은행 통화정책 발표문 수집·정제·정책 기조 수치화, OpenDART와 DataGuide를 결합한 Hybrid 부채비율 구축 |
| **피처 및 시계열 실험** | Point-in-Time 기준의 데이터 결합, H2의 4개·8개 피처 및 상호작용항 비교, Expanding Window와 월별 Rank IC를 이용한 안정성 검토 |
| **통합 모델 검토 및 최종 선정** | H1~H4 피처의 개별·조합별 추가 예측력 비교, H2 직접 추가와 금리 인상기 조건부 전문 모델 결합 비교, 개발 검증에 근거한 공통 입력 및 최종 모델 선정에 참여 |
| **전체 파이프라인 통합** | 가설별 데이터 처리·피처 생성·모델 학습·평가 과정을 공통 파이프라인에 연결하고, 입력·산출물·실행 경로와 데이터 정렬을 점검하여 일관된 실행 구조 구성 |
| **검증 및 산출물 정리** | 통합 파이프라인의 시점 일관성, 데이터 누수 방지 및 재현성 테스트를 점검하고 가설별 결과와 통합 모델 설명을 보고서·발표자료에 정리 |

가설별 분석, 모델 학습 및 최종 통합 모델 선정은 팀원 전원의 공동 작업으로 진행했으며 개인별 전담 모델을 따로 구분하지 않았습니다. 저는 H2 데이터 구축과 피처 설계, 조건부 전문 모델 실험과 함께 H1·H3·H4의 변수 조합 검토 및 가설별 모델 선정, 전체 파이프라인 통합에 참여했습니다.

## 3. 데이터 및 전체 파이프라인

| 데이터 | 주요 활용 |
| :--- | :--- |
| 제공 월별 금융 패널 (1,086종목) | 수정 수익률, 시가총액, 시장·가격 정보 및 기본 피처 |
| OpenDART·DataGuide | 재무·공시 정보, 자기자본 및 부채비율 |
| 한국은행 통화정책방향·정책금리 | 정책 기조, 기조 변화 및 실제 금리 변화 |
| Cho–Kim 한국 경제정책 불확실성 지수(EPU) | 불확실성과 모멘텀의 상호작용 |
| marcap·ECOS 등 보조자료 | 상장 적격성과 시장 정보 대조 |

기준월 말까지의 이용 가능 정보를 기준으로 피처를 생성하고 다음 달 수정 월수익률을 목표값으로 연결했습니다. 월별 적격 종목 수는 상장 이력과 데이터 가용성에 따라 달라집니다.

디렉터리별 자료 안내: [데이터](data/README.md) · [학습 모델](models/README.md) · [실험 산출물](outputs/README.md)

![금융 데이터 수집부터 H1~H4 가설 검정, 모델 선정, 자체 테스트 및 재현성 검증까지의 전체 연구 파이프라인](docs/figures/research_pipeline.png)

## 4. 연구 가설 및 피처 설계

### H1. 복합 금융 팩터

**가설:** 소형주·고장부가치비율·정모멘텀 특성을 갖는 종목의 차월 수익률 상대순위가 높을 것이다.

- 기업규모(Size), 장부가치비율(B/M), 기준월을 제외한 11개월 누적수익률(Momentum)을 산출합니다.
- 가설 검정 시 규모의 부호를 반전한 표준화 복합점수를 사용하며, 모델 입력에는 세 구성 피처를 별도로 사용합니다.
- 재무정보 공개 시점 및 월별 적격 종목을 적용하여 미래정보 사용을 방지합니다.
- 구현: [H1 피처 생성](src/features/h1.py) · [H1 분석](src/evaluation/h1_analysis.py)

### H2. 통화정책 기조와 기업 부채 특성

**가설:** 통화정책이 완화적일수록 부채비율이 높은 종목의 차월 수익률 상대순위가 상대적으로 높아질 것이다.

- 한국은행 발표문을 분석하여 완화부터 긴축까지 정책 기조를 수치화하고 분류 방법을 비교합니다.
- OpenDART 공시일 우선, DataGuide 6개월 지연 보완 방식으로 Hybrid 부채비율을 구축합니다.
- 정책 기조·부채비율·정책 변화·부채 변화·실제 금리 변화와 상호작용항을 포함한 8개 피처를 추가로 검토합니다.
- 구현: [공통 H2 피처](src/features/h2.py) · [가설 검정](src/evaluation/hypothesis_tests_debt.py) · [H2 상세 연구](src/h2/README_H2.md)

### H3. EWMA 총변동성

**가설:** 개별 종목의 EWMA 총변동성이 높을수록 차월 수익률 상대순위가 낮을 것이다.

- 수정 월수익률로 지수가중이동평균 방식의 분산을 추정하고 제곱근을 변동성 피처로 사용합니다.
- 초기 유효 관측 10개로 분산을 초기화하고, 결측월에는 직전 상태를 유지하며 최근 12개월 중 유효 관측 10개 이상일 때 피처를 생성합니다.
- 가설 검정에는 감쇠계수 λ=0.97을 사용하고, 모델 입력용 span 12·36·60개월은 직전 내부 검증기간 내에서 선택합니다.
- 구현: [H3 피처 생성](src/features/h3.py) · [H3 분석](src/evaluation/h3_analysis.py)

### H4. 경제정책 불확실성과 모멘텀

**가설:** 경제정책 불확실성이 높은 달에는 모멘텀과 차월 수익률 사이의 양의 관계가 약해질 것이다.

- 한국 경제정책 불확실성 지수(EPU)를 월별 거시경제 피처로 사용합니다.
- 모멘텀과 EPU의 상호작용을 생성합니다. EPU가 같은 달에는 동일한 값이므로 EPU 및 EPU×Mom 두 열은 순위 변환하지 않습니다.
- 모멘텀의 월별 Rank IC와 EPU 간 관계를 분석하고, 모멘텀 단독 및 상호작용 피처의 모델 적용 효과를 검토합니다.
- 구현: [공통 H4 피처](src/features/h4.py) · [H4 상세 연구](src/h4/README.md)

## 5. 모델링 및 평가 설계

### 시계열 검증

| 구분 | 평가 방식 |
| :--- | :--- |
| Warm-up | 2000년: 특징 및 과거 시차 초기화 |
| 개발 검증 | 2006~2021년, 연 단위 Expanding Window 16개 Fold (192개월) |
| Fold 학습 | 예측 연도 Y 기준 2001년~Y−2년 학습, Y−1년 내부 검증 |
| 최종 학습 | 2001-03~2020-12, 163,081개 학습행 |
| 최종 설정의 H3 감쇠계수 선택 | 2021년 내부 검증 |
| 자체 테스트 | 2022~2025년, 고정 모델로 48개월 예측 |

OLS, Ridge, LightGBM, XGBoost, MLP, CatBoost, EBM 등 후보를 비교하고 기본 피처와 가설 피처를 조합하여 개발 검증의 추가 예측력을 판단했습니다. 자체 테스트는 최종 설정 결정에 사용하지 않았습니다.

### 최종 모델 설정

| 설정 | 값 |
| :--- | :--- |
| 모델 | XGBoost Pairwise Ranking |
| 피처 | 기본 24개 + H1 3개 + H3 1개 + H4 2개 = 30개 |
| 학습 목표 | 월별 수익률 10분위 기반 Pairwise 순위 학습 |
| Tree depth · Learning rate · Trees | 3 · 0.01 · 500 |
| L2 · Colsample by tree | 1.0 · 0.5 |
| 학습 창 | Expanding Window |

## 6. 가설별 모델 기여 및 통합 결과

### 6.1 네 가지 가설의 추가 예측력

가설 피처를 포함한 모델과 비교 기준 모델의 개발 검증 월별 IC 차이를 분석했습니다.

![H1~H4 가설 피처별 추가 예측력과 Holm 보정 p-value](docs/figures/hypothesis_contribution.png)

| 가설 | 비교 조건 | 평균 Rank IC 변화 | Holm 보정 p-value | 최종 입력 |
| :--- | :--- | ---: | ---: | :---: |
| H1 | Base+H1 vs Base | **+0.00728** | 0.0053 | 포함 |
| H2 | Base+H1+H3+H4+H2 vs Base+H1+H3+H4 | −0.00128 | 0.1354 | 제외 |
| H3 | Base+H3 vs Base | **+0.00249** | 0.0053 | 포함 |
| H4 | Base+H1+H3+H4 vs Base+H1+H3 | +0.00094 | 0.3418 | 포함 |

각 행의 비교 기준이 다르므로 증분을 단순 합산하지 않습니다. 위 p-value는 **가설 피처의 모델 증분 성능 검정**이며, 금융 가설 자체의 통계 검정과 구분합니다. H1·H3는 모델 증분 성능에서 통계적으로 유의한 개선을 보였으며, H4는 유의성이 확인되지 않았지만 개발 검증 평균 IC를 높여 최종 입력에 포함했습니다.

원 금융 가설 검정에서 H2의 상호작용 계수는 +0.004(Holm p=0.45), H4는 −0.015(Holm p=0.19)였습니다. 예상 방향과는 일치했지만 두 상호작용 가설 모두 통계적으로 유의한 결과를 확인하지 못했습니다.

### 6.2 피처 구성별 모델 성능

![피처 구성별 개발 검증과 자체 테스트 평균 Rank IC 비교](docs/figures/feature_set_performance.png)

시각화는 재현 실행의 `outputs/final/run_summary.json`에 기록된 원래 수치를 기준으로 작성했습니다.

| 입력 구성 | 개발 검증 Rank IC | 자체 테스트 Rank IC |
| :--- | ---: | ---: |
| Base | 0.1066 | 0.1648 |
| Base + H1 | 0.1139 | 0.1649 |
| Base + H3 | 0.1091 | 0.1646 |
| Base + H1 + H3 | 0.1161 | 0.1647 |
| **Base + H1 + H3 + H4 (최종 선택)** | **0.1170** | **0.1636** |

개발 검증 평균 IC가 기본 피처 대비 약 9.76% 상대 증가한 구성을 최종 선택했습니다. 그러나 2022~2025 자체 테스트에서는 최종 모델이 기본 모델보다 약 0.0011 낮은 평균 IC를 보였습니다. 자체 테스트 결과를 이용해 사후에 모델을 다시 선정하지 않고, 개발 기간에 고정한 설정을 유지했습니다.

### 6.3 추가 모델·조건부 결합 실험

팀은 여러 예측 모델과 목표값 변환 방식도 별도로 비교했습니다. 대표적인 통합 피처 개발 실험 결과는 아래와 같습니다.

| 모델 및 목표값 | 피처 | 개발 검증 평균 Rank IC |
| :--- | :--- | ---: |
| MLP · Decile | Base+H1+H3+H4 | 0.1027 |
| CatBoost · 월별 Z-score | Base+H1+H3+H4 | 0.1060 |
| EBM · Winsorization 1/99 | Base+H1+H3+H4 | 0.1033 |

별도로 H2의 직접 추가 성능이 낮아지는 문제를 검토하기 위해, 기준월 정책금리가 상승하고 학습 자료 충족 조건을 만족할 때만 기준 모델 95%에 H2 전문 모델을 5% 결합하는 방법을 실험했습니다.

| 역사적 CPU 개발 실험 (192개월) | 기준 통합 모델 | H2 조건부 결합 |
| :--- | ---: | ---: |
| LightGBM Rank Regression | 0.116862 | 0.116905 |
| XGBoost Pairwise | 0.119460 | 0.119484 |
| XGBoost Rank Regression | 0.116581 | 0.116624 |

조건부 결합은 `eligibility_aligned` 설정의 별도 개발 실험으로, 위 최종 제출 모델의 재실행 성능과 직접 비교할 수 없습니다. 세 모델에서 소폭의 개선이 관측되었지만 일반화 성능의 우월성이 확인되지 않아 최종 입력에는 추가하지 않았습니다. [상세 실험 및 재현 방법](src/h2/README_H2.md)

## 7. 데이터 누수 방지 및 재현성

- 공시 접수일 기준 As-of 결합 및 기준월 적격 종목 선정
- 피처 표준화 단계에서 미래 목표값의 관측 여부를 사용하지 않음
- 개발 기간의 Fold 경계 및 최종 테스트 분리
- 미래 자료 절단 검사(2019-06, 2023-06, 2024-09): 확인된 위반 0건
- 최종 테스트 목표값 제거 후 최종 모델 일치 여부 확인
- 연간 재무 사용행 231,522개의 시점 검사: 확인된 위반 0건
- 목표값 순서 섞기 실험 평균 IC −0.0019, 시차 지연 입력 평균 IC 0.0882
- 데이터와 저장된 모델 SHA-256 검증

2026년 12월 22일 별도 개인 저장소에서 공개한 최종 데이터와 저장된 모델을 활용해 예측 파이프라인을 다시 실행했습니다. 필수 단계 4개가 정상 완료되었고, 기존 제출본의 `predictions_self_test.csv`와 재실행 파일의 SHA-256이 동일했습니다. 단위 테스트도 419개 중 416개 통과, 3개 Skip, 실패 0개였습니다.

저장된 모델을 활용한 예측의 재현성이 검증된 것이며, 다른 장치나 운영체제에서 모델을 처음부터 다시 학습해도 바이트 단위까지 동일하다는 의미는 아닙니다.

## 8. 실행 방법

Python 3.12.10 환경을 기준으로 합니다. 대용량 원천 데이터·학습 모델·실험 자료는 Git 커밋과 분리하여 Release로 제공합니다.

### 1) 저장소 Clone

```powershell
git clone https://github.com/ksy1022/KOSPI-Return-Prediction.git
cd KOSPI-Return-Prediction
```

### 2) Release 자료 다운로드

**자동 다운로드 및 배치 (Python 3.12, 추가 라이브러리 설치 불필요)**

```powershell
py -3.12 -X utf8 scripts/download_release.py
```

스크립트는 v1.0.0의 ZIP 3개를 `.release-cache/v1.0.0/`에 저장하고, 제출본을 압축했을 때 기록한 고정 SHA-256과 대조한 뒤 프로젝트 루트에 배치합니다. 이미 있는 ZIP은 검증 후 재사용하며, 기존 파일의 내용이 다르면 덮어쓰지 않고 중단합니다. 기존 Git 추적 명세·H4 요약 파일의 줄바꿈 또는 BOM만 다른 경우에는 기존 파일을 유지합니다.

기존에 압축 파일을 다운로드했다면 그 폴더를 지정하여 다시 받지 않아도 됩니다.

```powershell
py -3.12 -X utf8 scripts/download_release.py --cache-dir "C:\path\to\KOSPI-Release-v1.0"
# ZIP 무결성만 검사 (프로젝트 파일을 배치하지 않음)
py -3.12 -X utf8 scripts/download_release.py --verify-only
```

**수동 다운로드 대안**

| 패키지 | 자료 |
| :--- | :--- |
| [data.zip](https://github.com/ksy1022/KOSPI-Return-Prediction/releases/download/v1.0.0/data.zip) | 원천 데이터, 전처리·최종 피처 및 데이터 명세 |
| [models.zip](https://github.com/ksy1022/KOSPI-Return-Prediction/releases/download/v1.0.0/models.zip) | GPU 및 CPU 학습 모델 |
| [outputs.zip](https://github.com/ksy1022/KOSPI-Return-Prediction/releases/download/v1.0.0/outputs.zip) | 실험 결과, 평가·검증 기록, 자체 테스트 예측값 |
| [SHA256SUMS.txt](https://github.com/ksy1022/KOSPI-Return-Prediction/releases/download/v1.0.0/SHA256SUMS.txt) | 패키지 무결성 검사 |

자동 배치를 이용하지 않는 경우 각 ZIP 파일을 프로젝트 루트에 압축 해제하여 `data/`, `models/`, `outputs/`가 루트에 위치하도록 합니다. 자세한 내용은 [최종 실행 가이드](FINAL_RUN_GUIDE.md)를 참고합니다.

다운로드 도구 자체의 테스트는 `py -3.12 -X utf8 -m unittest discover -s scripts -p 'test_download_release.py'`로 실행합니다(실제 네트워크 다운로드 없이 임시 ZIP 사용).

### 3) 개발 환경 설치 및 실행 (PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 필수 자료 및 실행 계획 확인
.\.venv\Scripts\python.exe -B -X utf8 -m src.run_pipeline --preset predict

# 최종 피처 표 재생성 및 저장된 모델로 예측
.\.venv\Scripts\python.exe -B -X utf8 -m src.run_pipeline --preset predict --execute

# 단위 테스트
.\.venv\Scripts\python.exe -B -X utf8 -m unittest discover -s tests -p 'test_*.py'
```

`predict` 프리셋은 모델을 새로 학습하지 않고 저장된 모델로 예측합니다. 재학습을 포함하는 `reproduce` 프리셋, 추가 실험에 필요한 패키지와 CPU/GPU 장치별 차이는 [실행 가이드](FINAL_RUN_GUIDE.md)에 정리했습니다.

## 9. 주요 구현 경로

```text
KOSPI-Return-Prediction/
├── README.md
├── RESEARCH_README.md      # 기존 팀 연구·구현 명세
├── FINAL_RUN_GUIDE.md
├── requirements.txt
├── config/                # 데이터·모델·파이프라인 설정
├── data_manifest.csv
├── src/
│   ├── preprocessing/     # 금융 패널 및 공시 전처리
│   ├── features/          # 기본 및 H1~H4 피처
│   ├── h2/                # 통화정책·부채 특성 추가 실험
│   ├── h4/                # EPU 추가 실험
│   ├── models/            # 선형·부스팅 모델 구현
│   ├── evaluation/        # 가설 검정·모델 비교·누수 검증
│   └── run_pipeline.py    # 통합 파이프라인
├── tests/
├── scripts/                # Release 자료 검증·배치 스크립트 및 별도 테스트
├── notebook/
├── archive/h2/
└── data/, models/, outputs/ # Release 제공 자료 포함
```

| 확인할 내용 | 코드 및 문서 |
| :--- | :--- |
| 전체 연구 설계 | [RESEARCH_README.md](RESEARCH_README.md) |
| H1 · H3 | [H1 피처](src/features/h1.py) · [H3 피처](src/features/h3.py) |
| H2 · H4 | [H2 연구](src/h2/README_H2.md) · [H4 연구](src/h4/README.md) |
| Ridge 등 선형 모델 | [src/models/linear.py](src/models/linear.py) |
| 모델 비교 및 시계열 검증 | [src/evaluation/model_test.py](src/evaluation/model_test.py) · [src/evaluation/expanding_window.py](src/evaluation/expanding_window.py) |
| 최종 모델 설정 및 실행 | [config/experiment.yaml](config/experiment.yaml) · [src/run_pipeline.py](src/run_pipeline.py) |
| 재현 절차 | [FINAL_RUN_GUIDE.md](FINAL_RUN_GUIDE.md) |

## 10. 한계 및 향후 개선

- H1·H3의 개발 검증 증분 개선이 확인됐지만, 최종 통합 모델에서 테스트 기간까지 기본 모델 대비 개선이 유지되지는 않았습니다.
- H2·H4 상호작용 금융 가설에서는 통계적 유의성이 확인되지 않았으며, H2 조건부 전문 모델의 안정적인 일반화 성능은 추가 검증이 필요합니다.
- DART 공시일 우선 및 DataGuide 6개월 지연 규칙을 사용했으나, 모든 역사적 재무자료의 원본 vintage는 완전히 검증되지 않았습니다.
- EPU의 실제 당시 공표 시점은 확인되지 않아 정보 가용성에 대한 엄밀한 실시간 검증은 필요합니다.
- Rank IC는 상대순위 예측 지표이며, 거래비용·유동성·실제 운용 수익률까지 검증한 것은 아닙니다.
- 제공 자료는 2025년 12월까지이며 이번 재현성 검증에 2026년 실시간 예측 결과는 포함되지 않았습니다.

본 저장소는 팀 프로젝트의 결과와 커밋 이력을 유지하면서 개인 포트폴리오 및 연구 재현을 목적으로 정리한 독립 저장소입니다. [원본 팀 저장소](https://github.com/JiunShin1214/finance_analytics) · [전체 연구 명세](RESEARCH_README.md) · [상세 실행 가이드](FINAL_RUN_GUIDE.md) · [v1.0.0 Release](https://github.com/ksy1022/KOSPI-Return-Prediction/releases/tag/v1.0.0)
