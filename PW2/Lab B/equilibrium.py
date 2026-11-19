"""PW2 Lab B Part 4 -- chemical equilibrium via the equilibrium constant K."""

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import newton, minimize

K = 15.6
a = b = 1.0


# TODO 1: write k_imbalance(x) = (2x)^2/((a-x)(b-x)) - K.
def k_imbalance(x):
    return (2.0 * x) ** 2 / ((a - x) * (b - x)) - K


# TODO 2 (method 1): use scipy.optimize.newton to find the root of k_imbalance
# (start x0=0.5). This is root-finding.
x_newton = float(newton(k_imbalance, x0=0.5))

# TODO 3 (method 2): use scipy.optimize.minimize to minimise k_imbalance(x)**2
# (method "SLSQP", bounds [(0, 0.999)], x0=[0.5]). Print both answers
# and confirm they agree.
res = minimize(lambda arr: k_imbalance(arr[0]) ** 2, x0=[0.5], method="SLSQP", bounds=[(0, 0.999)])
x_slsqp = float(res.x[0])

print(f"x (Newton): {x_newton:.6f}")
print(f"x (SLSQP):  {x_slsqp:.6f}")
print(f"Difference: {abs(x_newton - x_slsqp):.2e}")


# TODO 4: report the equilibrium amounts (H2, I2, HI), and plot how the three
# amounts change with the extent x, marking the equilibrium. Save equilibrium.png.
x_eq = x_newton
n_h2 = a - x_eq
n_i2 = b - x_eq
n_hi = 2.0 * x_eq
print(f"Equilibrium amounts -> H2: {n_h2:.4f} mol, I2: {n_i2:.4f} mol, HI: {n_hi:.4f} mol")

x_grid = np.linspace(0.0, 0.9, 200)
plt.figure(figsize=(7, 4.5))
plt.plot(x_grid, a - x_grid, label="H2 (1 - x)")
plt.plot(x_grid, b - x_grid, "--", label="I2 (1 - x)")
plt.plot(x_grid, 2.0 * x_grid, label="HI (2x)")
plt.axvline(x_eq, color="gray", linestyle=":", label=f"Equilibrium x ≈ {x_eq:.4f}")
plt.scatter([x_eq] * 3, [n_h2, n_i2, n_hi], color="black", zorder=5)
plt.xlabel("Reaction extent x")
plt.ylabel("Amount (mol)")
plt.title("Chemical Equilibrium: H2 + I2 <-> 2HI")
plt.legend()
plt.tight_layout()
plt.savefig("equilibrium.png", dpi=180)
plt.close()