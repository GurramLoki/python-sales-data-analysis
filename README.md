# Sales Lens

[![Python tests](https://github.com/GurramLoki/python-sales-data-analysis/actions/workflows/tests.yml/badge.svg)](https://github.com/GurramLoki/python-sales-data-analysis/actions/workflows/tests.yml)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-32658a)
![Dependencies](https://img.shields.io/badge/Python_dependencies-standard_library-007e70)

**Does the product with the highest sales also earn the most profit?** Sales Lens reads a CSV and builds an interactive dashboard to answer that question.

[Open the live dashboard](https://gurramloki.github.io/python-sales-data-analysis/) · [See the data](sample.csv) · [Read the Python code](sales.py)

![Revenue by month, city and product. Webcams lead product revenue.](revenue.png)

Select **Gross profit**. The products change order because the cost of each item matters.

![Gross profit by month, city and product. USB hubs lead profit.](profit.png)

## The project in 30 seconds

> I use Python to read sales records, calculate how much money came in and subtract the cost of the items sold. I group the results by month, city and product. The dashboard lets you switch between revenue and gross profit. In this example, webcams brought in the most money, but USB hubs earned the most profit.

The sample contains 72 fictional records from three Indian cities, January to June 2026.

| Product | Units | Revenue | Profit per unit | Gross profit |
| --- | ---: | ---: | ---: | ---: |
| Webcam | 111 | ₹244,200 | ₹300 | ₹33,300 |
| USB hub | 130 | ₹117,000 | ₹480 | ₹62,400 |

## How the calculation works

Imagine selling two mice for ₹500 each. Each mouse costs the shop ₹300.

- **Revenue** is 2 × ₹500 = ₹1,000.
- **Gross profit** is 2 × (₹500 − ₹300) = ₹400, before expenses such as rent.
- **Gross margin** is ₹400 ÷ ₹1,000 × 100 = 40%.

## Try it locally

Download and extract the repository. Open a terminal in the project folder and run Python 3.10 or newer. On Windows, you can use `py` instead of `python`.

```bash
python sales.py
```

Open **report.html** in a browser. Switch measures to reorder the cities and products. Months stay in calendar order. Each chart scales independently. Red bars represent losses.

To focus on one city, run `python sales.py --city Bengaluru`. Each run replaces report.html and monthly.csv. For Power BI, import monthly.csv and plot month against revenue_inr and gross_profit_inr.

## Follow the code

1. In [sales.py](sales.py), main reads the CSV and analyze adds each sale to the month, city and product totals.
2. The report function puts those totals into [dashboard.html](dashboard.html). A small JavaScript function changes the bars when you click a button.
3. [index.html](index.html) is the published example generated from sample.csv. To refresh it, run the default command and copy report.html to index.html using only the public sample data.

## Use your own CSV

Run `python sales.py orders.csv`. Use UTF-8, positive whole units and nonnegative whole rupees for unit price and unit cost. Returns are excluded.

```csv
date,city,product,units,price,cost
2026-01-15,Nellore,Mouse,2,500,300
```

Keep private sales files outside this public repository.

## Check the results

Run `python -m unittest -v`. The eight tests cover totals, city selection, invalid quantities, zero revenue, HTML escaping, losses, missing cities and agreement between the sample and published dashboard.
