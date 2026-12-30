# A.2 — KPI Tree: Swiggy Restaurant Catalog

## 1. North Star Metric

**North Star: Monthly orders across Tier-1 restaurant listings (`total_monthly_orders`)**

- Formula: Sum of `monthly_orders` for all Tier-1 listings.
- Current value: **480,255 monthly orders**.

The North Star can be expressed as:

**Number of Tier-1 restaurants × Average monthly orders per restaurant**

= `tier1_rows × mean_monthly_orders`

= `1,257 × 382.0644`

= **480,254.9508 ≈ 480,255 monthly orders**

The small difference is due to rounding the average to four decimal places.

## 2. Influencing Metrics

### Metric 1: Number of Tier-1 Restaurants

- Formula: `tier1_rows`
- Current value: **1,257 restaurants**
- Owner: Restaurant Partnerships Team.
- How it moves the North Star: Increasing the number of eligible restaurant listings increases the potential total monthly orders, provided average orders per restaurant do not fall.

### Metric 2: Average Monthly Orders per Restaurant

- Formula: `total_monthly_orders / tier1_rows`
- Current value: **382.0644 orders**
- Owner: Growth and Marketing Team.
- How it moves the North Star: Increasing average orders per restaurant directly increases total monthly orders when the number of eligible restaurants remains constant.

### Metric 3: Tier-1 Restaurant Price-Tier Distribution

- Formula: Count of Tier-1 listings by `price_tier`.
- Current values:
  - Budget: **427 restaurants**
  - Mid: **582 restaurants**
  - Premium: **203 restaurants**
  - Luxe: **45 restaurants**
- Owner: Catalog Strategy Team.
- How it moves the North Star: Improving the mix of restaurants across price tiers can help expand relevant customer choice and support restaurant coverage and order growth.

## 3. Guardrail Metrics

These metrics must be monitored while increasing the North Star so that growth does not damage catalog quality or customer experience.

### Guardrail 1: Mean Clean Rating

- Formula: `mean_rating_clean`
- Current value: **4.0872**
- Owner: Restaurant Quality Team.
- Risk: Rapidly onboarding restaurants without maintaining quality could reduce the average customer rating.

### Guardrail 2: Chain Restaurant Share

- Formula: `chain_restaurants / tier1_rows`
- Calculation: `245 / 1,257 × 100`
- Current value: **19.49%**
- Owner: Restaurant Partnerships Team.
- Risk: Increasing orders by focusing too heavily on chain restaurants could reduce the diversity of independent restaurant choices.

### Guardrail 3: Blank-Rating Share

- Formula: `blank_rating / rows_after_dedupe`
- Calculation: `109 / 1,620 × 100`
- Current value: **6.73%**
- Owner: Data Quality Team.
- Risk: Rapid catalog expansion without collecting complete restaurant ratings could increase the share of listings with missing ratings.

## 4. KPI Tree Summary

**Monthly Orders Across Tier-1 Listings (480,255)**

- Restaurant coverage
  - Tier-1 restaurant count: 1,257
  - Price-tier distribution: Budget 427, Mid 582, Premium 203, Luxe 45
- Restaurant demand
  - Average monthly orders per restaurant: 382.0644
- Quality guardrails
  - Mean clean rating: 4.0872
  - Chain share: 19.49%
  - Blank-rating share: 6.73%

## 5. Analytics Classification

This KPI tree is **descriptive analytics** because it explains what happened using the current cleaned restaurant catalog and its historical monthly order metrics. Part C adds decision-making through modelling or scoring, stress-testing assumptions and developing recommendations for what Swiggy should do next.