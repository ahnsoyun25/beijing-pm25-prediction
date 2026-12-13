"""
문제 데이터 생성 스크립트
--------------------------------------------------------------
UCI 'Beijing PM2.5' 원본 데이터로 실습과제와 같은 형식의
train / test / sample_submission / test_answer 파일을 만든다.

실행: (저장소 최상위 폴더에서)  python make_problem.py
결과: data/ 폴더에 4개의 csv 파일 생성
※ data/ 폴더에 이미 만들어 둔 파일이 있으므로, 노트북만 실행할 때는 이 스크립트를 돌릴 필요가 없다.
"""
import os

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

# 이 파일이 있는 폴더를 기준으로 경로를 잡는다 (어디서 실행해도 같은 결과)
BASE = os.path.dirname(os.path.abspath(__file__))
RAW_PATH = os.path.join(BASE, 'data', 'raw', 'PRSA_data_2010.1.1-2014.12.31.csv')
OUT_DIR = os.path.join(BASE, 'data')

# [핵심] 난수 시드를 고정해야 누가 실행해도 똑같은 문제 파일이 만들어진다
rng = np.random.default_rng(42)

df = pd.read_csv(RAW_PATH)

# [핵심] 정답(pm2.5)이 비어 있는 행은 학습도 채점도 할 수 없으므로 제거
#        'No'는 단순 행 번호라 예측에 의미가 없어 제거
df = df.dropna(subset=['pm2.5']).drop(columns=['No']).reset_index(drop=True)

# train 70% / test 30% 무작위 분리
train, test = train_test_split(df, test_size=0.3, random_state=42)
train = train.reset_index(drop=True)
test = test.reset_index(drop=True)


def corrupt(d):
    """실제 센서 환경처럼 결측치와 이상치를 섞는다."""
    d = d.copy()
    n = len(d)
    # [핵심] 결측치 주입: 기상 컬럼마다 약 5%의 값을 지운다
    for c in ['DEWP', 'TEMP', 'PRES', 'cbwd', 'Iws', 'Is', 'Ir']:
        idx = rng.choice(n, int(n * 0.05), replace=False)
        d.loc[idx, c] = np.nan
    # [핵심] 이상치 주입: 연속형 기상 컬럼마다 약 1%를 센서 오류값(-999, 9999)으로 바꾼다
    for c in ['DEWP', 'TEMP', 'PRES', 'Iws']:
        idx = rng.choice(n, int(n * 0.01), replace=False)
        d.loc[idx, c] = rng.choice([-999.0, 9999.0], size=len(idx))
    return d


train = corrupt(train)
test_answer = test[['pm2.5']].copy()          # 채점용 정답은 따로 보관
test = corrupt(test.drop(columns=['pm2.5']))  # test에서는 정답을 숨긴다

# 실습과제와 같은 형식으로 저장 (test에는 행을 구분하는 index 열)
test.index.name = 'index'
test_answer.index.name = 'index'
train.to_csv(os.path.join(OUT_DIR, 'train.csv'), index=False)
test.to_csv(os.path.join(OUT_DIR, 'test.csv'))
test_answer.to_csv(os.path.join(OUT_DIR, 'test_answer.csv'))
pd.DataFrame({'pm2.5': 0.0}, index=test.index).to_csv(os.path.join(OUT_DIR, 'sample_submission.csv'))

print('train', train.shape, '/ test', test.shape)
