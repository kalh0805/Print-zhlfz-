
# Data Sources

This folder contains data used for the London Airbnb spatial analysis.

## Required datasets

1. London Airbnb Listings (17 September 2026)
   - Source: https://insideairbnb.com/get-the-data/
   - File: 20260917-London-listings.csv.gz

2. London Borough Boundaries
   - Source: https://insideairbnb.com/get-the-data/
   - File: neighbourhoods.geojson

3. London Housing Stock by Borough
   - Source: https://data.london.gov.uk/
   - File: net-additional-dwellings-total-stock-borough.xlsx

## Required datasets for Q3

Place the following original files in the notebook's working directory:

| File | Purpose |
|---|---|
| `20260917-London-listings.csv` | Identify entire-home listings, host portfolio sizes, boroughs, availability and estimated occupancy. |
| `20260917-London-reviews.csv` | Identify listings with at least one recorded review since 1 January 2026 for activity-based data cleaning. |
| `Tables_1-9_2026-27.ods` | Obtain borough-level annual Band D Council Tax charges from worksheet `Table_9`. |
| `2026_Local_Authority_Drop_Down.xlsx` | Obtain existing second-home premium information from worksheet `Second Homes Data`. |

Sources and processing details are documented in the Q3 data sources section below.

The notebook generates the processed CSV files and figures. These outputs are not required as inputs.

## Notes
Large raw data files are stored locally and are not committed to GitHub.

## Q1: Entire-home Airbnb listings per 1,000 dwellings

This analysis uses the following local input files:

### Airbnb listings
- File: `20260917-London-listings.csv`
- Compressed version: `20260917-London-listings.csv.gz`
- Source: Inside Airbnb — https://insideairbnb.com/get-the-data/
- Only listings with `room_type` equal to `Entire home/apt` are included.
- The dataset contains 61,074 entire-home listings across London's 32 boroughs and the City of London.

### Administrative boundaries
- File: `London_Borough_Excluding_MHW/London_Borough_Excluding_MHW.shp`
- The accompanying `.dbf`, `.shx` and `.prj` files must remain in the same folder.
- This analysis uses the Shapefile rather than `neighbourhoods.geojson`.
- Airbnb listings are counted by borough name using `neighbourhood_cleansed` and `NAME`.

### Dwelling stock
- File: `LiveTable125.ods`
- Source: UK Government dwelling stock statistics, Live Table 125.
- Worksheet: `LT_125_unrounded`
- Selected columns: `New ONS code`, `Area`, `2025 [p]`.
- The denominator is provisional dwelling stock at 31 March 2025, measured in dwellings.
- Records are matched using boundary `GSS_CODE` and housing-table `New ONS code`.
- This analysis uses this ODS file rather than `net-additional-dwellings-total-stock-borough.xlsx`.

### Indicator and limitations
Entire-home listings per 1,000 dwellings = (entire-home Airbnb listings / dwelling stock) × 1,000.

The indicator combines September 2026 Airbnb listings with March 2025 dwelling stock.
It measures listing intensity relative to housing stock, not listings per square kilometre.
Airbnb listing records do not necessarily represent distinct dwellings removed from the long-term housing market.

### Output files
- `Q1_entire_home_per_1000_dwellings.csv`
- `Q1_entire_home_per_1000_dwellings.png`

Large raw input files are retained locally.

## Q3: Policy coverage and illustrative Council Tax charges

### Airbnb data

Q3 uses two September 2026 datasets from Inside Airbnb, consistent with Q1 and Q2.

Source: https://insideairbnb.com/get-the-data/

**1. Detailed listings**

File: `20260917-London-listings.csv`

Fields used:
- `id`
- `host_id`
- `room_type`
- `neighbourhood_cleansed`
- `estimated_occupancy_l365d`
- `availability_365`

**2. Detailed reviews**

File: `20260917-London-reviews.csv`

Fields used:
- `listing_id`
- `date`

### Data cleaning and sample selection

Review records dated on or after 1 January 2026 are identified and matched to listings using their listing IDs.

Consistent with Q1 and Q2, listings are excluded only when both conditions are satisfied:

- Zero availability over the following 365 days.
- No recorded reviews since 1 January 2026.

This approach retains listings with evidence of either future availability or recent review activity.

| Data cleaning stage | Number of records |
|---|---:|
| Original Airbnb listings | 91,954 |
| Excluded listings | 24,062 |
| Retained listings | 67,892 |
| Retained entire-home listings | 46,776 |
| Distinct entire-home host accounts | 22,384 |

The main analytical sample includes 2,969 entire-home listings with zero availability but at least one recorded review since 1 January 2026.

Portfolio size refers to the number of retained London entire-home listing records associated with each host account.

