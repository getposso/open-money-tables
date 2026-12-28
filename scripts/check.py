#!/usr/bin/env python3
"""Checks every table in data/. Python 3.8 or newer, nothing to install:  python3 scripts/check.py

It proves that the files agree with each other and with the rules written in DATA-DICTIONARY.md.
It does not open the official pages (every row names its own) and it takes the
pension payment as given: the schemes' rate tables may not be copied.
"""
import csv
import datetime as dt
import json
import re
import sys
from decimal import Decimal as D
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
COLUMNS = {
    "paydays-2027": "id country country_name calendar kind payment every rule due date days_moved why basis source source_2 checked",
    "uk-april-2027": "id kind topic item headline unit per until_march_2027 from_april_2027 change change_percent starts applies_in status source where checked",
    "uk-april-2027-still-to-come": "item until_march_2027 per known_so_far expected who applies_in source checked",
    "uk-public-pay-2026-27": "scale scale_name group point point_name pay_year pension_year income_tax_year national_insurance_year net_year net_month tax_region tax_year pay_from pension_scheme source source_file where checked note",
}
WORDS = {
    "paydays-2027": {
        "kind": ["Pay", "Pay by rule", "Pension", "Child benefit", "Benefit", "Housing"],
        "every": ["month", "2 weeks", "2 months", "3 months", "moves"],
        "why": ["", "weekend", "holiday", "weekend+holiday", "monday", "office"],
        "basis": ["named", "worked out"],
    },
    "uk-april-2027": {
        "kind": ["benefit", "pension", "tax", "wage", "bill"],
        "headline": ["yes", "no"],
        "unit": ["GBP", "percent"],
        "status": ["proposed", "provisional", "announced", "draft regulations"],
    },
    "uk-public-pay-2026-27": {"tax_region": ["Scotland", "England, Wales, Northern Ireland"], "tax_year": ["2026-27"]},
}
faults = []


def fault(table, row, text):
    faults.append(f"{table}, line {row}: {text}")


def load(name):
    with open(DATA / f"{name}.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    if reader.fieldnames != COLUMNS[name].split():
        fault(name, 1, f"columns are {reader.fieldnames}")
    twin = json.loads((DATA / f"{name}.json").read_text(encoding="utf-8"))["rows"]
    same = [{k: "" if v is None else str(v) for k, v in r.items()} for r in twin]
    if same != rows:
        fault(name, 1, "the CSV and the JSON file differ")
    for i, r in enumerate(rows, 2):
        if None in r or None in r.values():
            fault(name, i, "wrong number of cells")
        for k in ("source", "source_2", "source_file"):
            if r.get(k) and not re.match(r"https://[^\s]+$", r[k]):
                fault(name, i, f"{k} is not an https address")
        for column, allowed in WORDS.get(name, {}).items():
            if r[column] not in allowed:
                fault(name, i, f"{column}: {r[column]}")
        if not r["source"]:
            fault(name, i, "no source")
        dt.date.fromisoformat(r["checked"])
    return rows


def paydays(rows):
    seen = set()
    for i, r in enumerate(rows, 2):
        if r["id"] in seen:
            fault("paydays-2027", i, "id twice")
        seen.add(r["id"])
        day = dt.date.fromisoformat(r["date"])
        if r["due"]:
            moved = (day - dt.date.fromisoformat(r["due"])).days
            if str(moved) != r["days_moved"]:
                fault("paydays-2027", i, f"moved by {moved}, the table says {r['days_moved']}")
            if bool(moved) != bool(r["why"]):
                fault("paydays-2027", i, "a moved day needs a reason, any other day has none")
        if day.weekday() > 4:
            fault("paydays-2027", i, "a payment on a weekend")


def april(rows):
    seen = set()
    for i, r in enumerate(rows, 2):
        if r["id"] in seen:
            fault("uk-april-2027", i, "id twice")
        seen.add(r["id"])
        old, new = D(r["until_march_2027"]), D(r["from_april_2027"])
        if D(r["change"]) != new - old:
            fault("uk-april-2027", i, "change")
        if r["change_percent"] and abs((new - old) / old * 100 - D(r["change_percent"])) > D("0.0051"):
            fault("uk-april-2027", i, "change_percent")


def slices(amount, bands):
    total, low = D(0), D(0)
    for top, percent in bands:
        high = amount if top is None else min(amount, D(top))
        if high > low:
            total += (high - low) * percent / 100
        low = high
    return total


# Bands of taxable income, tax year 2026-27: gov.uk/income-tax-rates and gov.uk/scottish-income-tax
UK = [(37700, 20), (125140, 40), (None, 45)]
SCOTLAND = [(3967, 19), (16956, 20), (31092, 21), (62430, 42), (125140, 45), (None, 48)]


def pay(rows):
    seen = set()
    for i, r in enumerate(rows, 2):
        key = (r["scale"], r["group"], r["point"])
        if key in seen:
            fault("uk-public-pay-2026-27", i, "point twice")
        seen.add(key)
        gross, pension, tax, ni, net = (D(r[k]) for k in ("pay_year", "pension_year", "income_tax_year", "national_insurance_year", "net_year"))
        if gross - pension - tax - ni != net:
            fault("uk-public-pay-2026-27", i, "the parts do not add up")
        after = gross - pension
        allowance = max(D(0), D(12570) - max(D(0), (after - 100000) / 2))
        own_tax = slices(max(D(0), after - allowance), SCOTLAND if r["tax_region"] == "Scotland" else UK)
        own_ni = max(D(0), min(gross, D(50270)) - 12570) * D("0.08") + max(D(0), gross - 50270) * D("0.02")
        for name, mine, theirs, room in (("income tax", own_tax, tax, "0.05"), ("National Insurance", own_ni, ni, "0.05"), ("month", net / 12, D(r["net_month"]), "0.01")):
            if abs(mine - theirs) > D(room):
                fault("uk-public-pay-2026-27", i, f"{name}: {theirs}, worked out again {mine:.2f}")


def main():
    tables = {name: load(name) for name in COLUMNS}
    paydays(tables["paydays-2027"])
    april(tables["uk-april-2027"])
    pay(tables["uk-public-pay-2026-27"])
    for name, rows in tables.items():
        print(f"{name}: {len(rows)} rows")
    print("\n".join(faults) if faults else "All tables are sound.")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
