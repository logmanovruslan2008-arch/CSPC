"""PW2 Lab B Part 3 -- fit a reaction's rate constant to measured data."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import minimize

# TODO 1: read kinetics.csv (columns time, concentration) into arrays t, C.
# Set C0 = the first concentration.
df = pd.read_csv("kinetics.csv")
t = df["time"].to_numpy()
C = df["concentration"].to_numpy()
C0 = C[0]


# TODO 2: write total_error(k) = sum of (measured - C0*exp(-k*t))^2.
def total_error(k):
    k_val = float(k[0]) if np.ndim(k) > 0 else float(k)
    pred = C0 * np.exp(-k_val * t)
    return np.sum((C - pred) ** 2)


# TODO 3: minimise total_error with scipy.optimize.minimize (method "SLSQP",
# bounds [(0, 5)], start x0=0.5). Print the fitted k.
res = minimize(total_error, x0=[0.5], method="SLSQP", bounds=[(0, 5)])
k_fit = float(res.x[0])
print(f"Fitted rate constant k: {k_fit:.6f}")


# TODO 4: plot the measured data (points) and your fitted curve (line) together.
# Save as kinetics.png.
t_fine = np.linspace(t.min(), t.max(), 200)
plt.figure(figsize=(7, 4.5))
plt.scatter(t, C, label="Measured data", alpha=0.85)
plt.plot(t_fine, C0 * np.exp(-k_fit * t_fine), color="tab:red", linewidth=2,
         label=f"Fitted curve: C0*exp(-{k_fit:.4f}*t)")
plt.xlabel("Time")
plt.ylabel("Concentration")
plt.title("First-Order Reaction Kinetics Fit")
plt.legend()
plt.tight_layout()
plt.savefig("kinetics.png", dpi=180)
plt.close()