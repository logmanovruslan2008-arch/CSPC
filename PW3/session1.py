import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import shapiro, probplot

# Task 1: Load the data

df = pd.read_csv("heart.csv", sep=r"\s+", encoding="utf-8-sig")
df.columns = df.columns.str.strip()
print(df.columns.tolist())

print("Dataset shape:", df.shape)
print(df.head())

columns = ["age", "chol", "trestbps", "thalach"]

data = df[columns]

print("\nSummary statistics:")
print(data.describe())

# Task 2: Distributions

fig, axes = plt.subplots(2, 2, figsize=(10, 8))
for column, ax in zip(columns, axes.flat):
    ax.hist(df[column], bins=20, edgecolor="black")
    ax.set_title(column)
    ax.set_xlabel(column)
    ax.set_ylabel("Frequency")

plt.tight_layout()
plt.savefig("distributions.png")
plt.show()

# Task 3: Normality test

print("\nShapiro-Wilk normality test:")

for column in columns:
    statistic, p = shapiro(df[column])
    print(column, "W =", statistic, "p-value =", p)

    if p > 0.05:
        print("Normality is not rejected")
    else:
        print("Normality is rejected")

# Q-Q plots

fig, axes = plt.subplots(2, 2, figsize=(10, 8))

for column, ax in zip(columns, axes.flat):
    probplot(df[column], dist="norm", plot=ax)
    ax.set_title(column)

plt.tight_layout()
plt.savefig("normality.png")
plt.show()
