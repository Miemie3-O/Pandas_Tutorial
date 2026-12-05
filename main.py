import pandas as pd
# print(pd.__version__)
df= pd.read_csv("data/ephad_dummy.csv")
# print(df.head(10))
# print(df.tail())
# print(df.shape)
# print(df.columns)
# print(df.info())
# print(df.memory_usage)
# print(df.dtypes)
# print(df["Name"])
# find students who score above 80
# print(df[["Name", "Department", "Exam_Score"]])
# score_above_80 = df[df["Exam_Score"] > 80]
# print(score_above_80)
doing_ICT = df[df["Department"] =="ICT"]
print(doing_ICT)