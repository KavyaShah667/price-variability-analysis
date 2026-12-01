# Price Variability Analysis: Quick-Commerce Apps (Zepto, Blinkit, Instamart)

## Problem
Quick-commerce apps sell the same products, but do they charge the same price?
This project compares **20 everyday items** across **Zepto, Blinkit and Instamart**
to find which app is cheapest, how large the price gaps are, and how fees change the final cost.

## Data
- Collected manually from the three apps on **01/12/2026**, at about **4:30 pm**, for delivery pincode **380013 (Ahmedabad)**.
- **20 items** across 8 categories: Dairy, Snacks, Beverages, Staples, Daily Essentials, Fresh Produce, Personal Care and Frozen Desserts.
- Recorded for each item: pack size, MRP, selling price and availability. Cart fees were recorded from one sample cart per app.
- Prices are a **snapshot at one time and place**. Quick-commerce prices change often.

## Method
1. Matched the same brand and pack size in every app.
2. Converted prices to a **unit price** (per 100 g / 100 ml, or per piece) so different pack sizes are comparable.
3. Calculated, for each item: the cheapest app and the price gap % between the highest and lowest price.
4. Summarised by app and by category, and built a basket from the items available in all three apps.
5. Reproduced the analysis in Python (`analysis.py`) as a cross-check of the Excel results.

## Key findings
1. **Most prices were identical.** Of the 18 items found in at least two apps, 8 had the same price everywhere. Among the 10 items with price differences, **Instamart was cheapest on 6**, Zepto on 2 and Blinkit on 2.
2. **Instamart was closest to the cheapest price.** Zepto charged 9.1% more than the cheapest app on average, Blinkit 4.9% more and Instamart 1.0% more.
3. **Prices differed by about 12% on average.** The average gap between apps was 11.7%. The biggest was green grapes at 45.5% (₹80 on Zepto vs ₹55 on Instamart for 200 g).
4. **Category matters.** Personal Care (23.2%) and Frozen Desserts (20.0%) had the biggest gaps. Packaged drinks and dairy (Diet Coke, milk, Go Zero coffee) cost the same on all three apps.
5. **Basket cost.** For the 12 items sold on all three apps, the total was ₹1,177 on Instamart, ₹1,210 on Zepto and ₹1,276 on Blinkit, which is ₹99 (8.4%) less on Instamart than on Blinkit.
6. **Fees and availability.** Delivery was free on all three apps in the sample carts, with handling fees of ₹10-14. Blinkit had the most items unavailable (5), then Instamart (3) and Zepto (2).

## Charts
![Average premium over cheapest app](charts/avg_premium_by_app.png)
![Basket total by app](charts/basket_total_by_app.png)
![Average price gap by category](charts/gap_by_category.png)

## Files
| File | What it is |
|---|---|
| `price_variability_data.xlsx` | Collected data, fees, item comparison and summary (with formulas) |
| `analysis.py` | Python script that reproduces the analysis and creates charts |
| `charts/` | Chart images |

## How to run
```
pip install pandas openpyxl matplotlib
python analysis.py price_variability_data.xlsx
```

## Limitations
- One time, one pincode and 20 items, so results may differ at other times or locations.
- Prices change frequently, and apps may show personalised offers.
- Items marked unavailable were left out of comparisons.
- Fees come from one sample cart per app (the Blinkit cart was larger), so they are indicative only.
- Some categories contain only 1-3 comparable items, so category results are indicative.

## Tools
Excel (formulas, data validation, charts), Python (pandas, matplotlib)

## Author
Kavya Shah, BBA (Hons.) Business Analytics, GLS University