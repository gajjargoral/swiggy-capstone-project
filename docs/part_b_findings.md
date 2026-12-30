# Part B — Findings: Restaurant Orders and Price Tiers

## 1. Cuisine Performance

North Indian has the highest total orders, with 97,609 orders. Biryani has the highest average monthly orders per restaurant, at 590.3534. These results differ because North Indian has a larger number of restaurant listings, while Biryani restaurants generate more orders on average per restaurant.

## 2. Price Tier Performance

The Mid price tier leads in average monthly orders, with 433.1409 orders per restaurant. The Budget tier averages 361.4941, Premium averages 325.3695, and Luxe averages 172.4222.

The best-performing cuisine-and-price cell is Biryani | Mid, with an average of 627.2469 orders per restaurant.

## 3. Hypothesis Test 1 — Premium vs Mid

- Null hypothesis (H0): The mean monthly orders for Premium restaurants are greater than or equal to those for Mid restaurants.
- Alternative hypothesis (H1): The mean monthly orders for Premium restaurants are lower than those for Mid restaurants.
- Significance level: alpha = 0.05.
- Premium mean: 325.3695.
- Mid mean: 433.1409.
- Test statistic: -6.6342.
- Degrees of freedom: 414.6393.
- One-tailed p-value: 0.0000.

Since the p-value is below 0.05, we reject H0. There is statistically significant evidence that Premium restaurants receive fewer monthly orders on average than Mid restaurants.

A Type I error would mean concluding that Premium restaurants receive fewer orders than Mid restaurants when, in reality, they do not.

## 4. Hypothesis Test 2 — Pizza vs Mughlai

- Null hypothesis (H0): Pizza restaurants have mean monthly orders greater than or equal to Mughlai restaurants.
- Alternative hypothesis (H1): Pizza restaurants have lower mean monthly orders than Mughlai restaurants.
- Significance level: alpha = 0.05.
- Pizza mean: 332.1134.
- Mughlai mean: 332.2267.
- Test statistic: -0.0053.
- Degrees of freedom: 159.8311.
- One-tailed p-value: 0.4979.

Since the p-value is greater than 0.05, we fail to reject H0. There is insufficient statistical evidence to conclude that Pizza restaurants receive fewer monthly orders than Mughlai restaurants.

Failing to reject H0 does not prove that Pizza performs at least as well as Mughlai, or that both cuisines are equally popular. A Type II error would mean failing to detect a genuine difference in which Pizza restaurants receive fewer orders on average than Mughlai restaurants.

## 5. Lurking Variable and Business Interpretation

Restaurant location and city-level customer demand could influence monthly orders across price tiers. Therefore, the observed relationship between price tier and order volume does not establish that price causes higher or lower demand. Other factors may explain the pattern.