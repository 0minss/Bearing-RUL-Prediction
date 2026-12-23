# 실행 가이드

[프로젝트로 돌아가기](../README.md)

## 환경과 데이터

Python 3.10 이상에서 [패키지 목록](../requirements.txt)을 설치한다. 대회에서 제공한 자료는 저장소 밖에 보관한다. 최종 팀 제출 스크립트의 파일명을 `pipeline.py`로 통일했다.

| 데이터 폴더 기준 경로 | 내용 |
|---|---|
| Train/Train1_Vibration.zip ~ Train4_Vibration.zip | 각 학습 베어링의 TDMS 기록 |
| Test/Test1.zip ~ Test6.zip | 부분 관측된 평가 기록 |
| merged_features.csv | 선택 사항. 파일이 있으면 학습 신호의 특징 재추출을 건너뛴다. |

## 실행 순서

Windows PowerShell에서 경로를 실제 데이터 폴더에 맞춘다. 새 실험에는 비어 있는 출력 폴더를 지정한다.

```powershell
$env:KSPHM_BASE = "D:\bearing-data"
$env:KSPHM_OUT_DIR = "D:\bearing-results\run-01"
python pipeline.py
```

Linux에서는 같은 환경 변수를 설정한다.

```bash
export KSPHM_BASE=/data/bearings
export KSPHM_OUT_DIR=/data/results/run-01
python pipeline.py
```

모델을 새로 학습하려면 출력 폴더와 스크립트 옆의 `model_weights`에 이전 실행의 `ensemble_weights.joblib`이 없는지 확인한다. 파일이 있으면 자동으로 불러오므로 직접 만든 신뢰할 수 있는 파일만 사용한다.

## 결과 확인

- `포크착기_validation.xlsx`에는 제출용 File 및 RUL_Score 열이 저장된다. RUL_Score는 예측한 초 단위 시간이다.
- `rul_submission.xlsx`와 `rul_diagnostics.xlsx`에서 사례별 출력과 검증 내역을 점검한다.
- `model_weights/ensemble_weights.joblib`은 재사용할 모델을 보관한다.

## 검증 해석

`run_lobo_cv`는 검증 대상으로 남긴 베어링을 제외하고 참조 이력과 회귀 모델을 구성한다. 관측 구간별 점수는 기본 보정 설정에서 계산하고, 모은 기록으로 최종 추론용 보정 계수를 추정한다. 화면의 CV 평균과 대회 평가 점수는 서로 다른 값이다.

실행 시 출력되는 LGB, XGB, PYWT, DTAIDIST 상태를 기록해 둔다. 선택 패키지에 따라 앙상블 구성과 특징 계산 또는 거리 계산 경로가 달라질 수 있다. 단위 테스트는 전체 재학습이나 대회 점수 재현을 대신하지 않는다.
