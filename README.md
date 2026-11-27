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
