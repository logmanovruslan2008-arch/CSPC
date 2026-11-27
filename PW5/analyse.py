import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import spectrogram, find_peaks
from pathlib import Path

Path("figures").mkdir(exist_ok=True)
Path("results").mkdir(exist_ok=True)

# Save figures
def save(name):
    plt.tight_layout()
    plt.savefig("figures/" + name + ".png")
    plt.close()

# Task 3: Band-pass filter

def bandpass(x, fs, a, b):
    X = np.fft.fft(x)
    f = np.fft.fftfreq(len(x), 1/fs)

    X[(np.abs(f) < a) | (np.abs(f) > b)] = 0

    return np.fft.ifft(X).real

# Task 4: Envelope

def envelope(x, fs, seconds):
    w = max(1, int(seconds * fs))

    return np.convolve(
        np.abs(x), np.ones(w)/w, mode="same"
    )

# Task 9: Complete analysis function

def analyse(csv_file):

    d = pd.read_csv(csv_file, sep=None, engine="python")
    d.columns = d.columns.str.strip()

    t = d["time_s"].to_numpy()
    Zc = bandpass(Z, fs, 0.5, 8)
    Nc = bandpass(N, fs, 0.5, 8)
    Ec = bandpass(E, fs, 0.5, 8)

    fs = 1 / (t[1] - t[0])
    name = Path(csv_file).stem

    print("\nRecord:", name)
    print("Sampling frequency:", fs)


    # Task 1: Raw seismogram

    fig, axes = plt.subplots(3, 1, sharex=True,
                             figsize=(10, 8))

    for ax, x, label in zip(axes, [Z, N, E],
                            ["Z", "N", "E"]):
        ax.plot(t, x * 1000)
        ax.set_ylabel(label + " (mm/s)")

    axes[-1].set_xlabel("Time (s)")
    save(name + "_01_raw")


    # First 60 seconds

    fig, axes = plt.subplots(3, 1, sharex=True,
                             figsize=(10, 8))

    for ax, x, label in zip(axes, [Z, N, E],
                            ["Z", "N", "E"]):
        ax.plot(t[t < 60], x[t < 60] * 1000)
        ax.set_ylabel(label + " (mm/s)")

    axes[-1].set_xlabel("Time (s)")
    save(name + "_02_quiet")


    # Task 2: FFT

    X = np.fft.fft(Z)
    f = np.fft.fftfreq(len(Z), 1/fs)
    amplitude = 2 * np.abs(X) / len(Z)

    fig, axes = plt.subplots(2, 1, figsize=(10, 7))

    axes[0].plot(amplitude)
    axes[0].set_xlabel("Array index")
    axes[0].set_ylabel("Amplitude")

    order = np.argsort(f)

    axes[1].plot(f[order], amplitude[order])
    axes[1].set_xlabel("Frequency (Hz)")
    axes[1].set_ylabel("Amplitude")

    save(name + "_03_fft")


    # Quiet and full spectrum

    quiet = Z[t < 60]

    fq = np.fft.fftfreq(len(quiet), 1/fs)
    Aq = 2 * np.abs(np.fft.fft(quiet)) / len(quiet)

    plt.figure(figsize=(9, 5))

    plt.loglog(fq[fq > 0], Aq[fq > 0],
               label="First 60 s")

    plt.loglog(f[f > 0], amplitude[f > 0],
               label="Full record")

    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Amplitude")
    plt.legend()

    save(name + "_04_spectrum")


    # Task 3: Inverse FFT and filtering

    recovered = np.fft.ifft(np.fft.fft(Z)).real

    print("FFT reconstruction:",
          np.allclose(recovered, Z))

    Zc = bandpass(Z, fs, 0.5, 10)
    Nc = bandpass(N, fs, 0.5, 10)
    Ec = bandpass(E, fs, 0.5, 10)

    plt.figure(figsize=(10, 5))
    plt.plot(t, (Z - Zc) * 1000)
    plt.xlabel("Time (s)")
    plt.ylabel("Removed signal (mm/s)")

    save(name + "_05_removed")


    # Task 4: Envelopes

    horizontal = np.sqrt(Nc**2 + Ec**2)

    envZ = envelope(Zc, fs, 0.5)
    envH = envelope(horizontal, fs, 0.5)

    plt.figure(figsize=(10, 5))

    for seconds in [0.05, 0.5, 5]:
        env = envelope(Zc, fs, seconds)

        plt.plot(t, env * 1000,
                 label=str(seconds) + " s")

    plt.xlabel("Time (s)")
    plt.ylabel("Envelope (mm/s)")
    plt.legend()

    save(name + "_06_envelopes")


    # Task 5: Arrival times

    P_indices = np.flatnonzero(
        envZ > 0.05 * envZ.max()
    )

    tP = t[P_indices[0]]

    S_indices = np.flatnonzero(
        (t > tP + 2) &
        (envH > 0.10 * envH.max())
    )

    tS = t[S_indices[0]]

    peaks, _ = find_peaks(envH)

    peak_index = peaks[np.argmax(envH[peaks])]
    peak_time = t[peak_index]

    print("P arrival:", tP, "s")
    print("S arrival:", tS, "s")
    print("Horizontal maximum:", peak_time, "s")

    fig, axes = plt.subplots(3, 1, sharex=True,
                             figsize=(10, 8))

    for ax, x, label in zip(axes, [Zc, Nc, Ec],
                            ["Z", "N", "E"]):

        ax.plot(t, x * 1000)

        ax.axvline(tP, color="red",
                   linestyle="--", label="P arrival")

        ax.axvline(tS, color="green",
                   linestyle="--", label="S arrival")

        ax.set_ylabel(label + " (mm/s)")
        ax.legend()

    axes[-1].set_xlabel("Time (s)")

    save(name + "_07_arrivals")


    # Vertical and horizontal envelopes

    plt.figure(figsize=(10, 5))

    plt.plot(t, envZ * 1000, label="Vertical")
    plt.plot(t, envH * 1000, label="Horizontal")

    plt.axvline(tP, color="red", linestyle="--")
    plt.axvline(tS, color="green", linestyle="--")

    plt.xlabel("Time (s)")
    plt.ylabel("Envelope (mm/s)")
    plt.legend()

    save(name + "_08_detection")


    # Task 6: Distance and origin time

    vP = 6.2
    vS = 3.6

    R = (tS - tP) / (1/vS - 1/vP)

    uncertainty = 1 / (1/vS - 1/vP)

    origin = tP - R/vP

    print("Distance:", R, "km")
    print("Distance uncertainty:", uncertainty, "km")
    print("Origin time:", origin, "s")


    # Task 7: Spectrogram

    frequencies, times, S = spectrogram(
        Z, fs=fs, nperseg=256
    )

    plt.figure(figsize=(10, 6))

    plt.pcolormesh(
        times, frequencies,
        10 * np.log10(np.maximum(S, 1e-30)),
        shading="auto"
    )

    plt.ylim(0, 10)
    plt.xlabel("Time (s)")
    plt.ylabel("Frequency (Hz)")
    plt.colorbar(label="Power (dB)")

    save(name + "_09_spectrogram")


    # Task 8: Magnitude

    PGV = np.max(np.sqrt(N**2 + E**2)) * 100

    M = (np.log10(PGV) + np.log10(R) + 1) / 0.55

    print("PGV:", PGV, "cm/s")
    print("Magnitude:", M)

    return {
        "event": name,
        "tP": tP,
        "tS": tS,
        "R_km": R,
        "PGV_cm_s": PGV,
        "M": M,
        "origin_s": origin,
        "uncertainty_km": uncertainty}

# Task 9: Analyse both earthquakes
if __name__ == "__main__":

    A = analyse("data/seismogram_A.csv")
    B = analyse("data/seismogram_B.csv")

    results = pd.DataFrame([A, B])

    results.to_csv("results/events.csv", index=False)

    print("\nFinal results:")
    print(results.to_string(index=False))
    