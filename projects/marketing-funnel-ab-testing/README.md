# Marketing Funnel & A/B Testing Analytics

An end-to-end portfolio project exploring digital acquisition, funnel conversion, campaign efficiency, and controlled-experiment measurement using Python, SQL, and Streamlit.

> **Dataset disclosure:** This repository contains 1,500 synthetic visitor-level records generated for learning. It is not real company, campaign, or customer data. All findings are illustrative.

## Dashboard preview

![Funnel overview](visuals/funnel-overview.svg)
![Channel performance](visuals/channel-performance.svg)
![A/B testing comparison](visuals/ab-test.svg)

## Business questions
1. At which funnel stage do visitors drop off?
2. Which acquisition channels generate the strongest click and purchase conversion?
3. Which campaigns deliver the highest return relative to advertising spend?
4. Does variant B show a measurable improvement over variant A?
5. How do conversion patterns differ by device?

## KPI definitions

| KPI | Formula | Interpretation |
|---|---|---|
| Click-through rate (CTR) | Clicks / Impressions | Share of impressions that become clicks |
| Click-to-lead rate | Leads / Clicks | Share of clicks that become leads |
| Lead-to-purchase rate | Purchases / Leads | Share of leads that purchase |
| Overall conversion | Purchases / Impressions | End-to-end conversion |
| ROAS | Revenue / Ad cost | Revenue generated per unit of ad spend |
| Cost per lead (CPL) | Ad cost / Leads | Average spend per lead |
| Customer acquisition cost (CAC) | Ad cost / Purchases | Average spend per purchase |

Zero-denominator ratios are undefined and should not be interpreted as zero.

## Repository structure

- data/marketing_funnel.csv — synthetic dataset
- sql/analysis.sql — PostgreSQL queries for funnel, channel, campaign, device, and experiment analysis
- src/analysis.py — reproducible KPI analysis and two-proportion z-tests with confidence intervals
- app.py — interactive Streamlit dashboard with filters and charts
- visuals/ — SVG visual assets embedded in this README
- requirements.txt — Python dependencies

## Run locally

1. Create and activate a virtual environment.
2. Install dependencies using: pip install -r requirements.txt
3. Run analysis using: python src/analysis.py
4. Launch dashboard using: streamlit run app.py

## Analytical approach

- Validate row counts, nulls, duplicates, and funnel ordering.
- Aggregate funnel counts and conversion rates.
- Compare channel and campaign performance using conversion, ROAS, CPL, and CAC.
- Compare A and B using a two-sided two-proportion z-test and a 95% confidence interval.
- Segment results by device and communicate limitations.

## A/B test interpretation

The experiment section compares click and purchase rates between variants A and B. A p-value alone does not establish business importance. Review the confidence interval, sample size, random assignment, test duration, guardrail metrics, and pre-defined success metric before making a decision. This generated dataset is for demonstrating the method and is not evidence from a real experiment.

## Tools demonstrated

Python • pandas • NumPy • SciPy • SQL • Streamlit • Data visualization • Conversion analysis • A/B testing • Business storytelling

## Next improvements

- Add a Power BI dashboard and DAX measures.
- Add automated data-quality tests.
- Add a written executive summary with recommendations derived from a verified run.
- Replace synthetic data only when a lawful, documented public dataset is selected.
