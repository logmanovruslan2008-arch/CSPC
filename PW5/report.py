import pandas as pd

df = pd.read_csv("results/events.csv")

with open("results/report.txt", "w") as file:

    for _, row in df.iterrows():

        file.write(f"Earthquake analysis: {row['event']}\n")
        file.write(f"P arrival: {row['tP']:.2f} s\n")
        file.write(f"S arrival: {row['tS']:.2f} s\n")
        file.write(f"Distance: {row['R_km']:.2f} km\n")
        file.write(f"PGV: {row['PGV_cm_s']:.4f} cm/s\n")
        file.write(f"Magnitude: {row['M']:.2f}\n\n")

    closer = df.loc[df["R_km"].idxmin(), "event"]
    stronger = df.loc[df["M"].idxmax(), "event"]

    file.write(f"Closer earthquake: {closer}\n")
    file.write(f"Stronger earthquake: {stronger}\n")

print("Report created successfully.")
