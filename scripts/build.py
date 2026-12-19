"""Build US net farm income and its main parts every year since 1910, from the USDA Economic Research Service (ERS)
Farm Income and Wealth Statistics, U.S. and state-level data file.

The release zip's address changes with each release, so the build finds the newest ".zip" link on the ERS data-files
page. The CSV inside (about 110 MB, Latin-1) is long: Year, State, VariableDescriptionTotal, Amount ($1,000),
unit_desc, ChainType_GDP_Deflator (2026 = 100, from 1929). Keeps the United States rows for the series below and adds
net farm income in latest-year dollars. The latest year is an ERS forecast.
Writes data/us-net-farm-income.csv. Standard library only. Run: python3 scripts/build.py [path/to/release.zip]
"""
import csv
import io
import re
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = "https://www.ers.usda.gov/data-products/farm-income-and-wealth-statistics/data-files-u-s-and-state-level-farm-income-and-wealth-statistics"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
SERIES = {  # ERS VariableDescriptionTotal: output column ($1,000)
    "Net farm income": "net_farm_income",
    "Net cash income": "net_cash_income",
    "Gross farm income": "gross_farm_income",
    "Cash receipts value, all commodities , all": "cash_receipts",
    "Production expenses, all, incl. operator dwellings": "production_expenses",
    "Value of government payments, total": "government_payments",
}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=300).read()


def main():
    if len(sys.argv) > 1:
        z = zipfile.ZipFile(sys.argv[1])
    else:
        page = get(PAGE).decode("utf-8", "replace")
        link = re.search(r'href="(/media/\d+/[^"]+\.zip)"', page).group(1)
        z = zipfile.ZipFile(io.BytesIO(get("https://www.ers.usda.gov" + link)))
    name = next(n for n in z.namelist() if n.lower().endswith(".csv"))
    rows, deflator = {}, {}
    for r in csv.DictReader(io.TextIOWrapper(z.open(name), encoding="latin-1")):
        col = SERIES.get(r["VariableDescriptionTotal"])
        if r["State"] != "US" or not col:
            continue
        assert r["unit_desc"].strip().replace("\xa0", "") == "$1,000", r["unit_desc"]
        year = int(r["Year"])
        assert col not in rows.get(year, {}), (year, col)
        rows.setdefault(year, {})[col] = r["Amount"].strip()
        if r["ChainType_GDP_Deflator"].strip():
            deflator[year] = float(r["ChainType_GDP_Deflator"])
    years = sorted(rows)
    latest = years[-1]
    assert years[0] == 1910 and years == list(range(1910, latest + 1)) and deflator[latest] == 100, (years[:2], deflator.get(latest))
    cols = ["year", *SERIES.values(), "gdp_deflator", "net_farm_income_real", "forecast"]
    with open(ROOT / "data" / "us-net-farm-income.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cols)
        for y in years:
            d = rows[y]
            real = round(float(d["net_farm_income"]) * 100 / deflator[y]) if y in deflator and d.get("net_farm_income") else ""
            w.writerow([y, *(d.get(c, "") for c in SERIES.values()), f"{deflator[y]:g}" if y in deflator else "", real, "true" if y == latest else "false"])
    print(f"{name}: {years[0]}..{latest}")


if __name__ == "__main__":
    main()
