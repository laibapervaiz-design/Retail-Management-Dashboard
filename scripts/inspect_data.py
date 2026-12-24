
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

# Original raw dataset
df = pd.read_csv(DATA_DIR / "retail-sales-raw.csv")

print("\n========== RAW DATA PROFILE ==========")
print("Total rows:", len(df))
print("\nMissing values:")
print(df.isnull().sum())

print("\nReturned flag counts:")
print(df["returned"].value_counts(dropna=False))

print("\nDate range:")
print(df["date"].min(), "to", df["date"].max())

print("\nRegions:")
print(df["region"].unique())

print("\nCategories:")
print(df["category"].unique())

# Task 2 workbook
excel_file = DATA_DIR / "Retail_Analysis.xlsx"

print("\n========== TASK 2 COMPLETE SUMMARIES ==========")

sheets_to_print = [
    "Financial Summary",
    "Data Quality",
    "Category Summary",
    "Region Summary",
    "Monthly Summary",
    "Validation Tests",
    "Data Quality Log"
]

for sheet in sheets_to_print:
    sheet_df = pd.read_excel(excel_file, sheet_name=sheet)

    print(f"\n========== {sheet} ==========")
    print(sheet_df.to_string(index=False))

print("\n========== TASK 1 CLEANED DATA ==========")

clean_file = DATA_DIR / "retail-sales-clean.csv"
clean_df = pd.read_csv(clean_file)

print("Cleaned rows:", len(clean_df))
print("\nMissing values:")
print(clean_df.isnull().sum())

print("\nReturned transactions:")
print(clean_df["returned"].value_counts(dropna=False))

print("\nCategories:")
print(clean_df["category"].unique())

print("\nDate range:")
print(clean_df["date"].min(), "to", clean_df["date"].max())

print("\n========== RAW INVALID DATES ==========")

raw_df = pd.read_csv(DATA_DIR / "retail-sales-raw.csv")

parsed_dates = pd.to_datetime(
    raw_df["date"],
    errors="coerce",
    format="mixed"
)

invalid_rows = raw_df[parsed_dates.isna()]

print("Invalid date count:", len(invalid_rows))
print(invalid_rows.to_string(index=False))

print("\n========== RAW VS CLEANED RECONCILIATION ==========")

raw_df = pd.read_csv(DATA_DIR / "retail-sales-raw.csv")
clean_df = pd.read_csv(DATA_DIR / "retail-sales-clean.csv")

print("Raw records:", len(raw_df))
print("Cleaned records:", len(clean_df))
print("Records removed:", len(raw_df) - len(clean_df))

# Duplicate order IDs
print("\nRaw duplicate order IDs:",
      raw_df["order_id"].duplicated().sum())

print("Cleaned duplicate order IDs:",
      clean_df["order_id"].duplicated().sum())

# Invalid dates
raw_dates = pd.to_datetime(
    raw_df["date"], errors="coerce", format="mixed"
)

print("\nRaw invalid dates:", raw_dates.isna().sum())

clean_dates = pd.to_datetime(
    clean_df["date"], errors="coerce", format="mixed"
)

print("Cleaned invalid dates:", clean_dates.isna().sum())

# Missing prices
print("\nRaw missing prices:", raw_df["unit_price"].isna().sum())
print("Cleaned missing prices:", clean_df["unit_price"].isna().sum())

# Returned transactions
print("\nRaw returned:", raw_df["returned"].sum())
print("Cleaned returned:", clean_df["returned"].sum())
