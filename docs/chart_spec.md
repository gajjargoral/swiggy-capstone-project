# Swiggy Restaurant Catalog Decision — Chart Specifications

## Chart 1: Cuisine Weighted Score Comparison

**Business question:** Which cuisines have the highest overall weighted scores?

**Chart type:** Vertical bar chart.

**Chart rule:** Rank cuisines by weighted score in descending order.

**Axes:**
- X-axis: Cuisine category.
- Y-axis: Weighted score (dimensionless).

**Baseline zero rationale:** Start the Y-axis at zero to avoid exaggerating differences between cuisine scores.

**Color use:** Use color-blind-friendly category hues. Use saturation to represent score magnitude. Avoid rainbow colors.

**Values from output file: `outputs/part_c_scores.csv`**

| Cuisine | Weighted score |
|---|---:|
| Biryani | 0.8050 |
| South Indian | 0.3730 |
| Mughlai | 0.2326 |
| Desserts | 0.2063 |

## Chart 2: Mean Monthly Orders by Cuisine

**Business question:** Which cuisines show the strongest average monthly order demand?

**Chart type:** Vertical bar chart.

**Chart rule:** Compare mean monthly orders across the selected cuisines, in descending order.

**Axes:**
- X-axis: Cuisine category.
- Y-axis: Mean monthly orders (orders per restaurant per month).

**Baseline zero rationale:** Start the Y-axis at zero because bar lengths should represent the full magnitude of the order differences.

**Color use:** Use color-blind-friendly category hues and increasing saturation for higher order values. Avoid rainbow colors.

**Values from output file: `outputs/part_c_scores.csv`**

| Cuisine | Mean monthly orders |
|---|---:|
| Biryani | 590.3534 |
| South Indian | 442.5410 |
| Mughlai | 332.2267 |
| Desserts | 219.3750 |

## Chart 3: Mean Customer Rating by Cuisine

**Business question:** Which cuisines have the highest average customer ratings?

**Chart type:** Vertical bar chart.

**Chart rule:** Compare mean ratings across the selected cuisines, in descending order.

**Axes:**
- X-axis: Cuisine category.
- Y-axis: Mean customer rating (rating points).

**Baseline zero rationale:** Start the Y-axis at zero to maintain a consistent and honest bar-length comparison, while noting that the rating scale is limited to 5.

**Color use:** Use a color-blind-friendly palette. Use saturation to indicate higher ratings and avoid rainbow colors.

**Values from output file: `outputs/part_c_scores.csv`**

| Cuisine | Mean rating |
|---|---:|
| Desserts | 4.5202 |
| Mughlai | 4.2032 |
| South Indian | 4.1838 |
| Biryani | 4.1004 |

## Visual Design and Accuracy Rules

- **Colour palette:** Use the Okabe-Ito colour-blind-friendly palette for distinguishing cuisine categories. Use a consistent, sequential saturation scale within each chart to show increasing values. Avoid rainbow colour scales.
- **Lie factor:** Keep the visual representation proportional to the underlying data. For bar charts, start the value axis at zero and ensure bar lengths accurately reflect the numerical differences. Avoid unnecessary 3D effects, distorted scales or visual exaggeration. The lie factor should remain close to 1, meaning the visual effect should match the actual data effect.

### Dashboard Layout and Interpretation

Place the weighted score comparison (Chart 1) at the top as the main decision chart. **Chart 1 acts as the interactive cuisine filter:** selecting a cuisine filters the mean monthly orders and mean customer rating charts. Place Charts 2 and 3 below it, side by side.

The dashboard helps Swiggy's category team understand overall investment ranking, order demand and customer satisfaction together. Readers should note that a high rating or weighted score does not prove that future investment will cause higher orders or revenue.