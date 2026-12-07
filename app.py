import sqlite3
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "sales_summary.db"

st.set_page_config(page_title="Sales Summary Dashboard", page_icon="📊", layout="wide")
st.title("📊 Sales Summary Dashboard")
st.caption("SQL GROUP BY, aggregate functions and HAVING • Fictional sample company")

@st.cache_data
def load_data():
    with sqlite3.connect(DB_PATH) as conn:
        sales = pd.read_sql_query("""
            SELECT s.*, p.product_name, p.category, p.subcategory,
                   r.region_name, r.city, c.customer_name, c.segment
            FROM sales s
            JOIN products p ON p.product_id=s.product_id
            JOIN regions r ON r.region_id=s.region_id
            JOIN customers c ON c.customer_id=s.customer_id
        """, conn)
    sales["sale_date"] = pd.to_datetime(sales["sale_date"])
    return sales

df = load_data()
with st.sidebar:
    st.header("Dashboard filters")
    years = sorted(df.sale_date.dt.year.unique().tolist())
    selected_years = st.multiselect("Year", years, default=years)
    categories = sorted(df.category.unique().tolist())
    selected_categories = st.multiselect("Product category", categories, default=categories)
    regions = sorted(df.region_name.unique().tolist())
    selected_regions = st.multiselect("Region", regions, default=regions)
    min_revenue = st.number_input("Minimum transaction revenue", min_value=0, value=0, step=1000)

f = df[
    df.sale_date.dt.year.isin(selected_years)
    & df.category.isin(selected_categories)
    & df.region_name.isin(selected_regions)
    & (df.revenue >= min_revenue)
].copy()

if f.empty:
    st.warning("No rows match the selected filters. Change the filters to see results.")
    st.stop()

revenue = f.revenue.sum()
profit = f.profit.sum()
orders = f.sale_id.nunique()
aov = revenue / orders if orders else 0
margin = profit / revenue if revenue else 0

c1,c2,c3,c4 = st.columns(4)
c1.metric("Total Revenue", f"₹{revenue:,.0f}")
c2.metric("Total Profit", f"₹{profit:,.0f}")
c3.metric("Transactions", f"{orders:,}")
c4.metric("Average Order Value", f"₹{aov:,.0f}", help=f"Profit margin: {margin:.1%}")

left,right = st.columns(2)
cat = f.groupby("category",as_index=False).agg(total_revenue=("revenue","sum"),total_profit=("profit","sum"))
left.plotly_chart(px.bar(cat,x="category",y="total_revenue",title="Revenue by Product Category",labels={"category":"Category","total_revenue":"Revenue (₹)"}),use_container_width=True)
reg = f.groupby("region_name",as_index=False).agg(total_revenue=("revenue","sum"),average_order_value=("revenue","mean"))
right.plotly_chart(px.bar(reg,x="region_name",y="average_order_value",title="Average Order Value by Region",labels={"region_name":"Region","average_order_value":"Average order value (₹)"}),use_container_width=True)

monthly = f.assign(month=f.sale_date.dt.to_period("M").astype(str)).groupby("month",as_index=False).agg(revenue=("revenue","sum"),profit=("profit","sum"))
st.plotly_chart(px.line(monthly,x="month",y=["revenue","profit"],markers=True,title="Monthly Revenue and Profit Trend",labels={"month":"Month","value":"Amount (₹)","variable":"Metric"}),use_container_width=True)

st.subheader("High-performing product groups (SQL HAVING equivalent)")
threshold = st.slider("Minimum category revenue (₹)", min_value=0, max_value=max(100000, int(cat.total_revenue.max())+100000), value=250000, step=25000)
high = cat[cat.total_revenue > threshold].sort_values("total_revenue",ascending=False)
st.dataframe(high.rename(columns={"category":"Category","total_revenue":"Revenue (₹)","total_profit":"Profit (₹)"}),use_container_width=True,hide_index=True)

st.subheader("Region summary")
region_summary = f.groupby("region_name",as_index=False).agg(
    total_revenue=("revenue","sum"),
    total_cost=("cost","sum"),
    total_profit=("profit","sum"),
    transaction_count=("sale_id","count"),
    minimum_sale=("revenue","min"),
    maximum_sale=("revenue","max")
)
st.dataframe(region_summary.rename(columns={
    "region_name":"Region","total_revenue":"Revenue (₹)","total_cost":"Cost (₹)",
    "total_profit":"Profit (₹)","transaction_count":"Transactions",
    "minimum_sale":"Minimum sale (₹)","maximum_sale":"Maximum sale (₹)"
}),use_container_width=True,hide_index=True)

with st.expander("View filtered transaction data"):
    st.dataframe(f,use_container_width=True,hide_index=True)
st.caption("Data is fictional and supplied for educational use. Dashboard filters recalculate all charts and summary tables.")
