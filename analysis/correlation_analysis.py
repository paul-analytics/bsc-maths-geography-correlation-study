"""Reproduce the project's Pearson correlations from data/scores.csv."""
from pathlib import Path
import pandas as pd
from scipy import stats

df = pd.read_csv(Path(__file__).resolve().parent.parent / "data" / "scores.csv")
schools = {
    "Community": ("mathperfcomm", "Geoperfcomm"),
    "Girls' Day": ("mathpergirlsday", "Geoperfgirlsday"),
    "Darawa": ("mathsperfdarawa", "Geoperfdarawa"),
}
print(f"{'School':<12}{'n':>4}{'Maths mean':>12}{'Geo mean':>10}{'r':>7}{'p':>8}")
for name, (m, g) in schools.items():
    d = df[[m, g]].dropna()
    r, p = stats.pearsonr(d[m], d[g])
    print(f"{name:<12}{len(d):>4}{d[m].mean():>12.2f}{d[g].mean():>10.2f}{r:>7.2f}{p:>8.3f}")
