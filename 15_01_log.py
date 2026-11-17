import pandas as pd

F_PROC = 'data/15_사출성형_공정.csv'
F_LOG = 'data/15_사출성형_로그.csv'

df = pd.read_csv(F_PROC)

# s = pd.Series([10, None, 20])
# print(s.mean())
# print(s + 1)

# 실습1
# log_raw = pd.read_csv(F_LOG)
# print(log_raw.shape)
# print(log_raw.isna().sum())
# print(int(log_raw["사출압력"].eq(0).sum()))
# print(int(log_raw["스크루속도"].eq(-999).sum()))
# print(int(log_raw["배럴온도"].eq(999).sum()))

# 실습2
# print(df.shape)
# print(df.head(3).to_string(index=False))
# print(df.info())
# print(df['최대사출속도'].describe())

# 실습3
# log_raw
# partial = pd.read_csv(F_LOG, na_values={
#     '배럴온도': [999], '스크루속도': [-999]})
# normalized = pd.read_csv(F_LOG, na_values={
#     '배럴온도': [999], '스크루속도': [-999],'사출압력': [0]})

# print(int(log_raw.isna().sum().sum()),
#       int(partial.isna().sum().sum()),
#       int(normalized.isna().sum().sum()))

# 실습4
# count = df.isna().sum()
# ratio_pct = count / len(df) * 100
# summary = pd.DataFrame({'결측개수': count, '결측률_%': ratio_pct})
# missing_summary = summary.loc[summary['결측개수' > 0].copy()]
# print(missing_summary.round(1).to_strint())
# print(len(missing_summary))


# 실습5
# print(
#     ratio_pct.sort_values(
#         ascending=False,
#         kind="stable"
#        ).head(3)
# )
# row_missing = df.isna().sum(axis=1)
# print(int((row_missing == 0).sum()),
#       int((row_missing == 0).sum()))
# many_missing = df.loc[row_missing >= 5]
# print(many_missing.shape)

# 실습6
# cols = ["최대사출속도", "감압시간"]

# print(df[cols].isna().sum())
# print(df[cols].isna().head(10))

# missing_a = df["최대사출속도"].isna()
# missing_b = df["감압시간"].isna()

# both_missing = missing_a & missing_b

# print(int(both_missing.sum()))
# print(round(both_missing.mean() * 100, 1))


# rows_removed = df.dropna()    
# cols_removed = df.dropna(axis=1)
# print(rows_removed.shape)   
# print(cols_removed.shape)   
# print(df.shape)    


# print(df.dropna(how='all').shape)
# print(df.dropna(thresh=20).shape)
# print(int(df['불량여부'].isna().sum()))
# print(df.dropna(subset=['불량여부']).shape)


# META = ['측정시각', '사출기', '불량여부']
# feature_cols = [c for c in df.columns if c not in META]
#   feature_cols = []
#   for c in df.columns:
#     if c not in META:
#         feature_cols.append(c)

# feature_rate = df[feature_cols].isna().mean()
# drop_cols = feature_rate[feature_rate >= 0.4].index.tolist()
# print(drop_cols)
# base = df.drop(columns=drop_cols).copy()
# print(base.shape)


# 실습 6
NA_RULES = {'배럴온도': [999], '사출압력': [0], '스크루속도': [-999]}
log = pd.read_csv(F_LOG, na_values=NA_RULES, parse_dates=['측정시각'])    # 측정시각을 날짜,시간으로 읽도록 지정
log['측정시각'] = pd.to_datetime(log['측정시각'], errors='raise')   # 날짜, 시간 변환 명시적 확인 (에러 처리)
unknown = log.loc[log['사출기'].isna()].copy()
known = log.loc[log['사출기'].notna()].copy()

known = known.sort_values(['사출기', '측정시각'])
print(len(known), len(unknown))      # 15 1
print(int(log.isna().sum().sum()))

# 앞의 값
candidate = (known.groupby("사출기")["배럴온도"].ffill(limit=1))

# 온도가 실제로 있었던 시각만 표시
observed_at = known['측정시각'].where(known['배럴온도'].notna())
# print(observed_at)
# 마지막으로 온도가 있었던 시각
last_time = observed_at.groupby(known['사출기']).ffill()
# 현재 기록의 시각 - 마지막으로 온도를 실제 측정한 시각
gap = known['측정시각'] - last_time
print(known['측정시각'], last_time)

can_fill = (known['배럴온도'].isna() & candidate.notna()
            & gap.le(pd.Timedelta('2min')))

# gap.le(pd.Timedelta('2min'))
# - .le : 이하인지 비교
# - pd.Timedelta('2min') : 2분

# 허용 위치에 온도 넣기
known.loc[can_fill, "배럴온도"] = candidate.loc[can_fill]
print(int(can_fill.sum()))      # 3