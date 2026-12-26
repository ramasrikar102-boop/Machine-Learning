import pandas as pd
import datetime as dt

employee_data = {
    
    "EmployeeID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "Name": ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"],
    "Department": ["HR", "Finance", "IT", "Marketing", "IT", "Finance", "HR", "Marketing", "IT", "Finance"],
    "GENDER": ["M", "F", "F", "F", "M", "F", "M", "F", "M", "F"],
    "Salary": [50000, 60000, 55000, 70000, 65000, 62000, 58000, 72000, 54000, 61000],
    "JoiningDate": pd.to_datetime(["2000-01-15", "2000-03-22", "2021-07-10", "2000-11-05", "2020-06-30", "2000-09-12", "2021-02-18", "2018-08-25", "2020-12-01", "2019-05-14"])
}
df = pd.DataFrame(employee_data)

df["Year"] = df["JoiningDate"].dt.year
df["Month"] = df["JoiningDate"].dt.month
df["Day"] = df["JoiningDate"].dt.day

print(df[((df["Department"] == "IT") & (df["GENDER"] == "F")) & (df["Salary"] > 20000)])
print("--------------------------------")

print(df["Name"][df["Year"] == 2000])
print("--------------------------------")


df["Bonus"] = 5000
df["Total Salary"] = df["Salary"] + df["Bonus"]
print(df)