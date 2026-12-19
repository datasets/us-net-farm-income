US farmers' net income is forecast at $144 billion in 2026, down from $163 billion in 2025. Adjusted for inflation, farm income peaked at $206 billion (in 2026 dollars) in 2022, the highest since the inflation-adjusted series begins in 1929, just ahead of 1973. Government payments are forecast at $44 billion in 2026, about 30% of net farm income. This dataset gives US net farm income and its main parts every year since 1910, from the USDA Economic Research Service.

## What stands out

- **Government payments are back near their 2020 high in cash terms**: $44 billion forecast for 2026, against $46 billion in 2020, when pandemic aid peaked, and $10 billion in 2024. Adjusted for inflation, 2020's payments were about a quarter higher than 2026's.
- **The worst year in real terms was 1983**: $40 billion in 2026 dollars, about the same as in 1932, at the bottom of the Depression.
- **2026 is still above the recent average**: the forecast is about 15% higher, in real terms, than the 2000 to 2025 average of $125 billion.

## Data

- `data/us-net-farm-income.csv`: one row per year from 1910, in thousand dollars at current prices: net farm income, net cash income, gross farm income, cash receipts from crops and livestock, total production expenses and government payments (from 1933), plus the GDP price index ERS uses (from 1929) and net farm income in latest-year dollars.

Net farm income counts the value of the year's production, including crops and livestock added to inventory, less all expenses; net cash income counts only cash in and out. The latest year is an ERS forecast. ERS updates the forecast with each release (early February, late August or early September, and late November or early December) and revises earlier estimates as new data arrive.

## Source and licence

USDA Economic Research Service, [Farm Income and Wealth Statistics](https://www.ers.usda.gov/data-products/farm-income-and-wealth-statistics/data-files-u-s-and-state-level-farm-income-and-wealth-statistics), U.S. and state-level data file, release of 2 December 2026. ERS states no licence for the data; as a work of the US federal government it is in the public domain (17 USC 105). Source: USDA, Economic Research Service, Farm Income and Wealth Statistics.

## Upkeep

Updated monthly. ERS publishes new estimates three times a year; a GitHub Actions job checks monthly, finds the newest data file on the ERS page, rebuilds the table with `python3 scripts/build.py` (standard library only), runs a data check (no empty, shrunken or reshaped file) and commits to the main branch if it passes. The figures quoted above are from the 2 December 2026 release.
