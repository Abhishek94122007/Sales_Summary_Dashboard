# Sales Summary Dashboard with SQL Grouping and Aggregations

A ready-to-run learning project using SQLite, SQL aggregation queries, and an interactive Streamlit + Plotly dashboard.

## Project contents
- `data/sales_summary.db`: SQLite database with related sales, products, regions, and customers tables.
- `data/*.csv`: source data exports.
- `sql/sales_summary_queries.sql`: seven commented SQL summaries using SUM, AVG, COUNT, MIN, MAX, GROUP BY, and HAVING.
- `dashboard/app.py`: interactive dashboard with year, category, region, and minimum-revenue filters.
- `docs/SCHEMA.md`: table design and relationships.
- `docs/QUERY_GUIDE.md`: explanation of each query and business question.

## Run locally
Python 3.10 or newer is recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run dashboard/app.py
```
Streamlit opens the dashboard in your browser (usually `http://localhost:8501`).

## Run SQL queries
Open `data/sales_summary.db` in DB Browser for SQLite, SQLiteStudio, or another SQLite client. Then open and run `sql/sales_summary_queries.sql`.

## Database tables
- `sales`: transaction fact table, with foreign keys to products, regions, and customers.
- `products`: product name, category, and subcategory.
- `regions`: region and city.
- `customers`: customer and segment.

## Sample data
1,600 synthetic transactions across 2024–2025, 8 products, 5 regions, and 40 customers. All IDs are referentially consistent.

## Notes
The dashboard is an interactive local web app. It is not hosted or published online. To share it publicly, deploy it to a Streamlit-compatible hosting service or publish the database/query results in your preferred BI platform. Do not expose confidential real sales data.
