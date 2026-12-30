# A.3 — Data Dictionary

**Source table:** `restaurants_raw.csv`  
**Dataset size:** 1,665 raw rows and 9 columns. After exact-duplicate removal, 1,620 rows remain.

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| `restaurants_raw.csv` | `restaurant_id` | Unique identifier assigned to a restaurant listing. | Listing ID; identifier, not a measure. | Catalog Data Operations | The raw file contains 45 exact duplicate rows; duplicate records can cause a listing to be counted more than once if deduplication is skipped. |
| `restaurants_raw.csv` | `restaurant_name` | Display name of the restaurant listing. | Text. | Restaurant Partnerships | Names may be inconsistent or shared by different branches, so name-only matching can merge distinct listings or treat the same listing as different records. |
| `restaurants_raw.csv` | `city` | City in which the restaurant listing operates. | City name; standardised to 12 canonical city values. | City Operations / Catalog Data Operations | 24 distinct city spellings were present before standardisation; inconsistent forms can split one city into multiple groups. |
| `restaurants_raw.csv` | `cuisine` | Main cuisine category associated with the restaurant. | Cuisine label; standardised to 12 canonical cuisine values. | Catalog Taxonomy Team | 21 distinct cuisine spellings were present before standardisation; spelling, spacing and hyphen variations can fragment cuisine-level analysis. |
| `restaurants_raw.csv` | `price_for_two` | Typical amount a customer pays for two people. | Indian rupees (INR); valid values are 0–3,000 for this exercise. | Pricing / Merchant Operations | 13 impossible values above INR 3,000 were found and replaced using the median of valid values; uncorrected values would distort price tiers and averages. |
| `restaurants_raw.csv` | `rating` | Average customer rating for the restaurant. | Numeric score from 0 to 5; blanks are allowed before cleaning. | Customer Experience / Restaurant Quality | 109 blank ratings and 14 impossible ratings above 5 were found after deduplication; blanks were filled with the observed mean after impossible values were corrected. |
| `restaurants_raw.csv` | `rating_count` | Number of customer ratings contributing to the average rating. | Non-negative count of ratings. | Customer Experience / Data Analytics | A rating based on very few reviews may be unstable and should not be treated as equally reliable as a rating supported by many reviews. |
| `restaurants_raw.csv` | `monthly_orders` | Number of orders received by the restaurant in one month. | Non-negative order count per month. | Growth / Merchant Success | 13 negative order counts were found after deduplication and replaced using the median of valid values; leaving them untreated would understate order volume. |
| `restaurants_raw.csv` | `is_chain` | Indicates whether the restaurant belongs to a chain. | Canonical values: `Yes` or `No`. | Chain Partnerships / Catalog Data Operations | 89 de-duplicated rows had values other than exactly `Yes` or `No`; inconsistent labels must be standardised before chain counts and shares are calculated. |

## Cleaning and Scope Notes

- Exact duplicate rows were removed, keeping the first occurrence; this prevents duplicated listings from inflating counts and order totals.
- City and cuisine labels were standardised before grouping so that spelling variants are treated as the same category.
- Impossible prices, ratings and monthly order values were replaced using the median of valid values calculated before replacement.
- Blank ratings were filled using the mean of non-blank ratings after impossible ratings were corrected.
- The analysis was restricted to the eight Tier-1 cities specified in the project brief.