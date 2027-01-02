import pandas as pd

# Load Student data
student_data = pd.read_csv("Student_data.csv")

x = student_data.iloc[:, :-1].values
y = student_data.iloc[:, -1].values

hypothesis = None

for i in range(len(x)):
    if y[i] == "pass":  
        if hypothesis is None:
            hypothesis = list(x[i].copy())
        else:
            for j in range(len(hypothesis)):
                if hypothesis[j] != x[i][j]:
                    hypothesis[j] = "?"

print("Final Hypothesis:", hypothesis)

# Test with new student records
def predict_status(student, hypothesis):
    for i in range(len(hypothesis)):
        if hypothesis[i] != "?" and hypothesis[i] != student[i]:
            return "Fail"
    return "Pass"

test1 = ["high", "yes", "high"]
test2 = ["medium", "yes", "high"]
test3 = ["high", "no", "low"]

print("Test 1:", predict_status(test1, hypothesis))
print("Test 2:", predict_status(test2, hypothesis))
print("Test 3:", predict_status(test3, hypothesis))
