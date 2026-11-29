# The Big 4 and Community Wealth in Greater Lansing: A Public-Data Baseline and Scorecard

**Final report — draft, November 2026**

Prepared for the **Lansing Growth Fund** by team NC3: Kyle Syron, Scott Wang, K M Tausif Saadman, Aidan Swenson
CMSE 495 Data Science Capstone, Michigan State University

> **Draft status.** All sections are written. Numbers come from the notebooks in this repository (`notebooks/01`–`05`); every figure can be rebuilt with `figure_instructions/reproduce_figures.ipynb`.

---

## Executive summary

Four institutions anchor the Greater Lansing economy: Michigan State University (MSU), General Motors (GM), State Government, and Local and Regional Governments — the "Big 4." The Lansing Growth Fund asked how much of their economic activity turns into local jobs, public revenue, and community wealth, and how to track this every year. Using only public data, we built a reproducible baseline, a set of impact tools, and a one-page scorecard.

Where public sources disagree, we report a **preferred estimate** (the method that measures the indicator most directly) and an **alternative estimate** (a second defensible method), and we state whether each conclusion holds under both.

**Main findings**

1. **The Big 4 hold about one in five jobs in the region, and the jobs pay well.** About 44,600 of the region's 219,664 jobs in 2025 (20%; 23% under the alternative method). MSU, State Government, and GM jobs pay 1.3–1.5 times the regional average of $68,223.
2. **State government, including MSU, is the region's economic engine.** It accounts for 57% of the jobs that bring money into the region from outside (77% under a coarser method), and is the majority under every method and in every year since 2019.
3. **Most Big 4 wages stay in the region, but not in the cities that host the jobs.** About 80–90% of Big 4 jobs are held by residents of Clinton, Eaton, and Ingham counties, but only 13–22% by residents of the city where the work is. About $0.6 billion of $3.9 billion in annual Big 4 payroll (16%) goes to workers outside the region.
4. **The places next to the downtown job centers are poorer than the region.** The City of Lansing's poverty rate is 20.1% against 13.5% for the region, and its median household income is $54,382 against $72,550. Neighborhoods next to the State Capitol complex (24% poverty) and GM Grand River (17%) are above the regional rate; those next to GM Delta Township (4%) are below it. Six job-center tracts hold 4% of residents but about 25% of jobs; four of them have poverty significantly above the region.
5. **Public data can show where impact flows, but not total spillover impact.** We tested a public-data jobs multiplier and rejected it as unreliable. Instead, we provide a per-100-jobs impact translator and explicit rules for when a change in next year's scorecard is real.

**Recommendations, in brief:** use the scorecard's preferred estimates for headline statements; pursue the data already requested from LGF (vendor payments, city income-tax contributions, GM employment) and add one new request, employee counts by home ZIP code, which would turn the widest estimates into precise ones; purchase BEA RIMS II multipliers if spillover estimates are needed; and refresh the scorecard each fall using ACS 1-year data for annual tracking.

---

## 1. Introduction

The Lansing Growth Fund (LGF) works to strengthen local investment and community wealth in the Lansing region. Its question is not simply how large the region's anchor institutions are, but how much of their activity — wages, purchasing, taxes — reaches the people and places of Greater Lansing.

This project focuses on four institutional actors:

- **Michigan State University**, the region's university and one of its largest employers;
- **General Motors**, through its Lansing Grand River and Lansing Delta Township assembly plants;
- **State Government**, concentrated around the Capitol complex in downtown Lansing;
- **Local and Regional Governments**: cities, counties, townships, and, depending on definition, school districts and utilities.

The partner confirmed that the study area is the **Greater Lansing area**, which we define as Clinton, Eaton, and Ingham counties (the Lansing–East Lansing metropolitan area), and that there is no required output format. The partner also emphasized that **the steps to draw impact from the baseline are important**. That guidance shaped the second half of the project: beyond describing the baseline, we built tools to translate it into impact and to judge change over time.

The partner did not provide institutional data during the project, so every result in this report is built from public sources. Where that limits the answer, we say so and identify the data that would close the gap.

## 2. Research questions

1. **Footprint (RQ1).** How large is each Big 4 institution's local economic footprint, measured with public data and clearly labeled stand-in measures?
2. **Retention (RQ2).** Which metrics best represent local wealth retention, employment contribution, and tax-base impact for annual tracking?
3. **Benefit (RQ3).** Where do neighborhood-level indicators suggest a mismatch between institutional economic activity and resident economic benefit?
4. **Data gaps (RQ4).** Which data gaps most limit decision quality, and what should the partner prioritize collecting next?

