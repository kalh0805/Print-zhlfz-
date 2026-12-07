<!--
Working draft for Q4, prepared with AI assistance (Claude) from the group's files and the September 2026 listings.
Under the module's Category 2 AI rules, rewrite this text in our own words before it goes into the briefing,
and record the AI use in the Declaration of Authorship.
-->

# Q4 · Pros and cons of the opposition's proposal

**Status:** draft for group review · **Data:** Inside Airbnb London listings, 17 September 2026 (`20260917-London-listings`) · **Briefing text below:** about 600 words (headings, citations and TODOs excluded); our plan allows about 450 for Q4, so trim when assembling.

**Exhibits referred to**

| Label | What it shows | File | Status |
| --- | --- | --- | --- |
| Fig. Q1-1 | Entire-home listings per 1,000 dwellings, by borough | `Q1_entire_home_per_1000_dwellings.png` (from `Q1_Airbnb_Density.ipynb`) | Done |
| Q1 stats | Entire homes estimated above 90 nights (12,709; 20.8%) | `Q1._Descriptive_Statistics_JH.ipynb` | Done |
| Table Q3-1 | Host accounts and listings covered under each definition | Numbers from `q2_professional_landlords.py` | **To build** in the qmd; definition not yet agreed |
| Fig. Q4-1 | Affected listings per 1,000 dwellings by borough, split by likely tax route (Council Tax vs business rates) | — | **To build** in the qmd |
| Q4 indicators | 140/70 test, concentration, income, avoidance signals | `q4_evidence.py` (check script) | To move into the qmd |

---

## Briefing text

### What the proposal would cover

The opposition would make every "professional landlord" register and pay higher Council Tax, but it defines neither the term nor the rate. Applying our Q2 definitions to short-let hosts, the proposal would cover 2,500–9,100 host accounts and 20,900–36,100 listings (Table Q3-1). One in five strict-group listings shows no estimated stays in the past year, so these are listings, not confirmed homes. **[TODO: replace with the de-duplicated home count from Q3.]**

### For the Mayor

Registration would give boroughs the property-level data they need to enforce the 90-night rule [@ferreri2018]. No London listing shows a licence number, yet 12,700 entire homes are estimated to exceed 90 nights (Q1 stats). The tax would also target those who gain most: 505 accounts with ten or more homes hold 65% of strict-group listings.

However, much of the proposal already exists. Since April 2025, boroughs have been able to double Council Tax on second homes, including short lets where nobody lives, and many London boroughs now do so [@mhclg2024premiums]. **[TODO: list which boroughs charge the premium.]** A national short-let register starts in March 2027 [@clydeco2026]. Going further would need Parliament. The threshold is also awkward. At two homes, the Mayor's own adviser is caught. At three [@cosh2020], the adviser escapes.

### For residents

- **Long-term renters** gain only if homes return to long-term letting. That needs a self-contained home that is nobody's main residence, more income from a tenant than from guests once the tax is added, and no cheaper way out (see *For the city*). At most, the 8,800 strict-group listings let for more than 90 nights could switch. That is about 2 per 1,000 London dwellings (16 in Westminster). Their median estimated income is close to £40,000 a year, so a Council Tax rise is unlikely to tip many decisions. **[TODO: compare with ONS borough rents and 2026/27 Band D charges.]** Any gain would fall in expensive central boroughs.
- **Residents who share their own home** are untouched. About 17,300 room-only hosts and 25,000 hosts with one entire home at or below 90 nights fall outside both definitions.
- **Small landlords** bear the cost of a low threshold. Two-home hosts are a third of strict-group accounts but hold only 8% of its listings. The broad definition also catches about 3,900 accounts that let a single home for more than 90 nights.
- **Neighbours** benefit only where short lets cluster. Strict-group listings reach 38 per 1,000 dwellings in the City and 35 in Westminster, against fewer than 1 in Havering, Bexley and Sutton (Fig. Q1-1; Fig. Q4-1).
- **People waiting for social housing** gain nothing directly. Letting a council home on Airbnb, as in the adviser's case, already breaches the tenancy, so the remedy is enforcement. **[TODO: confirm the legal position.]**

