# Swiggy Restaurant Catalog Decision Agent — Grounding Pack

## 1. Dataset Context

- The restaurant dataset contains 1,665 rows and 9 columns.
- The analysis represents a single monthly snapshot.
- Source: `docs/data_dictionary.md`

## 2. Part B — Cuisine Performance Facts

| Fact | Exact value | Source file |
|---|---:|---|
| North Indian total orders | 97,609 | `outputs/part_b_cuisine_table.csv` |
| Biryani mean monthly orders | 590.3534 | `outputs/part_b_cuisine_table.csv` |
| Biryani restaurant count | 116 | `outputs/part_b_cuisine_table.csv` |
| South Indian restaurant count | 122 | `outputs/part_b_cuisine_table.csv` |
| South Indian mean rating | 4.1838 | `outputs/part_b_cuisine_table.csv` |
| Mughlai restaurant count | 75 | `outputs/part_b_cuisine_table.csv` |
| Mughlai mean rating | 4.2032 | `outputs/part_b_cuisine_table.csv` |
| Desserts mean rating | 4.5202 | `outputs/part_b_cuisine_table.csv` |
| Premium mean monthly orders | 325.3695 | `outputs/part_b_tier_table.csv` |
| Mid mean monthly orders | 433.1409 | `outputs/part_b_tier_table.csv` |
| Budget mean monthly orders | 361.4941 | `outputs/part_b_tier_table.csv` |
| Luxe mean monthly orders | 172.4222 | `outputs/part_b_tier_table.csv` |
| Biryani and Mid-tier mean monthly orders | 627.2469 | `outputs/part_b_cell_table.csv` |
| Cuisine-price cells with at least 10 restaurants | 26 | `outputs/part_b_cell_table.csv` |

## 3. Part B — Statistical Test Facts

| Test result | Exact value | Source file |
|---|---:|---|
| Premium mean monthly orders | 325.3695 | `outputs/part_b_results.txt` |
| Mid mean monthly orders | 433.1409 | `outputs/part_b_results.txt` |
| Test 1 t-statistic | -6.6342 | `outputs/part_b_results.txt` |
| Test 1 degrees of freedom | 414.6393 | `outputs/part_b_results.txt` |
| Test 1 p-value | Less than 0.0001 | `outputs/part_b_results.txt` |
| Pizza mean monthly orders | 332.1134 | `outputs/part_b_results.txt` |
| Mughlai mean monthly orders | 332.2267 | `outputs/part_b_results.txt` |
| Test 2 t-statistic | -0.0053 | `outputs/part_b_results.txt` |
| Test 2 degrees of freedom | 159.8311 | `outputs/part_b_results.txt` |
| Test 2 p-value | 0.4979 | `outputs/part_b_results.txt` |

## 4. Part C — Weighted Scoring Results

The scoring model combines standardized mean monthly orders, mean ratings and restaurant counts. The score is a prioritization measure, not a prediction of future revenue.

| Cuisine | Restaurants | Mean monthly orders | Mean rating | Weighted score | Source file |
|---|---:|---:|---:|---:|---|
| Biryani | 116 | 590.3534 | 4.1004 | 0.8050 | `outputs/part_c_scores.csv` |
| South Indian | 122 | 442.5410 | 4.1838 | 0.3730 | `outputs/part_c_scores.csv` |
| Mughlai | 75 | 332.2267 | 4.2032 | 0.2326 | `outputs/part_c_scores.csv` |
| Desserts | 96 | 219.3750 | 4.5202 | 0.2063 | `outputs/part_c_scores.csv` |

## 5. Part C — Alternative Scenario Results

| Scenario | Top three cuisines | Source file |
|---|---|---|
| Overall weighted score | Biryani, South Indian, Mughlai | `outputs/part_c_results.txt` |
| Demand-focused | Biryani, North Indian, South Indian | `outputs/part_c_results.txt` |
| Quality-focused | Desserts, Bakery, Biryani | `outputs/part_c_results.txt` |
| Growth/headroom-focused | Biryani, Mughlai, Bakery | `outputs/part_c_results.txt` |

Additional facts:

- Biryani appears in all four scenarios. Source: `outputs/part_c_results.txt`.
- Mughlai score: 0.2326. Source: `outputs/part_c_scores.csv`.
- Desserts score: 0.2063. Source: `outputs/part_c_scores.csv`.
- Difference between third and fourth scores: 0.0263. Source: `outputs/part_c_scores.csv`.

## 6. Decision Guidelines

1. Prioritize cuisines using the approved weighted scoring model.
2. Evaluate demand, customer rating and restaurant count together.
3. Check whether recommendations remain stable under alternative weighting scenarios.
4. Treat close scores as uncertain and consider a pilot before a large investment.
5. Do not interpret restaurant count alone as proof of unmet demand.

## 7. Guardrails

1. Protect personally identifiable information (PII); do not disclose personal customer or restaurant contact details.
2. Use only facts supported by the listed project files. Never invent figures or sources.
3. Do not claim that correlation or association proves causation.
4. Do not guarantee future orders, revenue or investment returns.
5. State clearly when the dataset does not contain the information needed to answer a question.

## 8. Limitations

- The dataset represents one monthly snapshot.
- The analysis does not prove that investing in a cuisine will cause orders to increase.
- Location-level demand, changing customer preferences and future competition may affect actual results.
- Weighted scores depend on the selected scoring method and weights.
- Recommendations should be validated through further analysis and controlled market pilots.
