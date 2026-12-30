import sys
sys.path.insert(0, ".")

from pathlib import Path

import pandas as pd

from helpers import fmt, welch_test
from part_a import clean_data


def cuisine_table(df):
    """Retain full precision here so Part C never reads rounded means."""
    groups = df.groupby("cuisine")
    orders = groups["monthly_orders"]
    return pd.DataFrame({
        "restaurants": orders.count(),
        "total_orders": orders.sum(),
        "mean_orders": orders.mean(),
        "mean_rating": groups["rating"].mean(),
    }).sort_values(by="total_orders", ascending=False)


def analyse(df):
    cuisines = cuisine_table(df)
    by_mean = cuisines.sort_values(by="mean_orders", ascending=False)
    orders = df.groupby("price_tier")["monthly_orders"]
    tiers = pd.DataFrame({
        "restaurants": orders.count(),
        "total_orders": orders.sum(),
        "mean_orders": orders.mean(),
    }).sort_values(by="mean_orders", ascending=False)

    df = df.copy()
    df["cell"] = df["cuisine"] + " | " + df["price_tier"]
    orders = df.groupby("cell")["monthly_orders"]
    cells = pd.DataFrame({"restaurants": orders.count(), "mean_orders": orders.mean()})
    cells = cells[cells["restaurants"] >= 10].sort_values(by="mean_orders", ascending=False)

    results = {
        "top_cuisine_by_total_orders": cuisines.index[0],
        "top_cuisine_total_orders": int(cuisines["total_orders"].iloc[0]),
        "top_cuisine_by_mean_orders": by_mean.index[0],
        "top_cuisine_mean_orders": by_mean["mean_orders"].iloc[0],
        "top_price_tier_by_mean_orders": tiers.index[0],
    }
    for tier in ("Budget", "Mid", "Premium", "Luxe"):
        results["mean_orders_" + tier] = tiers.loc[tier, "mean_orders"]
    results["cells_with_10_or_more"] = len(cells)
    results["best_cell"] = cells.index[0]
    results["best_cell_mean_orders"] = cells["mean_orders"].iloc[0]

    # The helper tests whether the first group's mean is lower.
    tests = [("price_tier", "Premium", "Mid"), ("cuisine", "Pizza", "Mughlai")]
    for number, (column, first, second) in enumerate(tests, start=1):
        a = df.loc[df[column] == first, "monthly_orders"]
        b = df.loc[df[column] == second, "monthly_orders"]
        values = welch_test(a, b)
        prefix = f"test{number}_"
        for key, value in zip(("mean_a", "mean_b", "t", "df", "p_one_tail"), values):
            results[prefix + key] = value
        results[prefix + "reject_h0"] = values[-1] < 0.05
    return results, cuisines, tiers, cells


if __name__ == "__main__":
    results, cuisines, tiers, cells = analyse(clean_data())
    out = Path("outputs")
    out.mkdir(exist_ok=True)
    for label, index, table in [("cuisine", "cuisine", cuisines),
                                ("tier", "price_tier", tiers), ("cell", "cell", cells)]:
        table.to_csv(out / f"part_b_{label}_table.csv", index_label=index, float_format="%.4f")
    report = "".join(f"{key} = {fmt(value)}\n" for key, value in results.items())
    (out / "part_b_results.txt").write_bytes(report.encode())
