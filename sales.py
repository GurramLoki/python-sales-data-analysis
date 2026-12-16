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
    template = Path(__file__).with_name("dashboard.html").read_text(encoding="utf-8")
    charts = []
    for key, values in groups.items():
        bars = []
        for label in sorted(values):
            sales, earnings = values[label]
            bars.append(
                f'<li data-sales="{sales}" data-profit="{earnings}">'
                f'<span>{escape(label)}</span><strong></strong><div><i></i></div></li>'
            )
        charts.append(f'<section><h2>By {key.lower()}</h2><ul>{"".join(bars)}</ul></section>')
    return (template.replace("@sales", f"₹{revenue:,}")
            .replace("@profit", f"₹{profit:,}")
            .replace("@margin", margin)
            .replace("@charts", "".join(charts)))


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
