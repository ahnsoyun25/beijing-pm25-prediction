# 베이징 미세먼지(PM2.5) 농도 예측

## 실행 방법 (Colab 기준)

1. 아래 링크를 클릭해 Colab에서 노트북을 엽니다.
   https://colab.research.google.com/github/ahnsoyun25/beijing-pm25-prediction/blob/main/beijing_pm25_prediction.ipynb
2. 상단 메뉴 **런타임 → 모두 실행**을 클릭합니다. (경고 창이 나오면 **무시하고 계속하기**)
3. 첫 번째 코드 셀이 이 저장소를 자동으로 내려받아(`git clone`) 저장소 폴더로 이동하므로, 데이터 파일을 따로 올릴 필요가 없습니다.
4. 약 3~5분 후 실행이 끝나면 `results/` 폴더에 예측 파일(`submission.csv`)과 그래프가 생성되고, 마지막 부분에 test MAE가 출력됩니다.

### 데이터를 직접 올려서 실행하는 경우

1. 이 저장소를 ZIP으로 내려받아 압축을 풉니다. (Code → Download ZIP)
2. Colab에서 **파일 → 노트북 업로드**로 `beijing_pm25_prediction.ipynb`를 엽니다.
3. 왼쪽 폴더 아이콘에서 `data` 폴더를 새로 만들고, 아래 4개 파일을 그 안에 업로드합니다.
4. **런타임 → 모두 실행** (`data/train.csv`가 있으면 다운로드 단계를 건너뜁니다)

```
/content
└── data
    ├── train.csv
    ├── test.csv
    ├── sample_submission.csv
    └── test_answer.csv
```

## 파일 구성

```
beijing_pm25_prediction.ipynb   # 메인 코드 (핵심 부분에 [핵심 1]~[핵심 12] 주석으로 설명)
make_problem.py                 # 원본 데이터로 train/test 문제 파일을 만든 코드 (실행 불필요)
data/                           # 데이터 (총 약 4.2MB)
├── raw/PRSA_data_2010.1.1-2014.12.31.csv   # 원본
├── train.csv                   # 학습 데이터
├── test.csv                    # 테스트 데이터 (정답 없음)
├── sample_submission.csv       # 제출 양식
└── test_answer.csv             # 채점용 test 정답
```

## 데이터 출처

Chen, S. (2015). Beijing PM2.5 [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5JS49
