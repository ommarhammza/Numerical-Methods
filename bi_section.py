def f(x):
    return x**3 + 4*x**2 - 10


def bisection(a, b, tol=0.0001, max_iter=20):

    if f(a) * f(b) > 0:
        print("Invalid Interval!")
        return

    print("-" * 85)
    print(f"{'i':<5}{'a':<12}{'b':<12}{'x':<12}{'f(x)':<15}{'Relative Error %'}")
    print("-" * 85)

    x_old = 0

    for i in range(1, max_iter + 1):

        x = (a + b) / 2

        # First iteration
        if i == 1:
            error = 100
        else:
            error = abs((x - x_old) / x) * 100

        print(f"{i:<5}"
              f"{a:<12.6f}"
              f"{b:<12.6f}"
              f"{x:<12.6f}"
              f"{f(x):<15.6f}"
              f"{error:.6f}")

        # Stop condition
        if abs(f(x)) < tol:
            print("\nRoot =", round(x, 6))
            return x

        # Update interval
        if f(a) * f(x) < 0:
            b = x
        else:
            a = x

        x_old = x


# Inputs
a = 1
b = 2

bisection(a, b)