## How can we define "out of control"?


- **1) Scale**
  - **Measure:** Entire-home share / Total listings
  - **Evidence:** At least 43000 short-term lets one in every 85 London homes [( Boroughs share short-term let concerns 2024 )](https://www.londoncouncils.gov.uk/news-and-press-releases/2024/boroughs-share-short-term-let-concerns)

- **2) Regulatory risk**
  - **Measure:** Share with estimated occupancy with estimated_occupancy_l365d > 90
  - **Evidence:** At least 11% of short-term lets exceed 90 days and enforcement is near-impossible [( Boroughs share short-term let concerns 2024 )](https://www.londoncouncils.gov.uk/news-and-press-releases/2024/boroughs-share-short-term-let-concerns); boroughs lack the platform data needed to enforce   
    [( Ferreri & Sanyal 2018 )](https://journals.sagepub.com/doi/10.1177/0042098017751982)

- **3) Commercialisation**
  - **Measure:** Listings per host (links to Q2)
  - **Evidence:** Airbnb is shifting from consumer-to-consumer to business-to-consumer transactions [( Demi̇r & Emeklí 2021 )](https://www.tandfonline.com/doi/full/10.1080/13032917.2021.1890626)

- **4) Spatial concentration**
  - **Measure:** Counts and shares by borough
  - **Evidence:** Entire-home listings command a spatial price premium in four cities including London (Sardo, 2025) [( Sardo 2025 )](https://www.degruyterbrill.com/document/doi/10.1515/ercl-2025-2009/html)

The problems Airbnb is causing in London 

(Building on Finn’s research)

- Reduced long-term housing supply: at least 43,000 short-term lets one in every 85 London homes while private rental listings fell 41% after the pandemic (London Councils, 2024) [( Boroughs share short-term let concerns 2024 )](https://www.londoncouncils.gov.uk/news-and-press-releases/2024/boroughs-share-short-term-let-concerns)

- Rising rents hit London tenants hard: Kim & Yeon (2025, Tourism Management) treat the 2017 introduction of the 90-day rule as a quasi-natural experiment and find that short-term rental expansion raises both prices and rents, more strongly in high-Airbnb areas [( Kim & Yeon 2025 )](https://doi.org/10.1016/j.tourman.2025.105204).

(Additional Research)

- Commercialisation: London is Europe's largest Airbnb market, multi-unit hosts are increasingly visible [( Demi̇r & Emeklí 2021 )](https://www.tandfonline.com/doi/full/10.1080/13032917.2021.1890626), and professional hosts' listings cluster in city centres near attractions and hotels [( Gyódi 2023 )](https://www.tandfonline.com/doi/full/10.1080/13683500.2023.2239428).

- Evasion of the 90-day rule: over half of London's short-term lets in 2024 exceeded 90 days [( London housing: Unlawful renting of short-term lets on the rise 2025 )](https://www.bbc.com/news/articles/c8rg61xe542o) more than 1,000 duplicate-listing evasion cases were identified [( Landlords exposed flouting London’s Airbnb rules 2025 )](https://www.bbc.com/news/articles/cvg96rz9061o)

## 2. Legal basis: the Deregulation Act

Since January 2015, entire-home listings in London have been capped at 90 nights per calendar year the "90-day Airbnb rule" ([Houst, 2022](https://www.sciencedirect.com/science/article/pii/S0261517725000743?via%3Dihub)). Airbnb automatically closes a listing once the limit is reached; letting beyond 90 nights still requires planning permission.

&lt;References&gt;  
[Westminster City Council — The law: short-term lets](https://www.westminster.gov.uk/planning-building-control-and-environmental-regulations/planning-enforcement/short-term-lets/law)  
[Airbnb — London 90-night limit](https://www.airbnb.com/help/article/1340)

## 4. Analysis approach (How can we utilize our data set?)

Research Q) To what extent do Airbnb listings in London show potential regulatory risks under the 90-night rule?

&lt;Key variables&gt;

estimated_occupancy_l365d =   
estimated nights stayed in the past 365 days (not actual bookings).

availability_365 =   
days open for booking in the next 365 days (not booked days).

&lt;Test analysis- only used the Listing data&gt;

1) Filtered for room_type = Entire home/apt

2) Identified listings with estimated_occupancy_l365d > 90

3) Compared boroughs

4) Compared future availability by past-occupancy group

Finding 1. How many listings are estimated above 90 nights?

**Result**
- **All Airbnb listings in London:** 91,954
- **Of which entire homes (Entire home/apt):** 61,074 (66.4%)
- **Of which estimated occupancy above 90 nights:** 12,709
- **Share of entire-home listings:** 20.8%

Approximately 20.8% of entire-home listings have an estimated occupancy exceeding 90 nights over the past 365 days. 
This indicates potential regulatory risks, rather than confirmed violations of the 90-day rule.

Finding 2. Which boroughs have the most listings estimated above 90 nights?

Westminster, Kensington and Chelsea, and Camden stand out though counts and shares should be read together, since some boroughs simply have more listings overall.

Finding 3. Do heavily used listings keep more future days open? &lt;Operating pattern&gt;

I split entire-home listings into two groups by past estimated occupancy (≤90 vs &gt;90 nights) and compared the mean of availability_365. 

A sign of more active operation but not evidence of actual bookings or a breach of the 90-night rule.

## 6. How could we use Calendar and Reviews data set?

Calendar: shows exactly which dates are open so monthly availability (Oct 2026 – Aug 2027) can be compared later but 30M+ rows need cleaning first.

Reviews: review dates hint at recent activity, but one review is not one night's stay, and estimated occupancy is already derived from reviews.

Findings 1–3 all come from Listings; the other two files are worth extending only once the team agrees.

## 7. The limitation of the data

- Actual breaches: estimated occupancy is not a booking record.

- Future bookings: available days are not booked days.

- Housing-market impact: many listings do not prove rents rose because of them.

- Time-period mismatch: The 90-day rule applies to a calendar year (1 January to 31 December),
whereas estimated_occupancy_l365d measures estimated occupancy over a rolling 365-day period.

- Planning permission: Listings exceeding 90 nights may have obtained planning permission, which cannot be verified using our dataset.
