import sys
sys.path.insert(0, ".")

from pathlib import Path

import pandas as pd

from helpers import fmt
from part_a import clean_data
from part_b import cuisine_table


def rank(z, demand, quality, supply):
    table = z.copy()
    table["score"] = (demand * z["z_mean_orders"] + quality * z["z_mean_rating"]
                      + supply * z["z_restaurants"])
    return table.sort_values(by="score", ascending=False)


def analyse(cuisines):
    z = pd.DataFrame(index=cuisines.index)
    for name in ("mean_orders", "mean_rating", "restaurants"):
        values = cuisines[name]
        z["z_" + name] = (values - values.mean()) / values.std()

    base = rank(z, 0.50, 0.30, -0.20)
    picks = list(base.head(3).index)
    results = {}
    for i, name in enumerate(picks, start=1):
        results[f"pick_{i}"] = name
    for i, name in enumerate(picks, start=1):
        results[f"pick_{i}_score"] = base.loc[name, "score"]

    stable = picks.copy()
    alternatives = {
        "demand": (0.70, 0.20, -0.10),
        "quality": (0.30, 0.50, -0.20),
        "headroom": (0.40, 0.20, -0.40),
    }
    for scenario, weights in alternatives.items():
        top = list(rank(z, *weights).head(3).index)
        results["top3_" + scenario] = "; ".join(top)
        stable = [name for name in stable if name in top]
    results["stable_in_all_four"] = "; ".join(stable) or "none"
    results["count_stable_in_all_four"] = len(stable)
    return results, base


if __name__ == "__main__":
    results, scores = analyse(cuisine_table(clean_data()))
    out = Path("outputs")
    out.mkdir(exist_ok=True)
    scores.to_csv(out / "part_c_scores.csv", index_label="cuisine", float_format="%.4f")
    report = "".join(f"{key} = {fmt(value)}\n" for key, value in results.items())
    (out / "part_c_results.txt").write_bytes(report.encode())
