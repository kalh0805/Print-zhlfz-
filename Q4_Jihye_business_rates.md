# Q4 · Public finances: Business rates: additional anaylsis based on Finn's brief_Jihye Hong

**Data:** Inside Airbnb, London listings, 17 September 2026 (`20260917-London-listings.csv.gz`).  
**Scope:** Supplement to Finn’s section 3b (Public finances), using the Q2 strict definition.  
**Code:** [Reproducible Quarto analysis](Q4_Jihye_business_rates.qmd) · [Exploratory notebook](Q4_Jihye_business_rates.ipynb).

## Briefing text

- **Cost: potential gaps in Council Tax coverage (Medium).** The original screening identifies 6,695 of 20,906 strict-group listings (32.02%) using forward calendar availability of at least 140 nights and estimated past occupancy of at least 70 nights. Adding a current minimum booking requirement of no more than 28 nights leaves 6,620 listings (31.67%), a reduction of 75 listings or 0.36 percentage points. The original result is therefore relatively insensitive to this particular additional filter.
- **Limitations: tax status is not observed (High).** The screening cannot establish actual business rates eligibility or liability. The data do not contain historical commercial availability, actual qualifying stay lengths, future letting intentions or tax records. The estimated proportion should not be described as the proportion already exempt from Council Tax.
- **Potential unintended incentive (Low).** A higher Council Tax bill could make business rates classification more attractive to some operators, depending on their tax liabilities and reliefs. However, in London, the planning exemption for residential short lets also depends on Council Tax liability and a 90-night calendar-year limit. Changing tax classification does not itself authorise a change of use (Ministry of Housing, Communities and Local Government, n.d.).

## 1. Policy background

Under the ordinary self-catering holiday-let rules in England, business rates classification requires sufficient past commercial availability (140 nights), qualifying actual letting (70 nights) within the same 12-month period, and intended commercial availability (140 nights) in the following year. Stays longer than 28 nights do not contribute to the 70-night letting requirement. Since 24 July 2026, separate rules apply to certain groups of holiday lets within one property and holiday lets sharing land with another business; the necessary property and operator information is absent from the listings data (HM Revenue & Customs, 2026).

| Ordinary criterion | Available indicator | Limitation |
| --- | --- | --- |
| Past commercial availability ≥140 nights | None | Not observed |
| Past qualifying actual letting ≥70 nights | `estimated_occupancy_l365d` | Modelled occupancy; qualifying stay lengths unknown |
| Future intended commercial availability ≥140 nights | `availability_365` | Open future calendar nights, not verified intention |
| Individual stays of no more than 28 nights count toward actual letting | `minimum_nights` between 1 and 28 | Current minimum booking setting; not actual historical stay length |
| Actual rating classification | None | Tax liability cannot be determined |

## 2. Method and results

We restrict the data to entire-home/apartment listings. A strict host has at least two such listings and at least one with estimated annual occupancy exceeding 90 nights. All entire-home listings of these hosts are retained. This produces 2,528 host accounts and 20,906 listings. Accounts and listings should not be interpreted as verified landlords and unique dwellings.

| Screening method | Listings | Share of strict listings |
| --- | ---: | ---: |
| Original: availability ≥140 and estimated occupancy ≥70 | 6,695 | 32.02% |
| Refined: original and minimum nights between 1 and 28 | 6,620 | 31.67% |
| Difference | −75 | −0.36 pp |

*Table Q4-J1. Sensitivity to an additional current minimum-stay filter. Percentages and differences are calculated from unrounded values.*

| Current minimum stay | All strict listings | Original proxy | Other strict listings |
| --- | ---: | ---: | ---: |
| 1–28 nights | 20,513 | 6,620 | 13,893 |
| 29–89 nights | 251 | 42 | 209 |
| 90+ nights | 141 | 33 | 108 |
| Missing/invalid | 1 | 0 | 1 |
| Total | 20,906 | 6,695 | 14,211 |

*Table Q4-J2. Advertised minimum stay settings, not observed booking durations.*

## 3. Interpretation and limitations

The additional screen excludes listings whose current minimum booking settings do not permit stays of 28 nights or less. Passing this screen does not demonstrate that 70 qualifying nights were actually let. Inside Airbnb uses public calendar and review information; unavailable nights may be booked or blocked, and estimated occupancy is model-based (Inside Airbnb, n.d.). The screen may produce both false positives and false negatives. The 2026 exceptions are not modelled. Neither estimate is a bound on the true number of business-rated properties.

The original draft's 1,908 near-threshold listings are not reproduced here because the precise threshold definition was not specified. The rolling occupancy period also differs from London's calendar-year planning rule. We cannot identify planning breaches, predict changes in letting behaviour, or quantify tax revenue using these indicators alone.

## 4. What this means for the Mayor

The Council Tax proposal may miss some commercially rated accommodation, but the scale of this gap is unknown. The Mayor should distinguish tax classification from planning compliance and pursue better property-level evidence before claiming revenue gains or losses. 
The Q5 policy discussion should consider coordination between tax and planning enforcement rather than treating tax reclassification as a lawful route around short-let restrictions.

**TODO (next stage):** obtain actual business rates evidence where available; clarify Finn’s near-threshold definition; compare existing borough-level second-home premiums and Band D charges.

## References (Cite Them Right Harvard)

HM Revenue & Customs (2026) *Apply for business rates for a self-catering property in England*. Available at: https://www.gov.uk/guidance/apply-for-business-rates-for-a-self-catering-property-in-england (Accessed: 8 December 2026).

Inside Airbnb (n.d.) *Data assumptions*. Available at: https://insideairbnb.com/data-assumptions/ (Accessed: 8 December 2026).

Inside Airbnb (2026) *London listings, 17 September 2026* [dataset]. Available at: https://orca.casa.ucl.ac.uk/~jreades/data/20260917-London-listings.csv.gz.

Ministry of Housing, Communities and Local Government (n.d.) *When is permission required?* Paragraph 110. Available at: https://www.gov.uk/guidance/when-is-permission-required (Accessed: 8 December 2026).
