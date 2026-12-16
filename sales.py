"""Build an offline revenue and gross profit report from CSV."""
import argparse
import csv
from collections import defaultdict
from datetime import date
from html import escape
from pathlib import Path


def analyze(rows, city=None):
    groups = {key: defaultdict(lambda: [0, 0]) for key in ("Month", "City", "Product")}
    for line, row in enumerate(rows, 2):
        try:
            month = date.fromisoformat(row["date"]).strftime("%Y-%m")
            place, item = row["city"].strip(), row["product"].strip()
            units, price, cost = (int(row[k]) for k in ("units", "price", "cost"))
            if not place or not item or units <= 0 or min(price, cost) < 0:
                raise ValueError
        except (KeyError, ValueError, TypeError, AttributeError):
            raise ValueError(f"Invalid sales record on row {line}. Check the README.") from None
        if city and place.casefold() != city.casefold():
            continue
        for key, label in zip(groups, (month, place, item)):
            totals = groups[key][label]
            totals[0] += units * price
            totals[1] += units * (price - cost)
    if not groups["Month"]:
        raise ValueError("No matching sales. Check the city and input file.")
    return groups


def report(groups):
    revenue, profit = map(sum, zip(*groups["Month"].values()))
    margin = f"{profit / revenue:.1%}" if revenue else "N/A"
    page = f"""<!doctype html><meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Sales Lens</title><style>
    body{{background:#eff4f7;color:#132f44;font:16px system-ui;margin:5% auto;
    max-width:850px;padding:12px}}section,header{{padding:3%;background:white;
    border-radius:16px;margin-bottom:16px}}header{{background:#14344a;color:white}}
    table{{width:100%;text-align:right;border-spacing:0}}td,th{{padding:10px 3px;
    border-bottom:1px solid #edf1f5}}th:first-child{{text-align:left}}
    div{{background:#14a590;height:6px;border-radius:4px;margin-top:5px}}
    </style><header>SALES LENS &nbsp; / &nbsp; INR<h1>₹{revenue:,} revenue</h1>
    ₹{profit:,} gross profit &nbsp; · &nbsp; {margin} gross margin</header>"""
    for key, values in groups.items():
        peak = max(r for r, p in values.values()) or 1
        labels = sorted(values) if key == "Month" else sorted(values, key=lambda x: -values[x][0])
        page += f"<section><table><tr><th>{key}</th><th>Revenue</th><th>Gross profit</th></tr>"
        for label in labels:
            r, p = values[label]
            page += (f'<tr><th>{escape(label)}<div style="width:{100*r/peak}%"></div></th>'
                     f'<td>{r:,}</td><td>{p:,}</td></tr>')
        page += "</table></section>"
    return page


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", default="sample.csv", type=Path)
    parser.add_argument("--city")
    args = parser.parse_args()
    try:
        with args.file.open(encoding="utf-8-sig", newline="") as source:
            groups = analyze(csv.DictReader(source), args.city)
        Path("report.html").write_text(report(groups), encoding="utf-8")
        with open("monthly.csv", "w", newline="", encoding="utf-8") as out:
            writer = csv.writer(out)
            writer.writerow(["month", "revenue_inr", "gross_profit_inr"])
            for month, totals in sorted(groups["Month"].items()):
                writer.writerow([month, *totals])
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
    print("Open report.html in your browser or import monthly.csv into Power BI.")


if __name__ == "__main__":
    main()
