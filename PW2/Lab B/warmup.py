"""PW2 Lab B Part 2 -- three routes to a minimum."""

import numpy as np
from scipy.optimize import newton, minimize

# ----------- 2A: easy convex function -----------
def f(x):
    return (x - 3)**2 + 1

def df(x):
    return 2*(x - 3)

def d2f(x):
    return 2.0

# (1) gradient descent by hand from x0 = 0
x = 0.0
lr = 0.05
for _ in range(200):
    step = -lr * df(x)
    x += step
    if abs(step) < 1e-10:
        break
print("2A Gradient Descent:", x)

# (2) scipy.optimize.newton on df(x) = 0 with fprime=d2f
x_newton_f = newton(df, x0=0.0, fprime=d2f)
print("2A Newton:", x_newton_f)

# (3) scipy.optimize.minimize(f, x0, method="SLSQP")
res_f = minimize(f, [0.0], method="SLSQP")
print("2A SLSQP:", res_f.x[0])


# ----------- 2B: harder landscape -----------
def g(x):
    return x**4 - 3*x**2 + x + 5

def dg(x):
    return 4*x**3 - 6*x + 1

def d2g(x):
    return 12*x**2 - 6

for x0 in [0.0, 2.0]:
    print(f"\n--- 2B from x0 = {x0} ---")

    # (1) gradient descent by hand
    x = x0
    lr = 0.01
    for _ in range(500):
        step = -lr * dg(x)
        x += step
        if abs(step) < 1e-10:
            break
    print("GD:", x)

    # (2) newton on dg(x) = 0 with fprime=d2g
    x_newt = newton(dg, x0=x0, fprime=d2g)
    curv = d2g(x_newt)
    kind = "minimum" if curv > 0 else ("maximum" if curv < 0 else "other")
    print(f"Newton: {x_newt:.6f} | d2g = {curv:.4f} ({kind})")

    # (3) SLSQP
    res_g = minimize(g, [x0], method="SLSQP")
    print("SLSQP:", res_g.x[0])