# K-뉴딜 데이터분석 4기 수업 코드

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white)

스마트 유지보수 과정에서 배운 파이썬 기초부터 데이터 분석까지, 수업 시간에 직접 작성한 코드를 정리한 저장소입니다.
실습 데이터는 프레스, 다이캐스팅, 유압, 사출성형, 용접 등 실제 제조 설비 데이터를 바탕으로 합니다.

<br>

## 📚 커리큘럼

| 회차 | 주제 | 파일 |
|:---:|---|---|
| 01 | 파이썬 시작하기 (`print`) | `01_02_python.py` |
| 02 | 변수 · 자료형 · 연산자 · 입력 | `02_01` ~ `02_04` |
| 03 | 인덱싱 · 문자열 함수와 메서드 · f-string | `03_02` ~ `03_06` |
| 04 | 리스트 | `04_01`, `04_02` |
| 05 | 반복문 (`for`, `while`) | `05_01` ~ `05_03` |
| 06 | 튜플 · 딕셔너리 | `06_01`, `06_02` |
| 07 | 함수 | `07_01` ~ `07_03` |
| 08 | 모듈 · 패키지 · 라이브러리 | `08_01`, `08_02` |
| 09 | 예외 처리 (`try-except`) | `09_01`, `09_02` |
| 10 | NumPy 기초 (리스트 vs 배열) | `10_01`, `10_02` |
| 11 | NumPy로 CSV 다루기 | `11_02_numpy4.py` |
| 12 | pandas 시작하기 · 데이터 읽기 | `12_01`, `12_02` |
| 13 | 열/행 선택 · 정렬 · 데이터 합치기 | `13_01` ~ `13_03` |
| 14 | 그룹별 집계 (`groupby`, `agg`, `pivot_table`) | `14_01`, `14_02` |
| 15 | 결측치 처리 (`isna`, `dropna`) | `15_01_log.py` |
| 16 | 이상치 탐지 (IQR) | `16_01_isang.py` |
| + | 문자열 복습 | `30_01_string.py` |

<br>

## 🏭 실습 데이터

`data/` 폴더에 들어 있습니다.

| 설비 / 공정 | 파일 |
|---|---|
| 프레스 | `08_press_*.csv`, `08_summary.csv` |
| ICT 검사 | `09_ict_inspection*.csv` |
| 다이캐스팅 | `11_diecasting_series.csv`, `13_diecasting_*.csv`, `16_diecasting.csv` |
| 유압 장비 | `11_hydraulic_cooler.csv`, `14_hydraulic*.csv` |
| 지하철 공기압축기 | `12_metro_*.csv` |
| 사출성형 | `15_사출성형_공정.csv`, `15_사출성형_로그.csv` |
| 용접 | `16_welding.csv` |

<br>

## ▶️ 실행 방법

```bash
pip install numpy pandas
python 12_01_pandas.py
```

> 데이터 경로가 `data/...` 상대경로로 되어 있어서, 저장소 최상위 폴더에서 실행해야 합니다.

<br>

## 📁 파일 이름 규칙

`회차_순서_주제.py` 형식입니다. 예를 들어 `05_01_for.py`는 5회차 첫 번째 실습(for 반복문)입니다.
