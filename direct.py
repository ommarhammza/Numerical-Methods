import numpy as np

# Data
x = np.array([1, 4, 6])
y = np.array([0, 1.368294, 1.791760])

# Degree
degree = 2

# Find coefficients
coeff = np.polyfit(x, y, degree)

# Create polynomial
poly = np.poly1d(coeff)

# Print equation
print("Polynomial Equation:")
print(poly)

# Calculate P(2)
print("\nP(2) =", poly(2))