Availability and review activity are used as indicators of potential listing activity. Neither establishes continuous operation.

### Council Tax data

**1. Council Tax levels, 2026–2027**

Publisher: Ministry of Housing, Communities and Local Government (MHCLG).

Source:
https://www.gov.uk/government/statistics/council-tax-levels-set-by-local-authorities-in-england-2026-to-2027

Original file: `Tables_1-9_2026-27.ods`
Worksheet: `Table_9`

We select Region = L and retain the area code, authority name and annual Band D charge for London's 32 boroughs and the City of London.

Processed file: `Q3_band_d_council_tax_2026_27.csv`

**2. Council Taxbase, 2026**

Publisher: MHCLG.

Source:
https://www.gov.uk/government/statistics/council-taxbase-2026-in-england

Original file: `2026_Local_Authority_Drop_Down.xlsx`
Worksheet: `Second Homes Data`
Tables used: 6.06, 6.08, 6.10 and 6.11.

We select London's 33 areas and retain information on premium implementation, dwellings charged a 100% premium, total dwellings charged a premium, and premium exceptions. The observations relate to October 2026.

Processed file: `Q3_second_home_premium_2026.csv`

These two CSV files are London subsets extracted in our notebook, rather than original government publications.

### Main analytical outputs

- `Q3_policy_coverage_by_size.csv`: coverage by host portfolio size.
- `Q3_policy_coverage_by_borough.csv`: borough-level coverage and illustrative additional charges.
- `Q3_illustrative_cost_by_portfolio_50pct.csv`: illustrative annual charges by portfolio size under a 50% additional-charge assumption.
- `Q3_occupancy_threshold_sensitivity.csv`: coverage using estimated occupancy thresholds of more than 60, 90 and 120 nights.
- `Q3_activity_sensitivity.csv`: Comparison of policy coverage across alternative availability and review-based samples.
- `Q3_activity_sensitivity.png`: Visual comparison of policy coverage percentages across four alternative activity samples.

Processed CSV files are stored in `data/processed/`. Charts are stored in `figures/`.

### Reproducing the analysis

The notebook reads input files relative to its working directory. Place the four original files listed above in that directory and run the notebook from the first cell.

Reading the ODS file requires `odfpy`; reading the XLSX file requires `openpyxl`, in addition to the libraries imported in the notebook.

Export commands currently write results to the working directory. The exported CSV files and charts are then uploaded to `data/processed/` and `figures/`, respectively.

### Interpretation

Coverage counts refer to Airbnb listing records and host accounts, not verified unique properties or property owners.

The financial scenarios assume one separately taxable Band D dwelling per listing and a full year of charges additional to existing liabilities. They do not establish actual tax liability, financial hardship or expected tax revenue.

The second-home premium data provide policy context. They cannot identify which Airbnb listings already pay a premium.

### Policy coverage definitions

Two alternative policy scenarios are examined to estimate the potential coverage of the opposition's proposal.

**Strict scenario**

An entire-home listing is included when both conditions are met:

- The host account has at least two retained entire-home listings in London.
- The individual listing has an estimated occupancy exceeding 90 nights over the preceding 365 days.

Only individual listings satisfying both conditions are counted.

**Broad scenario**

All retained entire-home listings associated with host accounts managing at least two such listings in London are included, regardless of estimated occupancy.

### Main policy coverage results

| Scenario | Host accounts | Entire-home listings | Listing coverage |
|---|---:|---:|---:|
| Strict | 2,464 | 8,700 | 18.60% |
| Broad | 4,453 | 28,845 | 61.67% |

The Broad scenario covers an additional 1,989 host accounts and 20,145 listing records compared with the Strict scenario.

### Activity-based sensitivity analysis

The September 2026 dataset was collected between 18 and 23 September 2026.

Four samples are compared to assess how alternative activity filters affect estimated policy coverage.

- Sample A: All entire-home listings (61,074).
- Sample B: Main cleaned sample with positive availability or at least one recorded review since 1 January 2026 (46,776).
- Sample C: Listings with positive availability over the following 365 days (43,807).
- Sample D: Listings with positive availability and at least one recorded review since 1 January 2026 (28,548).

| Sample | Strict coverage | Broad coverage |
|---|---:|---:|
| A | 14.36% | 52.69% |
| B | 18.60% | 61.67% |
| C | 18.60% | 62.34% |
| D | 27.71% | 60.71% |

Host portfolio sizes and policy eligibility are recalculated independently for each sample.

Sample B is retained as the main analytical sample to ensure consistency with Q1 and Q2.

Zero availability does not necessarily indicate inactivity, and the absence of reviews does not establish that no bookings occurred.
