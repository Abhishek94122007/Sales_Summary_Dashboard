# Database schema

- `products(product_id PRIMARY KEY, product_name, category, subcategory)`
- `regions(region_id PRIMARY KEY, region_name, city)`
- `customers(customer_id PRIMARY KEY, customer_name, segment)`
- `sales(sale_id PRIMARY KEY, sale_date, product_id FK, region_id FK, customer_id FK, quantity, unit_price, discount_pct, revenue, cost, profit)`

Relationship pattern: one product, region, or customer can be associated with many sales rows (1-to-many). Foreign-key checks are enabled in the SQLite database. Indexes are created on sale date, product ID, and region ID.
