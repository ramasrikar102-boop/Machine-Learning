import pandas as pd
loan_data = pd.read_csv("Loan_data.csv")
# print(loan_data)
x = loan_data.iloc[:, :-1].values
# print(x)
y = loan_data.iloc[:, -1].values
# print(y)
hypothesis = None
for i in range(len(x)):
    if y[i] == "Yes":
        if hypothesis is None:
            hypothesis = x[i].copy()
        else:
            for j in range(len(hypothesis)):
                if hypothesis[j] != x[i][j]:
                    hypothesis[j] = "?"
#         print("Record",i+1)
#         print("Hypothesis:", hypothesis)
#         print("--------------------------------------------------")
# print("Final Hypothesis:", hypothesis)

#Test with new loan application
def predict_loan(application, hypothesis):
    for i in range(len(hypothesis)):
        if hypothesis[i] != "?" and hypothesis[i] != application[i]:
            return "Loan Rejected"
    return "Loan Approved"
test1  = ["High", "Permanent", "Good", "Yes","Yes"]
test2 = ["High", "Temporary", "Good", "No","No"]
test3 = ["Medium", "Permanent", "Poor", "No","No"]

print("Test 1:", predict_loan(test1, hypothesis))
print("Test 2:", predict_loan(test2, hypothesis))
print("Test 3:", predict_loan(test3, hypothesis))