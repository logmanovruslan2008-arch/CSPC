import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize

# Read experimental data

t, C = np.loadtxt("kinetics.csv",
                  delimiter="\t",
                  skiprows=1,
                  unpack=True)

C0 = C[0]

# Calculate the total squared error

def total_error(k):
    predicted = C0 * np.exp(-k * t)
    return np.sum((C - predicted)**2)

# Find the best rate constant

result = minimize(total_error,
                  x0=0.5,
                  method="SLSQP",
                  bounds=[(0, 5)])

k = result.x[0]

print("Fitted rate constant:", k)

# Calculate the fitted curve

C_fit = C0 * np.exp(-k * t)

# Plot
plt.scatter(t, C, label="Measured data")
plt.plot(t, C_fit, label="Fitted curve")
plt.xlabel("Time")
plt.ylabel("Concentration")
plt.title("First-order reaction kinetics")
plt.legend()
plt.grid()
plt.savefig("kinetics.png")
plt.show()