## 3. Data

All data are public, filtered to the three counties, and documented in `Data_Files/README.md` with the source catalog in `Data_Files/source_catalog.csv`.

**Table 1. Data sources**

| Source | What it provides | Years | Used for |
|---|---|---|---|
| BLS Quarterly Census of Employment and Wages (QCEW) | Jobs and wages by county, ownership, and industry; location quotients | 2019–2025 | Employment, pay, trends, export base |
| BLS Local Area Unemployment Statistics (LAUS) | Labor force and unemployment, Lansing–East Lansing MSA | 2019–2026 | Regional context |
| City of Lansing Annual Comprehensive Financial Report (ACFR) FY2025 | Principal employers (LEAP headcounts), principal taxpayers, income tax revenue | 2016, 2025 | Employment (named employers), tax base |
| City of Lansing BS&A parcel records | Taxable value and tax bills for GM and neighboring parcels | 2019–2026 | GM property tax, abatements |
| Census LEHD Origin-Destination Employment Statistics (LODES 8) | Jobs by workplace block and residence | 2021 | Where workers live; job density |
| Census ACS county-to-county commuting flows | Workers by residence and workplace county | 2016–2020 | Where workers live (second source) |
| Census American Community Survey (ACS) 5-year | Income, poverty, housing, assets, students, by place and tract, with margins of error | 2015–2019, 2020–2024 | Resident outcomes, mismatch |
| IRS Statistics of Income migration data | Households and income moving in and out | 2022–2023 | Context |

Three properties of these sources drive the method:

- **Suppression.** BLS hides QCEW cells with very few employers. MSU's own industry cell and GM's Grand River plant are suppressed, so neither can be read directly.
- **Different concepts.** QCEW counts jobs at workplaces; ACS describes residents; LODES and ACS locate workers' homes in different ways.
- **Survey error.** ACS estimates come with a 90% margin of error, which is large for small areas.

## 4. Methods

The analysis is five Jupyter notebooks run in order, sharing one helper module (`notebooks/nc3_helpers.py`).

| Notebook | Purpose |
|---|---|
| `01_footprint` | Direct employment, share of regional jobs, relative pay, and trends |
| `02_retention` | Where workers live, payroll leaving the region, GM property tax, city income tax, supplier base |
| `03_benefit` | Resident income, poverty, housing, and assets; neighborhoods near each site; mismatch tracts |
| `04_impact` | Export base, per-100-jobs impact translator, change-significance rules |
| `05_scorecard` | One-page scorecard assembled from 01–04 |

### 4.1 Two methods for each estimate

No single public source measures all four institutions the same way. For each indicator we therefore built two independent estimates. For direct employment, for example, one estimate comes from the employer-reported headcounts that LEAP publishes in the City of Lansing ACFR, and the other from QCEW industry and ownership counts (Figure 3). The gap between the two is itself information: a wide gap marks an indicator that public data cannot pin down.

### 4.2 Preferred and alternative estimates

Reporting every indicator as a low–high range proved hard to use, because some ranges are wide. The scorecard instead reports, for each indicator, a **preferred estimate**, chosen as the source that measures that indicator most directly, and the other method as the **alternative estimate**. The choices are stated so the partner can disagree with any one of them:

**Table 2. Preferred method by indicator**

| Indicator | Preferred | Alternative | Reason |
|---|---|---|---|
| Employment — MSU | QCEW state-government jobs outside public administration, Ingham County | LEAP headcount | Ownership-based official count; nearly all MSU; same basis as the regional total |
| Employment — GM | LEAP headcount | QCEW auto-industry stand-in | The QCEW stand-in includes other auto employers in the same industry codes |
| Employment — State Government | QCEW state public administration | LEAP headcount | Official count of state-agency jobs in the three counties |
| Employment — Local Government | General government (cities, counties, townships) | All local government, including schools, Lansing Community College, and the Board of Water & Light | Our proposed definition, pending partner confirmation |
| Where workers live, payroll leaving, city income tax | ACS-calibrated | LODES as published | ACS asks workers where they live; LODES uses administrative addresses that overstate commuting from outside the region |
| Export-base share | 4-digit industry detail | Sector detail | Finer detail reduces a known bias of the method |

### 4.3 Robustness verdicts

