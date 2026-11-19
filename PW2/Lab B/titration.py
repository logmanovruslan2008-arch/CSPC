"""PW2 Lab B Part 5 (bonus) -- find a titration's equivalence point."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# TODO 1: read titration.csv (columns volume_base, pH) into arrays V, pH.
df = pd.read_csv("titration.csv")
V = df["volume_base"].to_numpy()
pH = df["pH"].to_numpy()


# TODO 2: compute the slope of the pH curve with np.gradient(pH, V), and find
# the volume where that slope is largest (np.argmax). That is the
# equivalence point. Print it.
slope = np.gradient(pH, V)
idx_max = int(np.argmax(slope))
v_equiv = float(V[idx_max])
print(f"Equivalence point volume: {v_equiv:.2f} mL (max slope = {slope[idx_max]:.4f})")


# TODO 3: make two plots side by side: (left) pH vs volume with a line at the
# equivalence point; (right) the slope vs volume, showing it peaks at the
# equivalence point. Save as titration.png.
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))

ax1.plot(V, pH, color="tab:blue", linewidth=2)
ax1.axvline(v_equiv, color="tab:red", linestyle="--", label=f"Equivalence V = {v_equiv:.1f} mL")
ax1.set_xlabel("Volume of base V (mL)")
ax1.set_ylabel("pH")
ax1.set_title("Titration Curve")
ax1.legend()

ax2.plot(V, slope, color="tab:green", linewidth=2)
ax2.axvline(v_equiv, color="tab:red", linestyle="--", label=f"Peak slope at {v_equiv:.1f} mL")
ax2.set_xlabel("Volume of base V (mL)")
ax2.set_ylabel("dpH / dV")
ax2.set_title("Slope of pH Curve")
ax2.legend()

plt.tight_layout()
plt.savefig("titration.png", dpi=180)
plt.close()