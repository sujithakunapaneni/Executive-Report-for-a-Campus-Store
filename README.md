# Week 03 – Executive Report for a Campus Store

## Project overview
This project analyzes a fictional campus store's sales using a reproducible Python script. It uses a fresh synthetic dataset of **42 orders across 14 dates**, with three product categories and two regions.

## Folder structure
```text
week-03-campus-store/
├── data/campus_store_sales.csv
├── src/analyze_sales.py
├── charts/
│   ├── category_revenue.png
│   ├── daily_revenue.png
│   ├── order_revenue_distribution.png
│   └── regional_order_values.png
├── outputs/
│   ├── verification.log
│   └── verification_summary.json
├── report.md
├── requirements.txt
└── README.md
```

## Requirements
- Python 3.9 or newer
- pandas
- matplotlib

## Run instructions
Open a terminal in this folder and run:

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python src/analyze_sales.py
```

The script validates the data, creates all four charts in `charts/`, and writes verification results to `outputs/`.

## Key observations
- Accessories contribute the largest share of revenue because their unit prices are higher.
- Daily revenue changes over time as order quantities and product mix vary.
- Order revenue has a spread rather than one fixed value; the histogram helps identify common order sizes and unusually large orders.
- The regional box plot compares the distribution of individual order revenue. Always consider the number of orders in each region when interpreting medians and spread.

## Verification
See `outputs/verification.log` and `outputs/verification_summary.json` for recorded checks and calculated totals.

## Limitations
- All records are synthetic and do not represent actual campus store transactions.
- The dataset covers only 14 days and may not capture seasonal or long-term patterns.
- Revenue is calculated as quantity × unit price; discounts, taxes, refunds, and operating costs are not modeled.
- The charts describe association and distribution; they do not establish causes.

## GitHub submission
Create a repository (or upload this folder as `week-03/`) and push the complete folder. Set the repository visibility to **Public**, or grant the evaluator access. Submit the repository URL and, if deployed, a demo URL.