Each headline claim is tested under both methods and labeled **Robust** (holds under both), **Directional** (same direction, very different size), **Not supported** (the methods disagree), or **Inconclusive** (cannot be judged with public data). Only robust or directional claims are used in headline statements.

### 4.4 Data quality checks

Before any indicator, the notebooks check that suppressed cells (stored by BLS as zero) are treated as missing, that the three-county sum matches the published metropolitan total, and that no single location dominates a result. One check changed the results: LODES assigns about 22,000 jobs to a single downtown Lansing block where only 9% of workers live in the region — a pattern consistent with a statewide workforce registered at a downtown address. That block was excluded from local measures and cross-checked against ACS commuting data. Near MSU, student-dominated tracts were excluded from neighborhood poverty measures because student incomes distort them.

### 4.5 Impact methods

Notebook 04 adds three tools, described with their results in Section 5.5: an export-base analysis using location quotients, a per-100-jobs impact translator, and minimum-detectable-change rules based on each source's margin of error or historical volatility.

## 5. Results

### 5.1 Regional context

The Lansing–East Lansing metropolitan area has about 473,000 residents and 219,664 jobs covered by unemployment insurance (2025). Unemployment spiked to 18.3% in April 2020 and has since settled at 4–5% (4.6% in August 2026; Figure 1). Incomes differ sharply within the region: median household income ranges from $45,687 in East Lansing and $54,382 in Lansing to $88,210 in Clinton County (Figure 2).

![Figure 1. Lansing–East Lansing MSA unemployment rate, 2019–2026](../figure_instructions/figures/01_laus_unemployment_rate.png)

*Figure 1. Monthly unemployment rate, Lansing–East Lansing MSA, not seasonally adjusted (BLS LAUS).*

![Figure 2. Median household income by geography](../figure_instructions/figures/04_median_income_by_geography.png)

*Figure 2. Median household income by geography, ACS 2020–2024 5-year estimates.*

### 5.2 Footprint: how big is each institution? (RQ1)

**Table 3. Direct employment, 2025**

| Institution | Preferred | Alternative | Pay vs regional average |
|---|---|---|---|
| MSU | 17,351 | 10,253 | 1.32× |
| GM | 4,549 | 6,383 | 1.48× |
| State Government | 16,416 | 13,880 | 1.34× |
| Local Government | 6,298 | 18,910 | 0.95× |
| **Big 4 total** | **44,614 (20% of regional jobs)** | 49,426 (23%) | |

![Figure 3. Big 4 direct employment, 2025, under both methods](../figure_instructions/figures/17_big4_employment_range.png)

*Figure 3. Direct employment by institution, 2025. Each bar connects the two methods (LEAP headcount and QCEW count); Table 3 states which end is preferred.*

- **The Big 4 hold about one in five regional jobs.** At least one in seven under every combination of methods (robust).
- **GM is the smallest of the four** under both methods (robust). It still pays the most, at about 1.48 times the regional average.
- **The largest institution cannot be named with public data.** State Government is largest under general-government definitions, but Local Government overtakes it once schools and utilities are counted. This turns on a definition the partner has not confirmed.
- **Trends conflict between sources.** QCEW shows state public administration up 17.6% and the auto cluster up 28.5% between 2019 and 2025, against 3.8% for all regional jobs. The LEAP headcounts, however, show MSU and GM shrinking between 2016 and 2025. We therefore report trends as QCEW industry series, not as institutional growth (Figure 4).

![Figure 4. Employment indexed to 2019](../figure_instructions/figures/18_employment_index_2019.png)

*Figure 4. Employment indexed to 2019 = 100, QCEW annual averages, three counties.*

### 5.3 Retention: how much stays local? (RQ2)

