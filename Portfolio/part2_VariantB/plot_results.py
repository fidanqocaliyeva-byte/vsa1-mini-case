"""results.csv faylından results.png qrafikini çəkir (əvvəl: python benchmark.py).
Lazımdır: pip install matplotlib"""
import csv

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SCENARIOS = ["random", "ascending", "descending"]
ALGOS = ["Insertion", "Merge", "Quick"]

rows = list(csv.DictReader(open("results.csv", encoding="utf-8")))
fig, axes = plt.subplots(1, 3, figsize=(16, 4.5))
for ax, scenario in zip(axes, SCENARIOS):
    for algo in ALGOS:
        pts = [(int(r["n"]), float(r["ms"])) for r in rows
               if r["scenario"] == scenario and r["algorithm"] == algo]
        if pts:
            ax.plot([p[0] for p in pts], [p[1] for p in pts], marker="o", label=algo)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_title(f"Giriş: {scenario}")
    ax.set_xlabel("N (məhsul sayı)")
    ax.set_ylabel("Vaxt (ms)")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
plt.tight_layout()
plt.savefig("results.png", dpi=150)
print("Saxlanıldı: results.png")
