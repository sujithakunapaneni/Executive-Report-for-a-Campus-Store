"""
Week 03 practical: Executive Report for a Campus Store.
Run from this folder with: python src/analyze_sales.py
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "campus_store_sales.csv"
CHARTS = ROOT / "charts"
OUTPUTS = ROOT / "outputs"

def main():
    CHARTS.mkdir(exist_ok=True)
    OUTPUTS.mkdir(exist_ok=True)
    df = pd.read_csv(DATA, parse_dates=["date"])

    required = {"order_id", "date", "region", "category", "quantity", "unit_price", "revenue"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    if df.empty or df["order_id"].duplicated().any():
        raise ValueError("Dataset must be non-empty and order IDs must be unique.")
    if (df[["quantity", "unit_price", "revenue"]] < 0).any().any():
        raise ValueError("Quantity, price, and revenue must not be negative.")
    if not (df["quantity"] * df["unit_price"] == df["revenue"]).all():
        raise ValueError("Revenue does not match quantity multiplied by unit price.")
    if df["category"].nunique() < 3 or df["region"].nunique() < 2:
        raise ValueError("Dataset must contain at least 3 categories and 2 regions.")
    if df["date"].nunique() < 7 or len(df) < 30:
        raise ValueError("Dataset must contain at least 30 orders across 7 dates.")

    # 1. Revenue by category
    category_revenue = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    ax = category_revenue.plot(kind="bar", figsize=(8, 5), title="Revenue by Category")
    ax.set_xlabel("Category"); ax.set_ylabel("Revenue")
    plt.tight_layout(); plt.savefig(CHARTS/"category_revenue.png", dpi=160); plt.close()

    # 2. Daily revenue trend
    daily_revenue = df.groupby("date")["revenue"].sum().sort_index()
    ax = daily_revenue.plot(kind="line", marker="o", figsize=(9, 5), title="Daily Revenue Trend")
    ax.set_xlabel("Date"); ax.set_ylabel("Revenue")
    plt.xticks(rotation=45); plt.tight_layout()
    plt.savefig(CHARTS/"daily_revenue.png", dpi=160); plt.close()

    # 3. Distribution of revenue per order
    plt.figure(figsize=(8, 5))
    plt.hist(df["revenue"], bins=10, edgecolor="black")
    plt.title("Order Revenue Distribution"); plt.xlabel("Revenue per Order"); plt.ylabel("Number of Orders")
    plt.tight_layout(); plt.savefig(CHARTS/"order_revenue_distribution.png", dpi=160); plt.close()

    # 4. Compare regional order values (one observation per order)
    regions = sorted(df["region"].unique())
    values = [df.loc[df["region"] == region, "revenue"] for region in regions]
    plt.figure(figsize=(8, 5))
    plt.boxplot(values, tick_labels=regions)
    plt.title("Order Revenue by Region"); plt.xlabel("Region"); plt.ylabel("Revenue per Order")
    plt.tight_layout(); plt.savefig(CHARTS/"regional_order_values.png", dpi=160); plt.close()

    summary = {
        "orders": int(len(df)),
        "dates": int(df["date"].nunique()),
        "categories": int(df["category"].nunique()),
        "regions": int(df["region"].nunique()),
        "total_revenue": float(round(df["revenue"].sum(), 2)),
        "average_order_value": float(round(df["revenue"].mean(), 2)),
    }
    (OUTPUTS/"verification_summary.json").write_text(__import__("json").dumps(summary, indent=2))
    with (OUTPUTS/"verification.log").open("w") as f:
        f.write("PASS: required columns present\\n")
        f.write(f"PASS: {len(df)} unique orders across {df['date'].nunique()} dates\\n")
        f.write(f"PASS: {df['category'].nunique()} categories and {df['region'].nunique()} regions\\n")
        f.write("PASS: revenue equals quantity multiplied by unit price for every order\\n")
        f.write("PASS: all four charts generated\\n")
        f.write(f"TOTAL REVENUE: {summary['total_revenue']}\\n")
        f.write(f"AVERAGE ORDER VALUE: {summary['average_order_value']}\\n")
    print("Analysis complete.")
    print(summary)

if __name__ == "__main__":
    main()
