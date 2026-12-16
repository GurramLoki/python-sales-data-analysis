# Sales Lens

Which product earns the most profit? This Python command-line tool turns a CSV into an offline HTML dashboard and a monthly CSV for Power BI.

## Sample finding

Across 72 fictional sales records from January through June 2026, webcams led revenue at ₹244,200. USB hubs earned the most gross profit at ₹62,400. Each hub earned ₹480 compared with ₹300 per webcam, and the stores sold 130 hubs versus 111 webcams.

## Run locally

Open a terminal in this folder with Python 3.10 or newer. No packages are required. On Windows you can replace python with py.

```bash
python sales.py
```

Open report.html in your browser. Each teal bar compares revenue with the largest value in that table. For a quick preview, open demo.html before running anything.

To filter by city, use `python sales.py --city Bengaluru`. Each run replaces report.html and monthly.csv. To plot the export in Power BI, import monthly.csv and use month on the horizontal axis with revenue_inr and gross_profit_inr as values.

## Bring your own data

Run `python sales.py orders.csv` with a UTF-8 file following this format.

```csv
date,city,product,units,price,cost
2026-01-15,Nellore,Mouse,2,500,300
```

Each row represents one sale line. Use positive whole units and nonnegative whole rupees for unit price and unit cost. Returns and overhead are excluded. Revenue equals units × price. Gross profit equals units × (price − cost). Gross margin divides total gross profit by total revenue.

## Tests

Run `python -m unittest -v` to check aggregation, filtering, validation, zero revenue and HTML escaping.
