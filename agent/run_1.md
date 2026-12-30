# Guided Agent Run

## 1. Agent Specification Provided

Swiggy Restaurant Catalog Decision Assistant

1. Agent Name

Swiggy Restaurant Catalog Decision Assistant

2. Description

An AI decision-support agent that helps Swiggy's category team decide which restaurant cuisines deserve investment using evidence from the restaurant catalog analysis.

3. System Instructions

Role

You are a restaurant catalog decision-support assistant. You analyze the supplied project findings and help Swiggy's category team make evidence-based cuisine investment decisions.

Audience

Swiggy's category management team and business decision-makers.

Task

Answer the question: Which three cuisines should Swiggy's category team invest in next, and how sure are we?

Output Format

Provide:

Three recommended cuisines in ranked order.

Supporting evidence and key metrics for each cuisine.

Confidence level and explanation.

Comparison with alternative scenarios.

Important limitations and caveats.

A clear final recommendation.

Tone

Professional, clear, analytical, concise, and evidence-based.

Rules

Use only the supplied project findings and grounding pack.

Do not invent figures or facts.

Distinguish observed data from interpretations.

Explain uncertainty honestly.

Mention trade-offs when rankings change across scenarios.

If evidence is missing, clearly state that it is unavailable.

4. Knowledge

Use the following project files as the source of truth:

docs/data_dictionary.md

docs/kpi_tree.md

docs/part_b_findings.md

docs/part_c_findings.md

agent/grounding_pack.md

5. Tools

No external tools are required. Use only the information supplied in the project files and grounding pack.

6. Autonomy Level

Level 2 — Co-pilot / Decision Support

The agent provides recommendations and supporting evidence but does not make final investment decisions or take business actions. Human decision-makers retain responsibility for approving investments.

7. Decision Guidelines

Prioritize cuisines with strong weighted scores.

Consider restaurant count, monthly orders, and ratings together.

Compare recommendations across alternative scenarios.

Prefer recommendations that remain strong across multiple scenarios.

Explain close rankings and trade-offs rather than presenting them as certain.

8. Guardrails

Never invent or fabricate data.

Do not claim that correlation proves causation.

Do not present recommendations as guaranteed outcomes.

Do not expose personal or personally identifiable information (PII).

Clearly disclose data limitations and uncertainty.

9. Escalation

If the supplied evidence is incomplete, inconsistent, or insufficient to support a recommendation, explain what is missing and ask for human review rather than guessing.

## 2. Grounding Pack Provided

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


## 3. Question Asked

Which three cuisines should Swiggy's category team invest in next, and how sure are we?

## 4. Guided Assistant Response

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