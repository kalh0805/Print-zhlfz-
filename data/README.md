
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
| `20260917-London-listings.csv` | Identify entire-home listings, host portfolio sizes, boroughs and estimated occupancy. |
| `Tables_1-9_2026-27.ods` | Obtain borough-level annual Band D Council Tax charges from worksheet `Table_9`. |
| `2026_Local_Authority_Drop_Down.xlsx` | Obtain existing second-home premium information from worksheet `Second Homes Data`. |

Sources and processing details are documented in the Q3 data sources
section below.

The notebook generates the processed CSV files and figures; these outputs are not required as inputs.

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

Q3 uses `20260917-London-listings.csv`, the London detailed listings snapshot dated 17 September 2026 from Inside Airbnb.

Source: https://insideairbnb.com/get-the-data/

Fields used:
- `id`
- `host_id`
- `room_type`
- `neighbourhood_cleansed`
- `estimated_occupancy_l365d`
- `availability_365`
- `number_of_reviews_ltm`
- `last_review`
- `last_scraped`

The analysis selects entire-home listings. Portfolio size refers to the number of London entire-home listing records associated with each host account.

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
- `Q3_activity_sensitivity.png`: Visual comparison of coverage percentages under the three activity samples.

Processed CSV files are stored in `data/processed/`. Charts are stored in `figures/`.

### Reproducing the analysis

The notebook currently reads input files relative to its working directory. Place the three original files listed above in that directory and run the notebook from the first cell.

Reading the ODS file requires `odfpy`; reading the XLSX file requires `openpyxl`, in addition to the libraries imported in the notebook.

Export commands currently write results to the working directory. The exported CSV files and charts are then uploaded to `data/processed/` and `figures/`, respectively.

### Interpretation

Coverage counts refer to Airbnb listing records and host accounts, not verified unique properties or property owners.

The financial scenarios assume one separately taxable Band D dwelling per listing and a full year of charges additional to existing liabilities. They do not establish actual tax liability, financial hardship or expected tax revenue.

The second-home premium data provide policy context. They cannot identify which Airbnb listings already pay a premium.

### Policy coverage definitions

- Strict: At least two entire-home listings in London, with at least one exceeding 90 estimated occupied nights over the preceding 365 days.
- Broad: At least two entire-home listings in London, regardless of estimated occupancy.

All entire-home listings associated with qualifying accounts are counted within each sample.

### Activity-based sensitivity analysis

The September 2026 dataset was collected between 18 and 23 September.

Three samples are compared:

- Sample A: All entire-home listings (61,074).
- Sample B: Listings with positive availability over the following 365 days (43,807).
- Sample C: Listings with positive availability and at least one recorded review since 1 January 2026 (28,548).

Host portfolio sizes and policy eligibility are recalculated independently for each sample.

Zero availability does not necessarily indicate inactivity, and the absence of reviews does not establish that no bookings occurred.
