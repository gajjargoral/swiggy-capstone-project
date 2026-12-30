# Part C — Scoring and Decision Findings

## 1. Top Three Cuisine Picks

The scoring model uses standardized mean orders, mean rating and restaurant count, with weights of 50%, 30% and -20%, respectively.

The three highest-scoring cuisines are:

| Rank | Cuisine | Mean Orders | Mean Rating | Restaurants | Score |
|---|---|---:|---:|---:|---:|
| 1 | Biryani | 590.3534 | 4.1004 | 116 | 0.8050 |
| 2 | South Indian | 442.5410 | 4.1838 | 122 | 0.3730 |
| 3 | Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 |

Biryani ranks first because of its strong average order demand combined with a relatively moderate number of restaurants.

South Indian ranks second, supported by a strong mean rating and demand.

Mughlai ranks third, with the highest mean rating among the three selected cuisines and a comparatively smaller restaurant count.

## 2. Sensitivity Analysis and Stability

The model was tested using three alternative weighting approaches:

| Weighting approach | Top Three Cuisines |
|---|---|
| Demand | Biryani; North Indian; South Indian |
| Quality | Desserts; Bakery; Biryani |
| Headroom | Biryani; Mughlai; Bakery |

Biryani is the only cuisine that remains in the top three across the base model and all three alternative weighting approaches.

South Indian and Mughlai do not remain in the top three under every alternative weighting method.

Therefore, Biryani is the most stable recommendation. South Indian and Mughlai should be treated as conditional opportunities because their rankings depend more heavily on the selected business priorities.

## 3. Gap Between Third and Fourth Rankings

Mughlai ranks third with a score of 0.2326, while Desserts ranks fourth with a score of 0.2063.

The difference is:

0.2326 - 0.2063 = 0.0263

The relatively small gap indicates that the third-place recommendation is not substantially separated from the next alternative. Decision-makers should therefore consider Desserts as a potential alternative when quality is a higher priority.

## 4. Limitations and Caveats

The analysis identifies associations between cuisine characteristics and average orders. It does not establish that cuisine type, ratings or restaurant count cause higher demand.

Other factors, such as location, pricing, competition and customer preferences, may influence order performance. The actual cause of observed differences is unknown.

Another limitation is that the dataset represents a single monthly snapshot of restaurant listings. It may not capture seasonal demand, changes over time or longer-term market trends.

The recommendations should therefore be treated as evidence-based opportunities for further investigation rather than guaranteed business outcomes.