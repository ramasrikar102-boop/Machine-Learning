import pandas as pd
import datetime as dt




Details = {
    "Rollno": [193,"D11",865,561,"B67","C78"],
    "NAME":["A","B","C","D","E","F"],
    "Dept":["CSE","CSE","ECE","AIML","AIML","IT"],
    "marks":[90,80,70,31,50,40]
}
df = pd.DataFrame(Details)
# print(df)
# print("Head:")
# print(df.head())
# print("Tail:")

# print(df.tail())
# print("Shape:")

# print(df.shape)
# print("Data Types:")
# print(df.dtypes)
#converting dictionary to List:

# arr = df.columns.to_list()
# print(arr)
# print(df[['Rollno','marks']])
# print(df[df["Dept"] == "AIML" ])
# print("--------------------------------")
# print(df[df["marks"] >= 40])
# df["DOB"] = pd.to_datetime(["2007-01-01","2008-02-02","2008-03-03","2008-04-04","2016-05-05","2008-06-06"])
# print(df)

#split year, month, day from DOB column:
# df["Year"] = df["DOB"].dt.year
# df["Month"] = df["DOB"].dt.month
# df["Day"] = df["DOB"].dt.day    
# print(df[df["Year"] == 2008])
# print(df)

print(df[(df["Dept"] == "AIML") & (df["marks"] >= 40)])