### For the city

The tax may raise little. About a third of strict-group listings (6,700) appear to pass the business-rates test: available for at least 140 days and let for at least 70 [@govuk_selfcatering]. Those homes pay no Council Tax at all. Another 1,900 are close to the threshold, and a higher Council Tax rewards them for letting *more*. Operators can also switch to stays of 30 nights or more (390 already have), move to other platforms or open new accounts. Many large accounts look like management companies: 18% of strict-group listings use professional-host photo tools, against 1% for single-home hosts. Registration must therefore attach to the property, not the host account. Effects on tourism are uncertain, and the main evidence is funded by the platform [@ey2024].

### What this means for the Mayor

Our evidence supports the proposal's aim of better data and fairer treatment of commercial short lets, but not its instrument. A Council Tax rise misses the most commercial third of listings, duplicates existing tools and burdens small landlords. The Mayor can back registration and enforcement while showing that the tax is poorly designed.

---

## Evidence behind each claim (not for the PDF)

All counts are **listings**, not de-duplicated homes. "Strict" means two or more entire homes **and** at least one estimated above 90 nights; "broad" means either condition (definitions A and B in Q2).

| Claim | Number | Source | Status |
| --- | --- | --- | --- |
| Coverage | strict: 2,528 accounts, 20,906 listings · broad: 9,099 accounts, 36,118 listings | `q2_professional_landlords.py` | Done (Finn); needs group sign-off |
| Sensitivity: Kai's three-listing threshold, applied to entire homes | strict: 1,688 accounts, 19,226 listings | `q4_evidence.py` | Done |
| Strict-group listings with zero estimated stays | 4,473 (21.4%) | `q4_evidence.py` | Done |
| Licence field filled | 0 of 91,954 | `q4_evidence.py` | Done |
| Entire homes above 90 nights | 12,709 (20.8%) | `Q1._Descriptive_Statistics_JH.ipynb` | Done |
| Accounts with 10+ homes (strict) | 505 accounts, 13,601 listings (65.1%) | `q4_evidence.py` | Done |
| Median estimated revenue (strict / other entire homes) | £16,030 / £2,500; strict listings above 90 nights £39,560 (gross; 17,160 of 20,906 have a value) | `q4_evidence.py` | Done |
| Strict listings above 90 nights | 8,771 = 2.28 per 1,000 London dwellings; Westminster 15.7, City 14.0, K&C 11.0, Camden 8.2 | `q4_evidence.py` + Live Table 125 (`Q1_entire_home_per_1000_dwellings.csv`) | Done |
| Residents outside both definitions | 17,293 room-only hosts; 24,956 single-home hosts ≤90 nights | `q4_evidence.py` | Done |
| Two-home hosts (strict) | 840 accounts (33.2%), 1,680 listings (8.0%) | `q4_evidence.py` | Done |
| Single home >90 nights (broad only) | 3,938 accounts | `q2_professional_landlords.py`; `q4_evidence.py` | Done |
| Strict listings per 1,000 dwellings | City 38.0, Westminster 34.9, K&C 26.6; Havering 0.4, Bexley 0.5, Sutton 0.8 | `q4_evidence.py` | Done; **Fig. Q4-1 to build** |
| Business-rates proxy (availability ≥140 and estimated nights ≥70) | strict 6,695 (32.0%); broad 9,112 (25.2%) | `q4_evidence.py` | Done |
| Near the threshold (availability ≥140, 35–69 nights) | 1,908 strict listings | `q4_evidence.py` | Done |
| Minimum stay ≥30 nights | strict 390; broad 820 | `q4_evidence.py` | Done |
| Professional-host photo tools (`prohost-api` in `picture_url`) | strict listings 17.7%; single-home hosts 1.1% | `q4_evidence.py` | Done; a signal, not proof |

## Assumptions to carry into the report's assumptions section

