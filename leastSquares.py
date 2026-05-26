import numpy as np

# Data
x = np.array([1,2,3,4,5,6,7])
y = np.array([0.5,2.5,2,4,3.5,6,5.5])

# Number of points
n = len(x)

# Summations
sum_x = np.sum(x)
sum_y = np.sum(y)
sum_xy = np.sum(x * y)
sum_x2 = np.sum(x**2)

# Matrix A
A = np.array([
    [n, sum_x],
    [sum_x, sum_x2]
])

# Matrix B
B = np.array([
    sum_y,
    sum_xy
])

# Solve for a and b
a, b = np.linalg.solve(A, B)

# Print equation
print("a =", a)
print("b =", b)

print(f"\nEquation:")
print(f"y = {a:.6f} + {b:.6f}x")