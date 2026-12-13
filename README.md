# 베이징 미세먼지(PM2.5) 농도 예측

날씨(이슬점, 기온, 기압, 풍향, 풍속, 강설·강우)와 시간(연, 월, 일, 시각) 정보로 **그 시간의 PM2.5 농도를 예측하는 회귀 문제**를 직접 정의하고 해결한 프로젝트입니다.

- 평가 지표: **MAE** (평균 절대 오차, 작을수록 좋음)
- 결과: test MAE **26.88** (평균으로만 예측한 기준선 68.78 대비 오차 약 61% 감소)
- 최종 모델: RandomForestRegressor

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/<GitHub아이디>/beijing-pm25-prediction/blob/main/beijing_pm25_prediction.ipynb)

---

## 실행 방법 (Google Colab 기준)

> 필요한 것: Google 계정만 있으면 됩니다. 따로 설치하거나 파일을 내려받을 필요가 없습니다.
> 전체 실행 시간: 약 3~5분

### 방법 1. 버튼으로 바로 열기 (권장)

1. 위의 **Open In Colab** 버튼을 클릭합니다.
2. Colab 상단 메뉴에서 **런타임 → 모두 실행**을 클릭합니다.
   - "이 노트북은 Google에서 작성하지 않았습니다" 경고가 나오면 **무시하고 계속하기**를 누릅니다.
3. 끝. 첫 번째 코드 셀이 이 저장소를 자동으로 내려받고(`git clone`) 저장소 폴더로 이동하므로, 데이터 파일을 직접 올릴 필요가 없습니다.

### 방법 2. 노트북 파일을 직접 업로드해서 열기

1. 이 저장소에서 `beijing_pm25_prediction.ipynb`를 내려받습니다.
2. [colab.research.google.com](https://colab.research.google.com) 접속 → **파일 → 노트북 업로드** → 내려받은 파일 선택
3. **런타임 → 모두 실행**
   - 방법 1과 마찬가지로 첫 셀이 저장소(데이터 포함)를 자동으로 내려받습니다.

### 방법 3. 인터넷 다운로드 없이 데이터를 직접 올려서 실행

1. 이 저장소 전체를 내려받습니다. (초록색 **Code** 버튼 → **Download ZIP** → 압축 풀기)
2. Colab에서 `beijing_pm25_prediction.ipynb`를 업로드해서 엽니다.
3. 왼쪽 **폴더 아이콘** 클릭 → 빈 곳에서 마우스 오른쪽 클릭 → **새 폴더** → 이름을 `data`로 만듭니다.
4. `data` 폴더에 마우스를 올리고 **⋮ → 업로드**로 아래 4개 파일을 올립니다.
   `train.csv`, `test.csv`, `sample_submission.csv`, `test_answer.csv`
5. 폴더 구조가 아래처럼 되었는지 확인한 뒤 **런타임 → 모두 실행**
   ```
   /content
   ├── data
   │   ├── train.csv
   │   ├── test.csv
   │   ├── sample_submission.csv
   │   └── test_answer.csv
   └── (노트북)
   ```
   - 첫 셀은 `data/train.csv`가 이미 있으면 다운로드를 건너뜁니다.

### 실행 결과

실행이 끝나면 `results/` 폴더에 아래 파일이 생깁니다.

| 파일 | 내용 |
|---|---|
| `submission.csv` | test 12,528행 전체에 대한 예측값 |
| `model_comparison.png` | 모델별 train / valid MAE 비교 |
| `feature_importance.png` | 최종 모델의 피처 중요도 |
| `pm25_distribution.png`, `pm25_by_hour.png` | EDA 그래프 |

노트북 7번 셀에서 숨겨 둔 정답(`test_answer.csv`)으로 최종 MAE를 출력합니다.

---

## 폴더 구조

```
beijing-pm25-prediction
├── beijing_pm25_prediction.ipynb   # 메인 코드: EDA → 전처리 → 모델 비교 → 예측 → 채점
├── make_problem.py                 # 원본 데이터로 문제(train/test)를 만드는 코드
├── data
│   ├── raw
│   │   └── PRSA_data_2010.1.1-2014.12.31.csv   # UCI 원본 데이터
│   ├── train.csv                   # 학습 데이터 (정답 포함, 29,229행)
│   ├── test.csv                    # 테스트 데이터 (정답 없음, 12,528행)
│   ├── sample_submission.csv       # 제출 양식
│   └── test_answer.csv             # 채점용 test 정답
└── results                         # 노트북 실행 결과 (그래프, 예측 파일)
```

`data/` 폴더의 파일은 이미 만들어져 있으므로 `make_problem.py`는 실행하지 않아도 됩니다.
문제 파일을 다시 만들고 싶다면 저장소 폴더에서 `python make_problem.py`를 실행하면 같은 파일이 생성됩니다(시드 고정).

---

## 문제 정의

| 컬럼 | 설명 |
|---|---|
| year, month, day, hour | 연, 월, 일, 시각 (정수) |
| DEWP | 이슬점 (℃) |
| TEMP | 기온 (℃) |
| PRES | 기압 (hPa) |
| cbwd | 풍향 (문자형: NE, NW, SE, cv=바람 약함·불규칙) |
| Iws | 누적 풍속 (m/s) |
| Is / Ir | 누적 강설 / 강우 시간 |
| **pm2.5** | **PM2.5 농도 (㎍/㎥) ← 예측할 정답** |

**문제 설계 과정** (`make_problem.py`)
1. 원본 43,824행 중 정답(pm2.5)이 비어 있는 2,067행 제거 → 41,757행
2. 무작위로 train 70% / test 30% 분리
3. 실제 센서 환경을 반영해 기상 컬럼마다 약 5%를 결측치로, 연속형 기상 컬럼(DEWP, TEMP, PRES, Iws)마다 약 1%를 센서 오류값(-999, 9999)으로 변경
4. test의 정답은 `test_answer.csv`로 따로 보관 → 테스트의 모든 행을 예측하고 MAE로 채점

## 해결 과정

1. **EDA**: 결측치 확인, min/max로 센서 오류값 발견, 시각별·풍향별 농도 패턴 확인
2. **전처리**: 정상 범위를 벗어난 값 → 결측치 / 숫자형은 train 중앙값, 풍향은 최빈값으로 채움 / 풍향 원-핫 인코딩
3. **검증**: train을 80/20으로 나눠 검증, 평균 예측 기준선과 비교
4. **모델 비교**: RandomForest, GradientBoosting, CatBoost
5. **최종 예측**: 검증 MAE가 가장 낮은 모델을 train 전체로 재학습해 test 예측

## 결과

| 모델 | train MAE | valid MAE |
|---|---|---|
| **RandomForest** | 11.95 | **28.84** |
| GradientBoosting | 46.40 | 47.23 |
| CatBoost | 22.07 | 31.59 |

| | test MAE |
|---|---|
| 기준선 (평균 예측) | 68.78 |
| 최종 모델 | **26.88** |

- 이상치 처리 효과: valid MAE 29.12 → 28.84
- 중요한 피처: 이슬점(DEWP), 누적 풍속(Iws), 기압(PRES)

## 데이터 출처

Chen, S. (2015). *Beijing PM2.5* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5JS49
