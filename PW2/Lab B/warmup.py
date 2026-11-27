import numpy as np
from scipy.optimize import newton, minimize


def gradient_descent(df, x0, lr=0.01):
    x = x0
    for i in range(10000):
        x_new = x - lr * df(x)
        if abs(x_new - x) < 1e-8:
            return x_new
        x = x_new
    return x

# Part 2A

def f(x):
    return (x - 3)**2 + 1

def df(x):
    return 2 * (x - 3)

def d2f(x):
    return 2.0

print("Part 2A")

x0 = 0

gd = gradient_descent(df, x0)
nt = newton(df, x0, fprime=d2f)
sl = minimize(f, x0, method="SLSQP")

print("Gradient descent:", gd)
print("Newton:", nt)
print("SLSQP:", sl.x[0])

# Part 2B
def g(x):
    return x**4 - 3*x**2 + x + 5

def dg(x):
    return 4*x**3 - 6*x + 1

def d2g(x):
    return 12*x**2 - 6

print("\nPart 2B")

for x0 in [0, 2]:
    gd = gradient_descent(dg, x0)
    nt = newton(dg, x0, fprime=d2g)
    sl = minimize(g, x0, method="SLSQP")

    print("\nStarting point:", x0)
    print("Gradient descent:", gd)
    print("Newton:", nt)
    print("SLSQP:", sl.x[0])

    if d2g(nt) > 0:
        print("Newton found a minimum")
    elif d2g(nt) < 0:
        print("Newton found a maximum")