import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import newton, minimize

K = 15.6
a = b = 1.0

# Equilibrium equation

def k_imbalance(x):
    return (2*x)**2 / ((a-x)*(b-x)) - K

# Method 1: Newton

x_newton = newton(k_imbalance, x0=0.5)

# Method 2: SLSQP

result = minimize(lambda x: k_imbalance(x)**2,
                  x0=[0.5],
                  method="SLSQP",
                  bounds=[(0, 0.999)])
x_slsqp = result.x[0]

print("Newton:", x_newton)
print("SLSQP:", x_slsqp)

# Equilibrium amounts

x_eq = x_newton

H2 = a - x_eq
I2 = b - x_eq
HI = 2 * x_eq

print("H2:", H2, "mol")
print("I2:", I2, "mol")
print("HI:", HI, "mol")

# Plot
x = np.linspace(0, 1, 100)

plt.plot(x, a-x, label="H2")
plt.plot(x, b-x, "--", label="I2")
plt.plot(x, 2*x, label="HI")
plt.axvline(x_eq, color="black",
            linestyle="--", label="Equilibrium")
plt.xlabel("Reaction extent")
plt.ylabel("Amount (mol)")
plt.title("Chemical equilibrium")
plt.legend()
plt.grid()
plt.savefig("equilibrium.png")
plt.show()