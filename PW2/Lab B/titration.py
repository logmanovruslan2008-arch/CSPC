import numpy as np
import matplotlib.pyplot as plt

# Read data
V, pH = np.loadtxt("titration.csv",
                  delimiter="\t",
                  skiprows=1,
                  unpack=True)

# Calculate the slope

slope = np.gradient(pH, V)

# Find the equivalence point

index = np.argmax(slope)
V_eq = V[index]

print("Equivalence point:", V_eq, "mL")

# Plot the titration curve

plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.plot(V, pH)
plt.axvline(V_eq, color="red", linestyle="--")
plt.xlabel("Volume of base (mL)")
plt.ylabel("pH")
plt.title("Titration curve")
plt.grid()

# Plot the slope

plt.subplot(1, 2, 2)
plt.plot(V, slope)
plt.axvline(V_eq, color="red", linestyle="--")
plt.xlabel("Volume of base (mL)")
plt.ylabel("dpH/dV")
plt.title("Slope of titration curve")
plt.grid()
plt.tight_layout()
plt.savefig("titration.png")
plt.show()
