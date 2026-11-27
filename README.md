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
# PW5 — Signal Processing: Where Was the Earthquake, and How Strong?

## Task 1 — Seismic Record

Two seismic datasets were provided, each containing three channels: Z (vertical), N (north–south), and E (east–west).

The sampling frequency was 100 Hz.

The first, weaker shaking corresponded to the P-wave and was most visible on the vertical channel. The later, stronger shaking corresponds to the S-wave and is more visible on the horizontal channels.

Before the earthquake, the station was not completely still because of background seismic noise.

## Task 2 — Fourier Transform

The Fast Fourier Transform (FFT) was used to convert the signal from the time domain to the frequency domain.

The `fftfreq` function provides the actual frequencies in Hz corresponding to the FFT elements.

The spectrum was symmetric around zero because the original signal was real-valued.

The quiet part of the record contains background noise, including low-frequency microseisms caused by ocean waves. The earthquake introduces additional energy at higher frequencies.

## Task 3 — Inverse Transform and Filtering

The inverse Fourier transform (IFFT) was used to reconstruct the original signal.

The reconstruction was verified using `np.allclose`, which returned True for both datasets.

A manual band-pass filter between 0.5 and 10 Hz was applied to all three channels.

The lower cut-off removes low-frequency background noise, while the upper cut-off removes high-frequency noise. The removed signal contains frequency components outside the selected band.

## Task 4 — Signal Envelope

The envelope was calculated using a moving average of the absolute signal.

Three window sizes were compared:

- 0.05 s: too short, producing a fluctuating envelope.
- 0.5 s: provides a balance between smoothing and time resolution.
- 5 s: too long, smoothing important changes and reducing arrival-time precision.

The 0.5 s window was selected for arrival detection.

## Task 5 — Arrival Times

The P-wave arrival was detected when the vertical envelope exceeded 5% of its maximum.

The S-wave arrival was detected when the horizontal envelope exceeded 10% of its maximum, at least two seconds after the P-wave arrival.

| Parameter | Earthquake A | Earthquake B |
|---|---:|---:|
| P arrival (s) | 108.42 | 84.25 |
| S arrival (s) | 144.08 | 102.43 |
| Horizontal maximum (s) | 152.03 | 104.96 |

The maximum amplitude occurs after the actual arrival of the S-wave. Using the maximum instead of the arrival time would overestimate the distance to the earthquake.

## Task 6 — Earthquake Distance

The following wave velocities were used:

- P-wave velocity: 6.2 km/s
- S-wave velocity: 3.6 km/s

The distance was calculated from the difference between the P-wave and S-wave arrival times.

| Parameter | Earthquake A | Earthquake B |
|---|---:|---:|
| Distance (km) | 306.13 | 156.07 |
| Origin time (s) | 59.04 | 59.08 |
| Distance uncertainty (km) | 8.58 | 8.58 |

An uncertainty of one second in the S-wave arrival time produces a distance uncertainty of approximately 8.58 km.

## Task 7 — Spectrogram

A spectrogram was generated using the raw vertical channel.

Unlike a single Fourier spectrum, the spectrogram shows how the frequency content changes over time.

The P-wave is generally associated with higher frequencies, while the later surface waves contain lower frequencies. The spectrogram helps distinguish the different stages of seismic activity.

## Task 8 — Earthquake Magnitude

The peak ground velocity (PGV) was calculated from the maximum total horizontal motion of the raw signal.

The regional magnitude formula was applied using PGV and earthquake distance.

| Parameter | Earthquake A | Earthquake B |
|---|---:|---:|
| PGV (cm/s) | 1.5105 | 0.5711 |
| Magnitude | 6.66 | 5.36 |

The distance correction is necessary because seismic amplitudes decrease with distance. Without this correction, the magnitude of the same earthquake would be underestimated at a more distant station.

According to the provided formula, an increase of one magnitude unit at the same distance corresponds to an increase in PGV by a factor of 10^0.55, approximately 3.55.

## Task 9 — Complete Analysis System

The `analyse.py` script was developed to analyse both seismic datasets using the same function and parameters.

The `report.py` script was developed to generate a summary of the results.

### Final Results

| Earthquake | P arrival (s) | S arrival (s) | Distance (km) | PGV (cm/s) | Magnitude |
|---|---:|---:|---:|---:|---:|
| A | 108.42 | 144.08 | 306.13 | 1.5105 | 6.66 |
| B | 84.25 | 102.43 | 156.07 | 0.5711 | 5.36 |

Earthquake B was closer to the seismic station, while Earthquake A was stronger.

## Task 10 — Snakemake Automation

A Snakefile containing three rules was created:

- `analyse`: processes both seismic datasets.
- `report`: generates the earthquake summary.
- `all`: defines the final output of the pipeline.

The initial execution regenerated the results. A repeated execution did not require additional calculations when the inputs remained unchanged.

Changing only the report should rerun the reporting rule, while changing the filter parameters should rerun both the analysis and reporting rules.

A technical error occurred during the final modification tests, so the complete automation behaviour could not be verified.

## Conclusion

This practical work demonstrated the application of digital signal processing to earthquake analysis.

Fourier transforms, frequency filtering, envelopes, arrival detection, and spectrograms were used to analyse seismic signals and estimate earthquake distances and magnitudes.

Both earthquakes were successfully analysed, although the final automation tests were not fully completed.