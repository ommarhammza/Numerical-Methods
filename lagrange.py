import numpy as np

# Data points
x = np.array([1, 4, 6])
y = np.array([0, 1.368294, 1.791760])

# Interpolation point
xp = 2

# Final answer
yp = 0

# Lagrange Interpolation
for i in range(len(x)):

    p = 1

    for j in range(len(x)):

        if i != j:
            p = p * (xp - x[j]) / (x[i] - x[j])

    yp = yp + p * y[i]

print("Interpolated value =", yp)