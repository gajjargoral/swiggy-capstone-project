
# Swiggy Restaurant Catalog Decision Pack
Swiggy Restaurant Catalog Decision Pack – Data Analytics Capstone

## Project Overview
This project analyses restaurant catalog data to understand cuisine performance, price tier performance, and differences in monthly restaurant orders. It supports evidence-based cuisine investment decisions.

## Project Structure
- `code/` – Python scripts for Parts A, B, and C.
- `docs/` – KPI tree, data dictionary, findings, chart specifications, and executive memo.
- `outputs/` – Generated analysis results and summary tables.
- `agent/` – Agent specification, grounding pack, baseline run, guided run, and verification log.
- `generate_data.py` – Dataset generation script.
- `helpers.py` – Reusable analysis functions.
- `requirements.txt` – Required Python packages.

## Technologies Used
- Python
- Pandas
- NumPy
- SciPy

## How to Run
Run the following commands from the main project folder, in this order:

```bash
python3 -m pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

## Dataset Fingerprint
See `outputs/fingerprint.txt` for the dataset fingerprint and reproducibility details.
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700


## AI Assistance
AI tools were used to support the development and documentation of the project. The analysis, outputs, and recommendations were reviewed against the project evidence.

## Part B Outputs
- Cuisine performance table.
- Price tier performance table.
- Cuisine and price tier comparison table.
- Hypothesis testing results.
- Written findings and business interpretation.
## Data Cleaning Rules and Calculation Order

The following cleaning rules were applied consistently:

1. **Duplicate records:** Exact duplicate rows were removed to avoid counting the same restaurant listing more than once.
2. **City standardisation:** Alternative spellings and names of cities were mapped to their canonical city names.
3. **Cuisine standardisation:** Differences in cuisine spelling, capitalisation, and formatting were standardised into canonical cuisine categories.
4. **Chain labels:** Chain labels were standardised into consistent Yes/No values, with noncanonical labels treated as No.
5. **Invalid ratings:** Ratings outside the valid 0–5 range were treated as invalid and replaced using the median of valid ratings.
6. **Invalid prices:** Impossible price-for-two values above ₹3,000 were replaced using the median of valid prices.
7. **Invalid orders:** Negative monthly order values were treated as invalid and replaced using the median of valid order values.
8. **Missing ratings:** Blank ratings were filled using the mean rating after impossible ratings had been corrected.
9. **City scope:** Analysis was restricted to Tier-1 cities as defined in the project cleaning logic.
10. **Price tiers:** Restaurants were grouped into Budget, Mid, Premium, and Luxe tiers using the thresholds defined in the analysis code.

**Median and mean calculation order:** The medians for valid ratings, prices, and monthly orders were calculated before replacing impossible values. These medians were then used to replace invalid values. After impossible ratings were corrected, the mean rating was used to fill blank ratings.