1. The proposal applies to short-let hosts and to entire homes only. Room lets in the host's own home are excluded.
2. One host account is treated as one landlord. This is known to be imperfect: management companies run many owners' homes under one account, and one owner can use several accounts.
3. `estimated_occupancy_l365d` is Inside Airbnb's review-based estimate of nights let. "Above 90 nights" signals a *potential* breach, not a confirmed one; some homes may have planning permission.
4. The 140/70 business-rates test is approximated with forward availability (`availability_365`) and past estimated nights. The legal test uses past availability and actual lets, and we do not observe each home's actual rating status.
5. Estimated revenue is price × estimated nights, gross of fees, cleaning and management.
6. Dwelling stock comes from MHCLG Live Table 125, provisional figures for March 2025.

## Data gaps (TODO)

- [ ] **Q3:** de-duplicate listings into homes (same host, close coordinates, same bedrooms and capacity), and report counts before and after.
- [ ] **Agree the definition:** two homes (Finn's A) or three listings [@cosh2020] (Kai). The numbers and the adviser point both depend on this.
- [ ] **Rents:** ONS Price Index of Private Rents by borough, to compare with short-let income.
- [ ] **Tax size:** 2026/27 Band D Council Tax for the central boroughs, to show how large a rise would be.
- [ ] **Second-homes premium:** check all 33 boroughs. Council websites confirm a 100% premium from April 2025 for at least the City of London, Brent, Camden, Harrow, Lambeth, Newham, Tower Hamlets and Wandsworth.
- [ ] **Fig. Q4-1:** build in the qmd.
- [ ] **Social housing:** confirm the legal position on subletting a council home.

## References to add to `bio.bib`

```bibtex
@article{ferreri2018,
  author  = {Ferreri, Mara and Sanyal, Romola},
  title   = {Platform economies and urban planning: Airbnb and regulated deregulation in London},
  journal = {Urban Studies},
  year    = {2018},
  volume  = {55},
  number  = {15},
  pages   = {3353--3368},
  doi     = {10.1177/0042098017751982}
}
% TODO: check volume, issue and pages against the article page

@techreport{cosh2020,
  author      = {Cosh, Georgie},
  title       = {Short-term and holiday letting in London},
  institution = {Greater London Authority},
  type        = {Housing Research Note},
  number      = {4},
  year        = {2020},
  url         = {https://www.london.gov.uk/sites/default/files/housing_research_note_4-_short-term_and_holiday_letting_in_london.pdf}
}
% TODO: check the author's first name on the report

@misc{mhclg2024premiums,
  author = {{Ministry of Housing, Communities and Local Government}},
  title  = {Guidance on the implementation of the council tax premiums on long-term empty homes and second homes},
  year   = {2024},
  url    = {https://www.gov.uk/government/publications/long-term-empty-homes-and-second-homes-council-tax-premiums-and-exceptions/guidance-on-the-implementation-of-the-council-tax-premiums-on-long-term-empty-homes-and-second-homes},
  note   = {Published 1 November 2024}
}

@misc{clydeco2026,
  author = {{Clyde \& Co}},
  title  = {England's Short-Let Registration Scheme: What the March 2027 Launch Means for Serviced Apartment Providers},
  year   = {2026},
  url    = {https://www.clydeco.com/en/insights/2026/10/england-s-short-let-registration-scheme-what-the-m},
  note   = {8 October 2026}
}

@misc{govuk_selfcatering,
  author = {{GOV.UK}},
  title  = {Business rates: self-catering and holiday let accommodation},
  year   = {2026},
  url    = {https://www.gov.uk/introduction-to-business-rates/self-catering-and-holiday-let-accommodation}
}
% TODO: check the exact page title and add an access date

@techreport{ey2024,
  author      = {{EY}},
  title       = {Airbnb: Housing and economic impacts in the UK},
  institution = {Report commissioned by Airbnb},
  year        = {2024},
  url         = {https://news.airbnb.com/wp-content/uploads/sites/4/2024/09/EY_Airbnb_Housing-and-Economic-Impacts-in-the-UK.pdf}
}
% TODO: check the exact report title on the PDF cover
```

## Notes for the group

- **AI use:** this draft was produced with AI assistance. It needs rewriting in our own words before it goes into the PDF, and we need to declare it.
- **Data version:** `Kai_draft.ipynb` uses the June 2026 file (96,651 rows). Everything here uses the September file (91,954 rows), which is the one the brief specifies.