![Figure 5. Share of each institution's workers who live in the three counties](../figure_instructions/figures/19_local_resident_capture.png)

*Figure 5. Share of each institution's jobs held by residents of Clinton, Eaton, and Ingham. Each bar connects the LODES estimate (left, alternative) and the ACS-calibrated estimate (right, preferred).*

**Table 4. Where Big 4 workers live and what that means for payroll and taxes**

| Indicator | Preferred (ACS) | Alternative (LODES) | Verdict |
|---|---|---|---|
| Jobs held by region residents — MSU / Local / State / GM | 89% / 85% / 81% / 79% | 70% / 61% / 49% / 42% | Ordering robust |
| Jobs held by residents of the city of work — MSU / GM / State | 13% / 22% / 19% | 10% / 12% / 12% | Robust: fewer than 1 in 4 |
| Big 4 payroll paid to workers outside the region | $0.6B of $3.9B (16%) | $1.7B (42%) | Robust: less than half |
| City income tax — MSU workers (East Lansing) | $8.8M | $8.6M | |
| City income tax — GM and State workers (Lansing) | $11.8M, 26% of Lansing's $45.4M | $11.0M, 24% | Robust: over 10% |

- **Jobs in the city, workers in the suburbs.** Most Big 4 wages stay in the three-county region, but fewer than one in four workers live in the city where they work. Wages earned in Lansing and East Lansing are largely spent, banked, and taxed as property elsewhere in the region.
- **City income tax is how the host cities recover part of that payroll.** GM and State Government workers generate about a quarter of Lansing's income tax.
- **GM's property tax and abatements.** GM paid about $4.8 million in Lansing property tax in 2025 ($3.0 million observed on its Delta Township parcels plus $1.7 million estimated for Grand River). Industrial Facilities Tax abatements reduce this by about $0.41 million (9%) and expire in 2027–2028. The largest abatement nearby is not GM's: the LG Energy Solution battery plant, a former GM joint venture in a Renaissance Zone through 2040, was billed about $0.46 million against about $6.7 million at the full rate.
- **GM anchors a local supplier base.** In Ingham County there are about 90 motor-vehicle-parts jobs for every 100 GM jobs.
- **Local procurement cannot be measured.** No Big 4 institution publishes vendor payments with vendor locations. This is the most important missing retention indicator (Section 7).

### 5.4 Benefit: what do residents have, and where is the mismatch? (RQ3)

**Table 5. Resident outcomes, 2020–2024 (± 90% margin of error)**

| | City of Lansing | Region (3 counties) |
|---|---|---|
| Median household income | $54,382 ± 1,938 | $72,550 ± 1,364 |
| Poverty rate | 20.1% ± 1.6 | 13.5% ± 0.6 |
| Homeownership | 54% | 67% |
| Households with interest, dividend, or rental income | 13% | 19% |
| Median home value | $128,700 | $216,700 |

- **The cities that host the Big 4 are poorer than the region they anchor** on income, poverty, homeownership, and assets. All differences are statistically significant.
- **Lansing has improved, but has not caught up.** Between 2015–2019 and 2020–2024, Lansing's real median income rose 6.4% and its poverty rate fell 4.5 points, both significant.
- **Racial income gaps persist.** In Lansing, Black households' median income is about 77% of White non-Hispanic households' (significant).

![Figure 6. Poverty near each Big 4 site](../figure_instructions/figures/20_poverty_near_sites.png)

*Figure 6. Poverty rate of residents in non-student tracts near each Big 4 site, against the regional rate for non-student tracts (12%).*

- **Next to the downtown institutions, poverty is high.** Residents near the State Capitol complex have a poverty rate of about 24%, and near GM Grand River about 17%; both are robust to the size of the neighborhood.
- **GM Delta Township is the opposite case** (4% poverty, 75% homeownership): where an institution sits shapes who lives next to it.
- **MSU's neighbors cannot be judged with public data.** Even after removing student-dominated tracts, about 29% of nearby residents are college students (inconclusive).

![Figure 7. Jobs per resident and poverty by census tract](../figure_instructions/figures/21_jobs_vs_poverty.png)

*Figure 7. Census tracts by jobs per 100 residents and poverty rate. Mismatch tracts have more jobs than residents and poverty above the region.*

- **Six mismatch tracts hold about 25% of the region's jobs but 4% of its residents.** Four of them — tracts 6, 53.04, and 66 in Lansing and 202.02 in Delta Township — have poverty significantly above the regional rate. Tracts 65 and 67 (67 includes the Capitol area) are above it but not significantly, and should be described as likely rather than confirmed.

### 5.5 Impact: drawing impact from the baseline

**Export base.** Economic base theory separates jobs that bring money into a region (export jobs) from jobs that recirculate it. Using QCEW location quotients, we estimated the export base for every year from 2019 to 2025 at three levels of industry detail (Figure 8).

![Figure 8. Export base, 2019–2025](../figure_instructions/figures/23_export_base.png)

*Figure 8. Left: implied economic-base multiplier, with BEA's published RIMS II example for universities (1.63). Right: state government's share of export jobs.*

- **State government, including MSU, provides 56–84% of the region's export jobs** in every year and at every level of detail (preferred, 4-digit detail: 57% in 2025). Changes in state and university budgets are the largest outside driver of the regional economy.
- **Insurance is an anchor of GM's size outside the Big 4.** Insurance carriers employ about 7,100 people in the region, more than GM even under GM's higher estimate.
- **Local government is not an export activity** (location quotient 0.91). Its jobs serve residents and are funded locally.
- **We do not report a total-impact multiplier.** The method implies 4.6–7.1 jobs per export job, far above BEA's published example of 1.63, and the value falls as industry detail increases — the signature of the method's known upward bias. BEA also cautions against using multipliers to measure an existing industry's total contribution (U.S. Bureau of Economic Analysis, 2012).

**Impact translator.** To make the baseline usable for decisions, notebook 04 expresses it per 100 direct jobs (Table 6, Figure 9).

**Table 6. What changes locally per 100 direct jobs (preferred estimate; alternative in parentheses)**

| Institution | Annual payroll | Jobs held by region residents | Jobs held by city-of-work residents | Payroll leaving the region | City income tax per year |
|---|---|---|---|---|---|
| MSU | $9.0M | 89 (70) | 13 (10) | $1.0M ($2.7M) | $51K (East Lansing) |
| GM | $10.1M | 79 (42) | 22 (12) | $2.1M ($5.8M) | $62K (Lansing) |
| State Government | $9.2M | 81 (49) | 19 (12) | $1.7M ($4.6M) | $55K (Lansing) |
| Local Government | $6.5M | 85 (61) | — | $0.9M ($2.5M) | — |

![Figure 9. Where the payroll of 100 Big 4 jobs goes](../figure_instructions/figures/24_payroll_per_100_jobs.png)

*Figure 9. Payroll of 100 jobs at each institution and the part staying in the region (preferred); the black tick marks the alternative estimate.*

For an announced change, multiply the row by its size: 500 new State Government jobs mean about $46 million in annual payroll, of which about $37 million goes to residents of the region and about $270,000 a year to Lansing in income tax. The translator covers direct effects only; supplier and household-spending effects are not estimated.

**When is a change real?** Each indicator has a rule for the annual refresh (Table 7).

**Table 7. Change-significance rules (selected)**

| Indicator | Rule for a real change |
|---|---|
| Regional employment (QCEW) | Larger than the largest annual change in 2022–2025 (4.3%), with unchanged definitions |
| State public administration employment | Larger than 7.7% in a year |
| Lansing median income (ACS) | Larger than about 5% ($2,700) |
| Lansing poverty rate (ACS) | Larger than about 2.3 percentage points |
| East Lansing (ACS) | Compare only non-overlapping 5-year periods; no 1-year estimates are published |
| Mismatch tracts | Reclassify only with each non-overlapping 5-year release; detectable change is 9–18 points |
| Where workers live (LODES and ACS) | Only when both methods move in the same direction |

## 6. Discussion and limitations

**What the results mean together.** The Big 4 employ a large, well-paid workforce; most of those workers live in the region but outside the cities that host the jobs; and the neighborhoods next to the downtown institutions have lower incomes, more poverty, and less wealth than the region. The institutions generate substantial regional income, but much of the benefit flows past the places closest to them. The pattern is not uniform: GM Delta Township sits in a prosperous suburb.

**Limitations**

- **Descriptive, not causal.** The overlap of job centers and poverty does not show that the institutions cause or relieve it.
- **Stand-in measures.** Institutional employment is estimated from industry and ownership data, because suppression hides MSU and GM directly.
- **Different years.** Residence data are from 2016–2021, payroll from 2025, and resident outcomes from 2020–2024; the analysis assumes commuting patterns are stable.
- **Preferred estimates are judgments.** Table 2 states each choice. The ACS-calibrated residence estimate is preferred because of documented problems with LODES addresses, but the true value may lie between the two methods.
- **No spillover estimates.** Public data do not support a credible multiplier (Section 5.5).
- **Students.** Neighborhood outcomes near MSU are inconclusive because of the student population.

## 7. Recommendations for the Lansing Growth Fund

1. **Use the scorecard's preferred estimates for headline statements, and quote the alternative where it changes the message.** The full scorecard is `notebooks/outputs/scorecard_2025.csv`.
2. **Pursue the data requests that would replace the widest estimates.** During the project we asked LGF whether it could help obtain the data below; no data had been received by the time of writing. They remain the most valuable additions to the scorecard:
   - **Vendor payment records** from MSU, the State of Michigan, and the City of Lansing — annual totals by vendor, with vendor addresses (requested). This would make local procurement, the core community-wealth indicator, measurable for the first time.
   - **City income-tax contributions** of Big 4 workers, for example withholding totals by employer, aggregated (requested). This would replace the income-tax model in Section 5.3.
   - **GM plant employment** (requested as GM employment data). This would resolve the conflict between LEAP and QCEW on GM's size and trend.
   - **Aggregated employee counts by home ZIP code** from MSU, the State, and GM (new recommendation, not yet requested). This would replace both residence methods and narrow every retention indicator and the impact translator.
3. **Confirm two definitions:** whether "local government" includes K-12 school districts, Lansing Community College, and the Board of Water & Light (asked during the project, still open), and whether the LG Energy Solution battery plant should be reported with GM.
4. **Consider purchasing BEA RIMS II multipliers** for the Lansing–East Lansing MSA if estimates of supplier and household-spending effects are needed.
5. **Refresh annually each fall** after the September QCEW and ACS releases, apply the change rules in Table 7, and use ACS 1-year estimates for the counties, the MSA, and the City of Lansing.
6. **Look beyond the Big 4.** UM Health–Sparrow (about 9,000 employees) and insurance carriers (about 7,100) are anchors of comparable size.

## 8. Conclusion

With public data alone, the Big 4's footprint can be measured in broad terms, their retention traced through where workers live and what the host cities collect, and the gap between institutional activity and neighborhood well-being located. The analysis cannot measure local procurement or total spillover impact, and it identifies the specific data that would change that. The scorecard, the impact translator, and the change rules give the Lansing Growth Fund a baseline it can refresh each year and use to judge whether institutional decisions are moving community wealth in the region.

---

## References

- U.S. Bureau of Labor Statistics. Quarterly Census of Employment and Wages. <https://www.bls.gov/cew/>
- U.S. Bureau of Labor Statistics. Local Area Unemployment Statistics. <https://www.bls.gov/lau/>
- U.S. Census Bureau. American Community Survey 5-year estimates, 2015–2019 and 2020–2024. <https://www.census.gov/programs-surveys/acs>
- U.S. Census Bureau. ACS county-to-county commuting flows, 2016–2020. <https://www.census.gov/topics/employment/commuting/guidance/flows.html>
- U.S. Census Bureau. LEHD Origin-Destination Employment Statistics (LODES 8). <https://lehd.ces.census.gov/data/>
- Internal Revenue Service. Statistics of Income: U.S. population migration data, 2022–2023. <https://www.irs.gov/statistics/soi-tax-stats-migration-data>
- City of Lansing. Annual Comprehensive Financial Report, fiscal year ended June 30, 2025 (statistical section, Tables 7 and 15). <https://www.lansingmi.gov/mayorbudget>
- U.S. Bureau of Economic Analysis (2012). *Input-Output Models for Impact Analysis: Suggestions for Practitioners Using RIMS II Multipliers.* BEA Working Paper 2012-3. <https://www.bea.gov/system/files/papers/WP2012-3.pdf>

## Appendix A. Reproducing this report

1. Follow `INSTALL.md`: create the `nc3` environment and copy the data package into `Data_Files/`.
2. Run `notebooks/01_footprint.ipynb` through `notebooks/05_scorecard.ipynb` in order.
3. Run `figure_instructions/reproduce_figures.ipynb` to rebuild every figure in this report.

**Figures in this report and their source files**

| Report figure | File in `figure_instructions/figures/` | Built from |
|---|---|---|
| 1 | `01_laus_unemployment_rate.png` | `notebooks/baseline_visualizations.ipynb` |
| 2 | `04_median_income_by_geography.png` | `notebooks/baseline_visualizations.ipynb` |
| 3 | `17_big4_employment_range.png` | `notebooks/01_footprint.ipynb` |
| 4 | `18_employment_index_2019.png` | `notebooks/01_footprint.ipynb` |
| 5 | `19_local_resident_capture.png` | `notebooks/02_retention.ipynb` |
| 6 | `20_poverty_near_sites.png` | `notebooks/03_benefit.ipynb` |
| 7 | `21_jobs_vs_poverty.png` | `notebooks/03_benefit.ipynb` |
| 8 | `23_export_base.png` | `notebooks/04_impact.ipynb` |
| 9 | `24_payroll_per_100_jobs.png` | `notebooks/04_impact.ipynb` |
