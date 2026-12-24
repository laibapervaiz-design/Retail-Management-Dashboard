# Retail Management KPI Dashboard — Task 3

## 1. Project Overview
This project develops an interactive management KPI dashboard for a fictional retail sales dataset. The dashboard allows users to analyze sales performance by region and month.

## 2. Tools and Technologies
- Python 3.13
- Pandas
- Streamlit
- Plotly
- Visual Studio Code

## 3. Input Data
The project uses the following files:

- `retail-sales-raw.csv` — Original dataset.
- `retail-sales-clean.csv` — Cleaned dataset used by the dashboard.
- `retail-sales-exceptions.csv` — Records with invalid dates.
- `Retail_Analysis.xlsx` — Task 2 analysis workbook.

The original raw dataset is preserved.

## 4. Data Cleaning Workflow
The original dataset contained 525 records.

The cleaning process included:
1. Removing exact duplicate rows.
2. Standardizing category names by removing extra spaces and applying title case.
3. Identifying invalid dates and separating those records into an exceptions file.
4. Preserving missing unit prices rather than filling them with estimated values.

Cleaning results:
- Original records: 525
- Records after duplicate removal: 500
- Clean records: 490
- Invalid-date exceptions: 10

## 5. Dashboard Features
The dashboard includes:
- Region filter
- Month filter
- Net Sales KPI
- Gross Profit KPI
- Gross Margin KPI
- Return Rate KPI
- Monthly sales and profit trend
- Category profitability chart
- Regional sales comparison
- Task 2 reconciliation table
- Dashboard validation tests

## 6. KPI Calculation Method
Financial calculations exclude returned transactions, missing unit prices, and non-positive quantities.

- Net Sales = Quantity × Unit Price
- Total Cost = Quantity × Unit Cost
- Gross Profit = Net Sales − Total Cost
- Gross Margin (%) = (Gross Profit ÷ Net Sales) × 100
- Return Rate (%) = (Returned Transactions ÷ Total Filtered Transactions) × 100

Returned transactions are excluded from financial KPIs but included in the return-rate calculation.

## 7. Data Quality and Assumptions
The cleaned dataset contains:
- 490 valid-date records
- 7 records with missing unit prices
- 39 returned transactions

Records with missing unit prices are excluded from financial calculations. No estimated prices are introduced.

The dataset does not specify a currency, so dashboard values are displayed without a currency symbol.

## 8. Task 2 Reconciliation
The dashboard's unfiltered results were compared with the Task 2 Financial Summary.

| Metric | Expected Value |
|---|---:|
| Total Transactions | 490 |
| Financial Records | 444 |
| Net Sales | 699,180.00 |
| Gross Profit | 244,662.88 |
| Gross Margin | 34.99% |
| Return Rate | 7.96% |

All reconciliation checks passed.

## 9. Validation Evidence
Three dashboard validation tests were performed:

- T01 — Normal dataset: 490 rows detected.
- T02 — Empty dataset: Empty dataset detected.
- T03 — Invalid quantity: Negative quantity detected in a test copy.

All three validation tests passed.

The results are saved in `reports/validation-results.csv`.

## 10. How to Run the Dashboard
Open the project folder in Visual Studio Code and run:

```bash
py -3.13 -m streamlit run scripts/dashboard.py
```

The dashboard opens in the browser at:

`http://localhost:8501`

## 11. Limitations
- This is a fictional practice project, not a real client engagement.
- Analysis is limited to the records available in the supplied dataset.
- Missing unit prices are not estimated.
- Invalid-date records are excluded from the cleaned dataset.
- Dashboard results depend on the selected region and month filters.

## 12. Project Output
The final project includes:
- Interactive Streamlit dashboard
- Cleaned dataset
- Exceptions dataset
- Task 2 reconciliation
- Validation results CSV
- Project documentation
