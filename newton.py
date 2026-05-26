x = [1, 4, 7]
y = [0, 1.386294, 1.945910]

xp = 2

# First Difference
d1 = []

for i in range(len(y)-1):
    d1.append(y[i+1] - y[i])

# Second Difference
d2 = []

for i in range(len(d1)-1):
    d2.append(d1[i+1] - d1[i])

# Step size
h = x[1] - x[0]

# s value
s = (xp - x[0]) / h

# Newton Forward Formula
p = y[0] + s*d1[0] + (s*(s-1)/2)*d2[0]

print("Interpolated value =", p)