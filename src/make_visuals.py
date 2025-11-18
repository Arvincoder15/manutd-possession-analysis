import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load the combined CSV
df = pd.read_csv("../data/processed/manutd_possession_2019_2026.csv")

# -----------------------------
# 1. Overall PPG: low vs high
# -----------------------------
overall_ppg = df.groupby("PossBand")["Points"].mean().reindex(["<50", ">=50"])

plt.figure(figsize=(6, 4))
overall_ppg.plot(kind="bar")
plt.title("Points per Game by Possession Band (2019–2026)")
plt.xlabel("Possession Band")
plt.ylabel("Points per Game")
plt.xticks([0,1], ["< 50%", "≥ 50%"], rotation=0)

for i, v in enumerate(overall_ppg):
    plt.text(i, v + 0.03, f"{v:.2f}", ha="center", fontsize=9)

plt.tight_layout()
plt.savefig("../figures/ppg_by_possession_band.png", dpi=300)
plt.close()


# -----------------------------
# 2. Manager era + possession
# -----------------------------
era_ppg = (
    df.groupby(["ManagerEra", "PossBand"])["Points"]
      .mean()
      .unstack("PossBand")
)

plt.figure(figsize=(8, 5))
era_ppg.plot(kind="bar")
plt.title("Points per Game by Manager Era & Possession")
plt.xlabel("Manager Era")
plt.ylabel("Points per Game")
plt.legend(title="Possession", labels=["< 50%", "≥ 50%"])
plt.xticks(rotation=20)

plt.tight_layout()
plt.savefig("../figures/ppg_by_manager_and_possession.png", dpi=300)
plt.close()


# -----------------------------
# 3. Scatter: Poss vs Points
# -----------------------------
df_sc = df.dropna(subset=["Poss", "Points", "ManagerEra"]).copy()
df_sc["Points_j"] = df_sc["Points"] + np.random.uniform(-0.1, 0.1, len(df_sc))

plt.figure(figsize=(8,5))
eras = df_sc["ManagerEra"].unique()

for era in eras:
    d = df_sc[df_sc["ManagerEra"] == era]
    plt.scatter(d["Poss"], d["Points_j"], label=era, alpha=0.7)

plt.title("Possession vs Points (Each Match, 2019–2026)")
plt.xlabel("Possession (%)")
plt.ylabel("Points (0 = loss, 1 = draw, 3 = win)")
plt.yticks([0, 1, 3], ["Loss", "Draw", "Win"])
plt.legend()

plt.tight_layout()
plt.savefig("../figures/possession_vs_points_scatter.png", dpi=300)
plt.close()

print("All figures saved to /figures/")