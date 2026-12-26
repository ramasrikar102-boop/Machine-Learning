import numpy as np
import pandas as pd

df = pd.read_csv("Example.csv")

df.loc[df["age"]>100, "age"] = np.nan
df["age"] = df["age"].fillna(df["age"].mean())
df["salary"] = df["salary"].fillna(df["salary"].mean())
df["gender"] = df["gender"].fillna(df["gender"].mode()[0])
df["dept"] = df["dept"].fillna(df["dept"].mode()[0])
df["age"] = df["age"].astype(int)

df["salary"] = df["salary"].astype(int)
df.dropna(inplace=True)
print(df)