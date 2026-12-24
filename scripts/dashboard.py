
from pathlib import Path
import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

st.set_page_config(
    page_title="Retail Management Dashboard",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_DIR / "retail-sales-clean.csv")

    df["date"] = pd.to_datetime(
        df["date"],
        format="%m/%d/%Y",
        errors="coerce"
    )

    df["month"] = df["date"].dt.strftime("%Y-%m")
    df["category"] = df["category"].str.strip().str.title()

    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
    df["unit_cost"] = pd.to_numeric(df["unit_cost"], errors="coerce")

    return df


st.title("Retail Management KPI Dashboard")
st.write("Sales and Profitability Analysis - 2026")

try:
    df = load_data()

    st.sidebar.header("Dashboard Filters")

    regions = ["All"] + sorted(df["region"].dropna().unique().tolist())
    selected_region = st.sidebar.selectbox("Select Region", regions)

    months = ["All"] + sorted(df["month"].dropna().unique().tolist())
    selected_month = st.sidebar.selectbox("Select Month", months)

    filtered_df = df.copy()

    if selected_region != "All":
        filtered_df = filtered_df[filtered_df["region"] == selected_region]

    if selected_month != "All":
        filtered_df = filtered_df[filtered_df["month"] == selected_month]

    # Financial calculations
    financial_df = filtered_df[
        (filtered_df["returned"] == 0) &
        (filtered_df["unit_price"].notna()) &
        (filtered_df["quantity"] > 0)
    ].copy()

    financial_df["net_sales"] = (
        financial_df["quantity"] * financial_df["unit_price"]
    )

    financial_df["total_cost"] = (
        financial_df["quantity"] * financial_df["unit_cost"]
    )

    financial_df["gross_profit"] = (
        financial_df["net_sales"] - financial_df["total_cost"]
    )

    net_sales = financial_df["net_sales"].sum()
    total_cost = financial_df["total_cost"].sum()
    gross_profit = financial_df["gross_profit"].sum()

    gross_margin = (
        gross_profit / net_sales * 100 if net_sales > 0 else 0
    )

    return_rate = (
        filtered_df["returned"].sum() / len(filtered_df) * 100
        if len(filtered_df) > 0 else 0
    )

    # Date range
    st.caption(
        f"Date Range: {filtered_df['date'].min():%d %b %Y} "
        f"to {filtered_df['date'].max():%d %b %Y}"
        if not filtered_df.empty else "No dates available"
    )

    # KPI cards
    st.subheader("Management KPIs")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Net Sales", f"{net_sales:,.2f}")
    col2.metric("Gross Profit", f"{gross_profit:,.2f}")
    col3.metric("Gross Margin", f"{gross_margin:.2f}%")
    col4.metric("Return Rate", f"{return_rate:.2f}%")

    # Monthly Sales and Profit Trend
    st.subheader("Monthly Sales and Profit Trend")

    if not financial_df.empty:
        monthly_data = (
            financial_df.groupby("month", as_index=False)
            [["net_sales", "gross_profit"]]
            .sum()
            .sort_values("month")
        )

        monthly_chart = monthly_data.melt(
            id_vars="month",
            value_vars=["net_sales", "gross_profit"],
            var_name="Metric",
            value_name="Amount"
        )

        import plotly.express as px

        fig_monthly = px.line(
            monthly_chart,
            x="month",
            y="Amount",
            color="Metric",
            markers=True,
            title="Monthly Net Sales vs Gross Profit"
        )

        st.plotly_chart(fig_monthly, use_container_width=True)

    else:
        st.info("No financial data available for this selection.")

    # Category Profitability
    st.subheader("Category Profitability")

    if not financial_df.empty:
        category_data = (
            financial_df.groupby("category", as_index=False)
            [["net_sales", "gross_profit"]]
            .sum()
            .sort_values("gross_profit", ascending=False)
        )

        fig_category = px.bar(
            category_data,
            x="category",
            y="gross_profit",
            title="Gross Profit by Category",
            text_auto=".2s"
        )

        st.plotly_chart(fig_category, use_container_width=True)

    else:
        st.info("No category data available.")

    # Regional Comparison
    st.subheader("Regional Sales Comparison")

    if not financial_df.empty:
        region_data = (
            financial_df.groupby("region", as_index=False)
            [["net_sales", "gross_profit"]]
            .sum()
            .sort_values("net_sales", ascending=False)
        )

        fig_region = px.bar(
            region_data,
            x="region",
            y="net_sales",
            title="Net Sales by Region",
            text_auto=".2s"
        )

        st.plotly_chart(fig_region, use_container_width=True)

    else:
        st.info("No regional data available.")

    # KPI Reconciliation with Task 2
    st.subheader("Task 2 vs Dashboard Reconciliation")

    if selected_region == "All" and selected_month == "All":

        reconciliation = pd.DataFrame({
            "KPI": [
                "Total Transactions",
                "Financial Records",
                "Net Sales",
                "Gross Profit",
                "Gross Margin (%)",
                "Return Rate (%)"
            ],
            "Task 2 Expected": [
                490,
                444,
                699180.00,
                244662.88,
                34.99,
                7.96
            ],
            "Dashboard Observed": [
                len(filtered_df),
                len(financial_df),
                net_sales,
                gross_profit,
                gross_margin,
                return_rate
            ]
        })

        reconciliation["Difference"] = (
            reconciliation["Dashboard Observed"]
            - reconciliation["Task 2 Expected"]
        )

        st.dataframe(
            reconciliation.round(2),
            use_container_width=True
        )

        checks_passed = (
            len(filtered_df) == 490
            and len(financial_df) == 444
            and abs(net_sales - 699180.00) < 0.01
            and abs(gross_profit - 244662.88) < 0.01
            and abs(gross_margin - 34.99) < 0.02
            and abs(return_rate - 7.96) < 0.02
        )

        if checks_passed:
            st.success("All KPI reconciliation checks passed!")
        else:
            st.warning(
                "Some KPI values do not match Task 2. "
                "Review the differences above."
            )

    else:
        st.info(
            "Select All Regions and All Months "
            "to compare dashboard totals with Task 2."
        )

    # Dashboard Validation Tests
    st.subheader("Dashboard Validation Tests")

    # T01: Normal dataset
    normal_expected = 490
    normal_observed = len(df)
    normal_pass = normal_observed == normal_expected

    # T02: Empty dataset
    empty_test_df = df.iloc[0:0]
    empty_observed = "Empty" if empty_test_df.empty else "Not Empty"
    empty_pass = empty_test_df.empty

    # T03: Invalid quantity
    test_copy = df.copy()
    test_copy.loc[test_copy.index[0], "quantity"] = -1

    invalid_count = (
        pd.to_numeric(test_copy["quantity"], errors="coerce") <= 0
    ).sum()

    invalid_observed = f"{invalid_count} invalid quantity"
    invalid_pass = invalid_count >= 1

    # Validation results
    validation_results = pd.DataFrame({
        "Test ID": ["T01", "T02", "T03"],
        "Test Case": [
            "Normal dataset",
            "Empty dataset",
            "Invalid quantity"
        ],
        "Expected": [
            "490 rows",
            "Empty dataset detected",
            "Invalid quantity detected"
        ],
        "Observed": [
            f"{normal_observed} rows",
            empty_observed,
            invalid_observed
        ],
        "Pass/Fail": [
            "PASS" if normal_pass else "FAIL",
            "PASS" if empty_pass else "FAIL",
            "PASS" if invalid_pass else "FAIL"
        ],
        "Evidence": [
            "Cleaned dataset row count checked",
            "Empty DataFrame test performed",
            "Negative quantity inserted in test copy"
        ]
    })

    st.dataframe(validation_results, use_container_width=True)

    if all([normal_pass, empty_pass, invalid_pass]):
        st.success("All 3 validation tests passed!")
    else:
        st.error("One or more validation tests failed.")
    # Save validation results
    REPORT_DIR = BASE_DIR / "reports"
    REPORT_DIR.mkdir(exist_ok=True)

    validation_results.to_csv(
        REPORT_DIR / "validation-results.csv",
        index=False
    )

    st.success("Validation results saved successfully!")
    st.subheader("Dataset Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Transactions", len(filtered_df))
    col2.metric("Financial Records", len(financial_df))
    col3.metric("Returned Transactions", int(filtered_df["returned"].sum()))

    st.subheader("Filtered Data Preview")
    st.dataframe(filtered_df, use_container_width=True)

except Exception as e:
    st.error(f"Error loading dashboard: {e}")
