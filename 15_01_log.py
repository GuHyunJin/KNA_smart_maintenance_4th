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


META = ['측정시각', '사출기', '불량여부']
feature_cols = [c for c in df.columns if c not in META]
  feature_cols = []
  for c in df.columns:
    if c not in META:
        feature_cols.append(c)

feature_rate = df[feature_cols].isna().mean()
drop_cols = feature_rate[feature_rate >= 0.4].index.tolist()
print(drop_cols)
base = df.drop(columns=drop_cols).copy()
print(base.shape)