"""
Price Variability Analysis: Zepto vs Blinkit vs Instamart
Reads the filled Excel file and reproduces the analysis in Python.

How to run:
    pip install pandas openpyxl matplotlib
    python analysis.py price_variability_template.xlsx

Outputs: results printed in the terminal + 3 charts saved in the 'charts' folder.
"""
import sys, os
import pandas as pd
import matplotlib.pyplot as plt

FILE = sys.argv[1] if len(sys.argv) > 1 else "price_variability_template.xlsx"
APPS = ["Zepto", "Blinkit", "Instamart"]
os.makedirs("charts", exist_ok=True)

# 1. Load and clean ---------------------------------------------------------
df = pd.read_excel(FILE, sheet_name="Data")
df = df.rename(columns={
    "Item ID": "id", "Item": "item", "Category": "category", "App": "app",
    "Quantity (number)": "qty", "Unit (g/kg/ml/l/pc)": "unit",
    "MRP (₹)": "mrp", "Selling price (₹)": "price", "Available? (Yes/No)": "available"})
df = df[["id", "item", "category", "app", "qty", "unit", "mrp", "price", "available"]]
df = df[(df["available"] != "No") & df["price"].notna() & df["qty"].notna() & df["unit"].notna()].copy()

# 2. Unit price: per 100 g / 100 ml, or per piece ----------------------------
def unit_price(r):
    if r["unit"] == "pc":
        return r["price"] / r["qty"]
    factor = 1000 if r["unit"] in ("kg", "l") else 1
    return r["price"] / (r["qty"] * factor) * 100

df["unit_price"] = df.apply(unit_price, axis=1)
df["discount_pct"] = (df["mrp"] - df["price"]) / df["mrp"]

# 3. Compare apps item by item ---------------------------------------------
wide = df.pivot_table(index=["id", "item", "category"], columns="app", values="unit_price")
wide = wide.reindex(columns=APPS)
wide = wide[wide.notna().sum(axis=1) >= 2]          # items found in 2+ apps
wide["cheapest"] = wide[APPS].idxmin(axis=1)
wide["gap_pct"] = (wide[APPS].max(axis=1) - wide[APPS].min(axis=1)) / wide[APPS].min(axis=1)
premium = wide[APPS].div(wide[APPS].min(axis=1), axis=0) - 1

# 4. Results ------------------------------------------------------------------
print("\n=== Times each app was cheapest ===")
print(wide["cheapest"].value_counts())
print("\n=== Average premium over the cheapest app ===")
print((premium.mean() * 100).round(1).astype(str) + " %")
print("\n=== Average price gap by category ===")
cat_gap = wide.groupby("category")["gap_pct"].mean().sort_values(ascending=False)
print((cat_gap * 100).round(1).astype(str) + " %")
print(f"\nOverall average gap between apps: {wide['gap_pct'].mean()*100:.1f} %")
top = wide["gap_pct"].idxmax()
print(f"Biggest gap: {top[1]} ({wide['gap_pct'].max()*100:.1f} %)")
print("\n=== Average discount vs MRP ===")
print((df.groupby("app")["discount_pct"].mean() * 100).round(1).astype(str) + " %")

# Basket: only items available in all 3 apps
cnt = df.groupby("id")["app"].nunique()
full = df[df["id"].isin(cnt[cnt == 3].index)]
basket = full.groupby("app")["price"].sum().reindex(APPS)
print(f"\n=== Basket total ({cnt[cnt == 3].shape[0]} items available in all 3 apps) ===")
print(basket)

# 5. Charts ---------------------------------------------------------------------
def save_bar(series, title, ylabel, name):
    ax = series.plot(kind="bar", figsize=(7, 4), rot=30, color="#1F3A5F")
    ax.set_title(title); ax.set_ylabel(ylabel); ax.set_xlabel("")
    plt.tight_layout(); plt.savefig(f"charts/{name}.png", dpi=150); plt.close()

save_bar(premium.mean() * 100, "Average premium over cheapest app", "% more expensive", "avg_premium_by_app")
save_bar(basket, "Basket total by app", "Rupees (₹)", "basket_total_by_app")
save_bar(cat_gap * 100, "Average price gap by category", "% gap between apps", "gap_by_category")
print("\nCharts saved in the 'charts' folder.")
