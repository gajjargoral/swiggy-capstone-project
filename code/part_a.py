import sys
sys.path.insert(0, ".")

from pathlib import Path

from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


def analyse(raw):
    """Return cleaned listings, ordered results and the dictionary audit."""
    raw_rows = len(raw)
    duplicate_rows = int(raw.duplicated().sum())
    df = drop_exact_duplicates(raw).copy()
    rows_after_dedupe = len(df)

    # Count defects before replacement
    blank_rating = int(df["rating"].isna().sum())
    impossible_rating = int((df["rating"] > 5).sum())
    impossible_price = int((df["price_for_two"] > 3000).sum())
    negative_orders = int((df["monthly_orders"] < 0).sum())

    distinct_city_before = count_distinct(df["city"])
    distinct_cuisine_before = count_distinct(df["cuisine"])

    invalid_chain = int(((df["is_chain"] != "Yes") & (df["is_chain"] != "No")).sum())

    # Standardise city names
    def clean_city(value):
        value = str(value).strip().lower()
        synonyms = {
            "bangalore": "Bengaluru",
            "new delhi": "Delhi",
            "bombay": "Mumbai",
            "calcutta": "Kolkata",
            "madras": "Chennai"
        }
        return synonyms.get(value, value.title())

    df["city"] = df["city"].map(clean_city)

    # Standardise cuisine names
    def clean_cuisine(value):
        value = str(value).strip().lower().replace("-", " ")
        value = value.replace("fastfood", "fast food")
        return value.title()

    df["cuisine"] = df["cuisine"].map(clean_cuisine)

    # Standardise chain values
    def clean_chain(value):
        value = str(value).strip().lower()
        return 1 if value in ["yes", "y"] else 0

    df["is_chain"] = df["is_chain"].map(clean_chain)

    distinct_city_after = count_distinct(df["city"])
    distinct_cuisine_after = count_distinct(df["cuisine"])

    # Calculate all three medians before replacing any numeric values.
    median_valid_rating = df.loc[df["rating"] <= 5, "rating"].median()
    median_valid_price = df.loc[df["price_for_two"] <= 3000, "price_for_two"].median()
    median_valid_orders = df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median()
    df.loc[df["rating"] > 5, "rating"] = median_valid_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = median_valid_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = median_valid_orders

    # Fill blank ratings using the observed mean after correcting impossible ratings
    mean_rating_observed = df["rating"].mean()
    df["rating"] = df["rating"].fillna(mean_rating_observed)

    # Separate Tier-1 and Tier-2 cities
    tier1_cities = [
        "Mumbai", "Delhi", "Bengaluru", "Hyderabad",
        "Chennai", "Kolkata", "Pune", "Ahmedabad"
    ]

    tier1 = df[df["city"].isin(tier1_cities)].copy()
    tier1_rows = len(tier1)
    tier2_rows_excluded = len(df) - tier1_rows

    # Create price tiers
    def assign_price_tier(price):
        if price < 300:
            return "Budget"
        elif price < 600:
            return "Mid"
        elif price < 1000:
            return "Premium"
        else:
            return "Luxe"

    tier1["price_tier"] = tier1["price_for_two"].map(assign_price_tier)

    # Calculate final KPIs
    results = {
        "raw_rows": raw_rows,
        "duplicate_rows": duplicate_rows,
        "rows_after_dedupe": rows_after_dedupe,
        "blank_rating": blank_rating,
        "impossible_rating": impossible_rating,
        "impossible_price": impossible_price,
        "negative_orders": negative_orders,
        "distinct_city_spellings_before": distinct_city_before,
        "distinct_cuisine_spellings_before": distinct_cuisine_before,
        "distinct_city_after": distinct_city_after,
        "distinct_cuisine_after": distinct_cuisine_after,
        "median_valid_rating": median_valid_rating,
        "median_valid_price": median_valid_price,
        "median_valid_orders": median_valid_orders,
        "mean_rating_observed": mean_rating_observed,
        "tier1_rows": tier1_rows,
        "tier2_rows_excluded": tier2_rows_excluded,
        "chain_restaurants": int(tier1["is_chain"].sum()),
        "tier_Budget": int((tier1["price_tier"] == "Budget").sum()),
        "tier_Mid": int((tier1["price_tier"] == "Mid").sum()),
        "tier_Premium": int((tier1["price_tier"] == "Premium").sum()),
        "tier_Luxe": int((tier1["price_tier"] == "Luxe").sum()),
        "total_monthly_orders": int(tier1["monthly_orders"].sum()),
        "mean_monthly_orders": tier1["monthly_orders"].mean(),
        "mean_rating_clean": tier1["rating"].mean()
    }

    return tier1, results, invalid_chain


def clean_data():
    """Rebuild the Tier-1 rows without printing or writing any files."""
    return analyse(load_csv("data/restaurants_raw.csv"))[0]


if __name__ == "__main__":
    raw = load_csv("data/restaurants_raw.csv")
    fingerprint = (
        f"restaurants_raw.csv rows = {len(raw)}\n"
        f"sum of monthly_orders = {int(raw['monthly_orders'].sum())}\n"
        f"sum of price_for_two = {int(raw['price_for_two'].sum())}\n"
    )
    _, results, invalid_chain = analyse(raw)
    out = Path("outputs")
    out.mkdir(exist_ok=True)
    print(fingerprint, end="")
    (out / "fingerprint.txt").write_bytes(fingerprint.encode())
    report = "".join(f"{key} = {fmt(value)}\n" for key, value in results.items())
    (out / "part_a_results.txt").write_bytes(report.encode())
    print("Noncanonical chain labels for the data dictionary:", invalid_chain)
