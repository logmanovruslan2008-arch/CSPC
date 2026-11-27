import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import mannwhitneyu, spearmanr, pearsonr
from scipy.stats import sem, entropy

# Task 4: Heart rate comparison

df = pd.read_csv("heart.csv", sep=r"\s+", encoding="utf-8-sig")
df.columns = df.columns.str.strip()

healthy = df[df["target"] == 0]["thalach"]
disease = df[df["target"] == 1]["thalach"]

U, p = mannwhitneyu(healthy, disease, alternative="two-sided")

print("\nTask 4: Heart rate comparison")
print("U statistic:", U)
print("p-value:", p)

if p < 0.05:
    print("Significant difference between groups")
else:
    print("No significant difference")

print("Healthy mean:", healthy.mean())
print("Healthy SEM:", sem(healthy))

print("Disease mean:", disease.mean())
print("Disease SEM:", sem(disease))

plt.figure(figsize=(7, 5))
plt.bar(
    ["Healthy", "Disease"],
    [healthy.mean(), disease.mean()],
    yerr=[sem(healthy), sem(disease)],
    capsize=8)
plt.ylabel("Maximum heart rate (bpm)")
plt.title("Mean heart rate with standard error")
plt.tight_layout()
plt.savefig("heart_rate_comparison.png")
plt.show()

# Task 5: Age and heart rate correlation

r, p = spearmanr(df["age"], df["thalach"])

print("\nTask 5: Spearman correlation")
print("Correlation:", r)
print("p-value:", p)

plt.figure(figsize=(7, 5))
plt.scatter(df["age"], df["thalach"], alpha=0.6)
plt.xlabel("Age")
plt.ylabel("Maximum heart rate (bpm)")
plt.title("Age vs maximum heart rate")
plt.tight_layout()
plt.savefig("age_heart_rate.png")
plt.show()

# Task 6: Naive chemical analysis

chem = pd.read_csv("chemicals_cancer.csv", sep=None,
                   engine="python", encoding="utf-8-sig")

chem.columns = chem.columns.str.strip()
print(chem.columns.tolist())

r_benzene, p_benzene = pearsonr(
    chem["benzene"], chem["malignancy"])
r_cadmium, p_cadmium = pearsonr(
    chem["cadmium"], chem["malignancy"])

print("\nTask 6: Before filtering")
print("Benzene:", r_benzene)
print("Cadmium:", r_cadmium)

# Task 7: Confounding variable

filtered = chem[
    (chem["pollution_index"] > 40) &
    (chem["pollution_index"] < 60)]

r_benzene2, p_benzene2 = pearsonr(
    filtered["benzene"], filtered["malignancy"])

r_cadmium2, p_cadmium2 = pearsonr(
    filtered["cadmium"], filtered["malignancy"])

print("\nTask 7: After filtering")
print("Number of patients:", len(filtered))
print("Benzene:", r_benzene2)
print("Cadmium:", r_cadmium2)

plt.figure(figsize=(8, 5))

x = np.arange(2)

plt.bar(
    x - 0.15,
    [r_benzene, r_cadmium],
    width=0.3,
    label="Before filtering")
plt.bar(
    x + 0.15,
    [r_benzene2, r_cadmium2],
    width=0.3,
    label="After filtering")
plt.xticks(x, ["Benzene", "Cadmium"])
plt.ylabel("Pearson correlation")
plt.title("Effect of controlling for pollution")
plt.legend()
plt.tight_layout()
plt.savefig("chemical_correlations.png")
plt.show()

# Bonus: Shannon entropy

probabilities = df["target"].value_counts(normalize=True)

H = entropy(probabilities, base=2)

print("\nBonus: Shannon entropy")
print(probabilities)
print("Entropy:", H, "bits")
