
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
Entire-home listings per 1,000 dwellings =
(entire-home Airbnb listings / dwelling stock) × 1,000.

The indicator combines September 2026 Airbnb listings with March 2025 dwelling stock.
It measures listing intensity relative to housing stock, not listings per square kilometre.
Airbnb listing records do not necessarily represent distinct dwellings removed from the long-term housing market.

### Output files
- `Q1_entire_home_per_1000_dwellings.csv`
- `Q1_entire_home_per_1000_dwellings.png`

Large raw input files are retained locally.
