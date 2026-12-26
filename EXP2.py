import pandas as pd
import numpy as np

#read the data from the CSV file
df = pd.read_csv("data.csv")
# print(df)
# write the data to a new CSV file
# file1 = df[df["DEPT "] == "IT"]
# print(file1)
# file1.to_csv("IT_dept.csv", index=False)

#Handelling missing values

# print(df.isnull())
# print(df.isnull().sum())

# df.dropna(inplace=True)
# print(df)

#replace with constant value
# df["SECTION"] = df["SECTION"].fillna("NA")
# print(df)

#replace with mean value
# df["MARK"] = df["MARK"].fillna(df["MARK"].mode()[0])
# print(df)

#print duplicates
# print(df.duplicated())
#used to count the number of duplicates in the dataframe
# print(df.duplicated().sum())

#removing the duplicates from the dataframe
# df.drop_duplicates(inplace=True)
# print(df)


#Correceting Anomalies in the data
# print(df[df["AGE"]>100])

df.loc[df["AGE"]>100, "AGE"] = np.nan
print(df)

#Create missing values with mean
df["AGE"] = df["AGE"].fillna(df["AGE"].mean())
print(df)

df.to_csv("data_cleaned.csv", index=False)