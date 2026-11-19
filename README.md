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
- Generated a side-by-side plot comparing observed data with the analytical exponential decay law $N(t) = N_0 e^{-\lambda t}$.
- The observed data points closely matched the theoretical decay curve.

Snakemake Automation:
- Created a 'Snakefile' pipeline that automatically checks whether 'decay_observed.csv' or 'plot.py' have changed and regenerates 'figure.png' accordingly without manual command execution.

## PW2 — Lab A: Free Fall Analysis

### Results
- Mean Acceleration: Mean acceleration was measured approximately -9.81 m/s², which matched with the theoretical acceleration due to the gravity (g).
- Why Acceleration is Noisy: The acceleration was calculated via numerical differentiation of velocity data. Differentiation amplified high-frequency measurement noise, making the acceleration curve very rough.
- Effect of Integrating Back: Integration is a cumulative process (summation) that acts as a low-pass filter and suppresses noise. Integrating the noisy acceleration back to velocity and position recovers the original smooth position curve y(t) within an error of ~1 meter.

### Figures
Motion Panels (PW2/Lab%20A/motion.png)!

## PW2 — Lab B: Optimization in Chemistry

### Part 2: Three Routes to a Minimum (`warmup.py`)
- **2A — Convex function $f(x) = (x - 3)^2 + 1$:** Hand-written gradient descent, `scipy.optimize.newton`, and `SLSQP` all converge to the minimum at $x \approx 3.0$.
- **2B — Harder landscape $g(x) = x^4 - 3x^2 + x + 5$:** Results depend on both the algorithm and the starting point ($x_0$). Since Newton solves $g'(x) = 0$, starting at $x_0 = 0.0$ converges to a stationary point near $x \approx 0.1699$ with $g''(x) \approx -5.6535 < 0$ (a local maximum), whereas starting at $x_0 = 2.0$ converges to $x \approx 1.1309$ with $g''(x) \approx 9.3472 > 0$ (a local minimum). Gradient descent and `SLSQP` also differ depending on step size/initial guess and landscape curvature.

### Part 3: Reaction Kinetics (`kinetics.py`)
- Starting concentration $C_0 = 104.082$; fitted first-order rate constant $k \approx 0.2618$ (close to $0.25$). Plot saved to `PW2/Lab B/kinetics.png`.

### Part 4: Chemical Equilibrium (`equilibrium.py`)
- For $\mathrm{H_2 + I_2 \rightleftharpoons 2HI}$ with $K = 15.6$ and initial $1.0\text{ mol}$ of $\mathrm{H_2}$ and $\mathrm{I_2}$, both `newton` and `SLSQP` (minimizing `k_imbalance(x)**2`) agree on reaction extent $x \approx 0.6638$, giving equilibrium amounts $n_{\mathrm{H_2}} \approx 0.3362\text{ mol}$, $n_{\mathrm{I_2}} \approx 0.3362\text{ mol}$, and $n_{\mathrm{HI}} \approx 1.3277\text{ mol}$. Plot saved to `PW2/Lab B/equilibrium.png`.

### Part 5: Titration Equivalence Point (`titration.py`)
- Using `np.gradient(pH, V)` and `np.argmax`, the steepest pH jump (equivalence point) occurs at $V \approx 50.0\text{ mL}$. Side-by-side plots saved to `PW2/Lab B/titration.png`.