# CSPC - Computer Science for Physics and Chemistry

My coursework repository. Each practical is under PW<n>/Lab <X>/.

## Setup
Create the environment for a given lab:
```bash
conda env create -f PW<n>/Lab <X>/environment.yml
conda activate cspc
---

## PW1 - Lab A: Reproducible Foundations

What have i built:
- Structure for PW1/Lab A with simulation, tests, and conda environment files.

Speed comparison (loop vs NumPy):
- loop : 2.7049 s
- numpy : 0.0003 s
- speed-up: 9324.48 x faster

Tests: all were passed : yes

Conclusion:
- Vectorized operations with NumPy drastically outperformed standard pure Python loops to simulate the decay across large atom populations. Setting up an isolated Conda environment and automated pytest unit tested ensures strict code reproducibility.

## PW1 --- Lab B: Data, Plotting, and Automation

Data Summary:

- Read radioactive decay observations from `decay_observed.csv`.
- Generated a side-by-side plot comparing observed data with the analytical exponential decay law N(t) = N_0 e^{-\lambda t}.
- The observed data points closely matched the theoretical decay curve.

Snakemake Automation:

- Created a 'Snakefile' pipeline that automatically checks whether 'decay_observed.csv' or 'plot.py' have changed and regenerates 'figure.png' accordingly without manual command execution.

## PW2 — Lab A: Free Fall Analysis

### Results

- Mean Acceleration: Mean acceleration was measured approximately -9.81 m/s², which matched with the theoretical acceleration due to the gravity (g).

- Why Acceleration was Noisy: The acceleration was calculated via numerical differentiation of velocity data. Differentiation amplified high-frequency measurement noise, making the acceleration curve very rough.

- Effect of Integrating Back: Integration was a cumulative process (summation) that acted as a low-pass filter and suppressed noise. Integrating the noisy acceleration back to velocity and position recovered the original smooth position curve y(t) within an error of ~1 meter.

### Figures
Motion Panels (PW2/Lab%20A/motion.png)!

## PW2 — Lab B: Optimization in Chemistry

### Part 2 — Optimization methods

For the function f(x), all three methods found the minimum at x ≈ 3.
For the function g(x), the results were different depending on the starting point.

| Starting point | Gradient Descent | Newton | SLSQP |
|---|---:|---:|---:|
| x0 = 0 | -1.301 | 0.170 | -1.301 |
| x0 = 2 | 1.131 | 1.131 | -1.301 |

Newton found a maximum when starting from x0 = 0 because the second derivative was negative. When starting from x0 = 2, Newton found a local minimum.

Obtained results shown that the starting point and the choice of optimization method were important.

### Part 3 — Reaction kinetics

SLSQP was used to minimize the sum of squared errors between the measured and calculated concentrations.

The fitted rate constant was k = 0.26176.

The experimental data and the fitted curve were shown in kinetics.png.

### Part 4 — Chemical equilibrium

Newton and SLSQP gave approximately the same result:

- Newton: x = 0.663848
- SLSQP: x = 0.663847

Equilibrium composition:

- H2 = 0.33615 mol
- I2 = 0.33615 mol
- HI = 1.32770 mol

Both methods gave almost identical results. The equilibrium composition was illustrated in equilibrium.png.

### Part 5 — Titration (Bonus)

The numerical derivative of the pH curve was calculated using np.gradient(). The maximum slope was found using np.argmax().
The equivalence point was found at V = 50.0 mL.
The titration curve and its derivative are shown in titration.png.

# PW3 — Data, Distributions, Testing, and Causation

## Session 1 — Characterise the Data

### Task 1 — Load the Data

The Heart Disease Cleveland dataset was loaded using pandas. It contained 303 patients and 14 columns.
The four continuous variables selected for the analysis were age, cholesterol (chol), resting blood pressure (trestbps), and maximum heart rate (thalach).

Source: Heart Disease Cleveland dataset, Kaggle (ritwikb3/heart-disease-cleveland).

### Task 2 — Distributions

Histograms were created for the four continuous variables.
- Age: slightly negatively skewed.
- Cholesterol: positively skewed, with some unusually high values.
- Resting blood pressure: positively skewed.
- Maximum heart rate: negatively skewed.

### Task 3 — Normality

The Shapiro–Wilk test and Q-Q plots were used to investigate normality. The significance level was set to 0.05.

| Variable | p-value | Normality |
|---|---:|---|
| Age | 0.006069 | Rejected |
| Cholesterol | 5.91e-09 | Rejected |
| Resting blood pressure | 1.80e-06 | Rejected |
| Maximum heart rate | 6.99e-05 | Rejected |

All four variables had p-values below 0.05. Therefore, the hypothesis of normality was rejected for all four variables.

## Session 2 — Draw Conclusions

### Task 4 — Heart Rate Comparison

The Mann–Whitney U test was selected because maximum heart rate did not follow a normal distribution.

Results:

- U statistic: 16989.5
- p-value: 1.86e-13

There was a statistically significant difference between the two groups.

The standard error of the mean (SEM) was used to estimate the uncertainty of each group mean.

| Group | Mean (bpm) | SEM (bpm) |
|---|---:|---:|
| Healthy | 158.38 | 1.50 |
| Heart disease | 139.26 | 1.92 |

Healthy patients reached a higher maximum heart rate on average. The bar chart with error bars supported the conclusion of the statistical test.

### Task 5 — Age and Heart Rate

Spearman correlation was selected because the variables were not normally distributed.

Results:

- Spearman correlation: -0.3916
- p-value: 1.51e-12

There was a statistically significant moderate negative correlation between age and maximum heart rate. Older patients tended to reach lower maximum heart rates.

### Task 6 — Naive Chemical Analysis

The Pearson correlation coefficient was calculated between each chemical and malignancy.

| Chemical | Correlation |
|---|---:|
| Benzene | 0.3847 |
| Cadmium | 0.8800 |

Initially, cadmium appears to be the main cause of malignancy because it had a much stronger positive correlation.

However, correlation did not necessarily imply causation.

### Task 7 — Confounding Variable

The pollution index was investigated as a potential confounding variable.

Patients with a pollution index between 40 and 60 were selected to reduce the influence of pollution. The filtered dataset contained 199 patients.

| Chemical | Before filtering | After filtering |
|---|---:|---:|
| Benzene | 0.3847 | 0.7016 |
| Cadmium | 0.8800 | 0.3157 |

After filtering, the correlation between benzene and malignancy increased, while the correlation between cadmium and malignancy decreased.

This suggested that benzene was the intended causal factor in this synthetic dataset, while the strong initial association with cadmium was largely explained by the confounding effect of pollution.

The analysis demonstrated the difference between correlation and causation. However, observational correlations alone could not establish causality with certainty.

### Bonus — Shannon Entropy

Shannon entropy was calculated for the target column.

- Healthy patients: 54.13%
- Heart disease patients: 45.87%
- Shannon entropy: 0.9951 bits

The maximum entropy for a binary variable was 1 bit. The calculated entropy was very close to this maximum, indicating that the two categories were almost balanced and that the target category was difficult to predict without additional information.

## Conclusion

This practical work demonstrated how to analyse distributions, tested normality, compared groups, measured uncertainty, calculated correlations, and investigated confounding variables.

The results also demonstrated why a strong correlation did not necessarily indicate a causal relationship.
