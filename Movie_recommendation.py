import pandas as pd

movie_data = pd.read_csv("Movie_rating.csv")

x = movie_data.iloc[:, :-1].values
y = movie_data.iloc[:, -1].values

hypothesis = None

for i in range(len(x)):
    if y[i] == "yes":  
        if hypothesis is None:
            hypothesis = list(x[i].copy())
        else:
            for j in range(len(hypothesis)):
                if hypothesis[j] != x[i][j]:
                    hypothesis[j] = "?"

print("Final Hypothesis:", hypothesis)

def predict_liked(movie, hypothesis):
    for i in range(len(hypothesis)):
        if hypothesis[i] != "?" and hypothesis[i] != movie[i]:
            return "Disliked"
    return "Liked"

test1 = ["action", "tamil", "high", "long"]
test2 = ["comedy", "english", "high", "short"]
test3 = ["action", "french", "high", "short"]

print("Test 1:", predict_liked(test1, hypothesis))
print("Test 2:", predict_liked(test2, hypothesis))
print("Test 3:", predict_liked(test3, hypothesis))
