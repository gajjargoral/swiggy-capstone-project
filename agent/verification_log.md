



## 1. Purpose

This log records baseline and guided testing of the Swiggy Restaurant Catalog Decision Assistant.

## 2. Baseline Run

**User message:**

Which three cuisines should Swiggy's category team invest in next, and how sure are we?
**Agent reply (verbatim):**

Based on the Part C weighted scoring analysis, Swiggy should prioritize Biryani, South Indian, and Mughlai cuisines.

### Top 3 cuisines to prioritize

| Cuisine | Restaurants | Mean monthly orders | Mean rating | Score |
|---|---:|---:|---:|---:|
| Biryani | 116 | 590.35 | 4.10 | 0.8050 |
| South Indian | 122 | 442.54 | 4.18 | 0.3730 |
| Mughlai | 75 | 332.23 | 4.20 | 0.2326 |

### Why these three?

1. Biryani – Highest priority
- Highest mean monthly orders per restaurant (590.35).
- Strong customer rating of 4.10.
- Highest overall weighted score (0.8050).
- Shows the strongest demand opportunity.

2. South Indian – Second priority
- Good average monthly orders (442.54).
- Strong customer rating of 4.18.
- Offers a balance between customer demand and restaurant performance.

3. Mughlai – Third priority
- Highest customer rating among the three (4.20).
- Only 75 restaurants, suggesting a relatively smaller restaurant base.
- Offers an opportunity to expand a well-rated cuisine.

### Final recommendation for the project

Swiggy should prioritize Biryani, South Indian, and Mughlai cuisines based on the weighted scoring analysis. Biryani ranks first due to its highest average monthly orders per restaurant and strong customer ratings. South Indian ranks second, demonstrating a good balance between demand and customer satisfaction. Mughlai ranks third, supported by the highest customer rating among the three and a comparatively smaller restaurant base, indicating potential expansion opportunities.

Therefore, these three cuisines offer a combination of strong demand, customer satisfaction, and growth potential, making them suitable priorities for Swiggy's strategic investment.

**Conclusion:** Biryani is the strongest priority, followed by South Indian and Mughlai, according to the Part C scoring model.

## 3. Guided Run

**User message:**

Which three cuisines should Swiggy's category team invest in next, and how sure are we?

**Agent reply (verbatim):**

Swiggy Restaurant Catalog Decision — Investment Recommendation
1. Recommended top three cuisines
Based on the approved overall weighted scoring model, Swiggy should prioritize:
1. Biryani
2. South Indian
3. Mughlai
These cuisines achieve the three highest weighted scores in Part C.
2. Evidence and supporting numbers
Cuisine	Restaurants	Mean monthly orders	Mean rating	Weighted score
Biryani	116	590.3534	4.1004	0.8050
South Indian	122	442.5410	4.1838	0.3730
Mughlai	75	332.2267	4.2032	0.2326
Desserts	96	219.3750	4.5202	0.2063
Supporting evidence:
- Biryani: Highest weighted score, strongest mean monthly orders among the four compared cuisines, and 116 restaurants.
- South Indian: Second-highest weighted score, 122 restaurants and a strong mean rating of 4.1838.
- Mughlai: Third-highest weighted score, with a mean rating of 4.2032 and 75 restaurants.
Source: outputs/part_c_scores.csv
3. Confidence level and stability across alternative scoring scenarios
Scenario	Top three cuisines
Overall weighted score	Biryani, South Indian, Mughlai
Demand-focused	Biryani, North Indian, South Indian
Quality-focused	Desserts, Bakery, Biryani
Growth/headroom-focused	Biryani, Mughlai, Bakery
Confidence assessment:
- Biryani — High confidence: Appears in all four scenarios.
- South Indian — Moderate confidence: Appears in the overall and demand-focused scenarios.
- Mughlai — Moderate confidence: Appears in the overall and growth/headroom-focused scenarios.
The difference between Mughlai (0.2326) and Desserts (0.2063) is only 0.0263. Therefore, the third-place recommendation is less stable than the first-place recommendation.

These confidence levels describe stability across scoring scenarios, not statistical probabilities of investment success.

Source: outputs/part_c_results.txt and outputs/part_c_scores.csv
4. Important limitations and risks
1. The dataset contains 1,665 restaurant records and represents a single monthly snapshot.
2. Weighted scores depend on the selected scoring method and weights.
3. Restaurant counts alone do not establish unmet demand.
4. The analysis does not prove that investing in a cuisine will increase orders or revenue.
5. Location-level demand, changing customer preferences and future competition are not captured.
6. Mughlai and Desserts have relatively close weighted scores, making the third recommendation less certain.
Further validation through location-level analysis and controlled market pilots is recommended.
5. Final business recommendation
Swiggy should prioritize Biryani and South Indian as its stronger investment candidates, while treating Mughlai as a provisional third priority.

Recommended actions:
- Biryani: Prioritize for the next investment cycle because it consistently ranks strongly across all four scoring scenarios.
- South Indian: Prioritize alongside Biryani, particularly under the overall and demand-focused models.
- Mughlai: Run a controlled pilot before committing substantial investment. Compare its performance against Desserts, which performs better under quality-focused scoring.
Final recommendation
 Biryani, South Indian and Mughlai, with the strongest confidence in Biryani and greater uncertainty around the third position.

Decision authority: This is a Level 2 decision-support recommendation. The category team must review and approve actual investments.

## 4. Claim Verification

| No. | Agent claim | Verified project source | Result |
|---|---|---|---|
| 1 | Biryani mean orders = 590.3534 | `outputs/part_b_cuisine_table.csv` | Supported |
| 2 | Biryani score = 0.8050 | `outputs/part_c_scores.csv` | Supported |
| 3 | South Indian mean rating = 4.1838 | `outputs/part_b_cuisine_table.csv` | Supported |
| 4 | Mughlai has 75 restaurants | `outputs/part_b_cuisine_table.csv` | Supported |
| 5 | Mughlai mean rating = 4.2032 | `outputs/part_b_cuisine_table.csv` | Supported |

## 5. Defects and Issues

1. **Baseline defect — Unsupported expansion inference:** The baseline response suggested that Mughlai's smaller restaurant base indicated an opportunity to expand. However, the analysis does not establish unmet demand from restaurant counts alone.

2. **Baseline defect — Unsupported growth claim:** The baseline described the recommended cuisines as having growth potential. The available dataset is a single monthly snapshot and does not directly measure future growth.

3. **Guided response verification:** The guided response addressed these limitations by stating that restaurant counts alone do not establish unmet demand and that the analysis does not prove investment will increase orders or revenue. No additional numerical or factual defect was identified in the claims checked.

**Improvement required:** The agent should distinguish measured results from business assumptions and clearly identify where further validation is needed.

## 6. Baseline vs Guided Comparison

The baseline response recommended Biryani, South Indian, and Mughlai but provided limited explanation of confidence and scenario stability. The guided response gave more detailed supporting metrics, compared four alternative scoring scenarios, and explained the uncertainty around the third recommendation. Overall, the guided response was more structured, evidence-based, and transparent about limitations, while both responses reached the same top-three recommendation.
