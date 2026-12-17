# Executive Report: Campus Store Sales

## 1. Executive summary
This report reviews **42 fictional sales orders** over **14 dates**, with three categories and two regions. Total revenue is **7,176.00** and average order value is **170.86**.

## 2. Dataset and method
The synthetic dataset is in `data/campus_store_sales.csv`. Each row is one order with date, region, category, quantity, unit price, and revenue. Revenue = quantity × unit price.

## 3. Required charts

### Revenue by category
![Category revenue](charts/category_revenue.png)

| Category | Revenue |
|---|---:|
| Accessories | 3,620.00 |
| Stationery | 2,030.00 |
| Snacks | 1,526.00 |

### Daily revenue trend
![Daily revenue](charts/daily_revenue.png)

The line chart displays the chronological daily revenue pattern over the two-week sample.

### Order revenue distribution
![Order revenue distribution](charts/order_revenue_distribution.png)

The histogram shows the frequency of orders across numeric revenue intervals.

### Regional order value comparison
![Regional order values](charts/regional_order_values.png)

| Region | Order count | Average order revenue | Median order revenue |
|---|---:|---:|---:|
| North | 21 | 183.05 | 150.00 |
| South | 21 | 158.67 | 147.00 |

## 4. Key observations
- Highest revenue category: **Accessories** (3,620.00).
- Average order value: **170.86**.
- Daily revenue ranges from **360.00** to **611.00**.
- Regional summaries are descriptive only; they do not prove that region causes differences in order values.

## 5. Validation and reproducibility
Install dependencies with `pip install -r requirements.txt`, then run `python src/analyze_sales.py`. The script validates columns, unique IDs, non-negative values, revenue calculations, minimum order/date counts, categories, and regions. It regenerates all four charts and verification outputs.

See `outputs/verification.log` and `outputs/verification_summary.json`.

## 6. Limitations
- All data is fictional and should not be treated as actual store performance.
- The sample covers only 14 days.
- Discounts, taxes, refunds, costs, and inventory are excluded.
- Charts show patterns and distributions, not causation.
