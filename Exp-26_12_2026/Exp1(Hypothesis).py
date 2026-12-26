import numpy as np
x = np.array([1,2,3,4,5])
y = np.array([20,30,40,50,60])
# multiple hypothesis create on input data
h1 = x
h2 = 10*x
h3 = 3*x
# finding the error for all the hypothesis
err1 = np.mean((y-h1)**2)
err2 = np.mean((y-h2)**2)
err3 = np.mean((y-h3)**2)


print("Error for h1:", err1)
print("Error for h2:", err2)
print("Error for h3:", err3)