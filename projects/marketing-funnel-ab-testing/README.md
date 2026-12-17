# Marketing Funnel & A/B Testing Analytics

An end-to-end portfolio project exploring digital acquisition, funnel conversion, campaign efficiency, and controlled-experiment measurement using Python, SQL, and Streamlit.

> **Dataset disclosure:** This repository contains 1,500 synthetic visitor-level records generated for learning. It is not real company, campaign, or customer data. All findings are illustrative.

## Dashboard visualizations

These charts are generated from the committed synthetic dataset and are embedded below.

![Observed funnel volumes](visuals/funnel-overview.svg)
![Observed channel ROAS](visuals/channel-performance.svg)
![Observed A/B purchase conversion](visuals/ab-test.svg)

## Dataset snapshot (computed from the committed CSV)

- Visitors: **1,500**
- Clicks: **457** (30.47% CTR)
- Leads: **112** (24.51% of clicks)
- Purchases: **33** (29.46% of leads; 2.20% overall)
- Advertising spend: **3391.51** dataset currency units
- Recorded revenue: **1985.96** dataset currency units
- Aggregate ROAS: **0.59x**

Variant A purchase rate: **2.42%**; variant B: **1.96%**; observed difference (B − A): **-0.46 percentage points**. Use the included Python script to calculate the z-test and 95% confidence interval; do not infer statistical significance from the rate difference alone.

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

## Dashboard features

- Date, acquisition-channel, device, and experiment-variant filters
- KPI cards for visitors, clicks, leads, purchases, and ROAS
- Funnel and daily trend visualizations
- Channel and campaign efficiency comparisons
- A/B variant conversion comparison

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

## Deploy the dashboard

The app is structured for Streamlit Community Cloud. After pushing this repository to GitHub, create a new app at https://share.streamlit.io/ and select this repository, branch `main`, and main file path `projects/marketing-funnel-ab-testing/app.py`. Set the app URL after deployment.

## Next improvements

- Add a Power BI dashboard and DAX measures.
- Add automated data-quality tests.
- Add a written executive summary with recommendations derived from a verified run.
- Replace synthetic data only when a lawful, documented public dataset is selected.
