DROP TABLE IF EXISTS dim_customers;
DROP TABLE IF EXISTS dim_products;
DROP TABLE IF EXISTS dim_date;
DROP TABLE IF EXISTS fact_orders;

CREATE TABLE dim_customers (
    customer_id VARCHAR PRIMARY KEY,
    customer_unique_id VARCHAR,
    customer_city VARCHAR,
    customer_state VARCHAR
);

CREATE TABLE dim_products (
    product_id VARCHAR PRIMARY KEY,
    product_category_name VARCHAR
);

CREATE TABLE dim_date (
    date_id DATE PRIMARY KEY,
    year INT,
    month INT,
    month_name VARCHAR,
    day INT,
    day_of_week VARCHAR,
    quarter INT,
    is_weekend BOOLEAN
);

CREATE TABLE fact_orders (
    order_id VARCHAR,
    customer_id VARCHAR,
    product_id VARCHAR,
    order_date DATE,
    revenue NUMERIC,
    payment_value NUMERIC,
    
    FOREIGN KEY (customer_id) REFERENCES dim_customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES dim_products(product_id),
    FOREIGN KEY (order_date) REFERENCES dim_date(date_id)
);

--- Basic Validation Queries
SELECT COUNT(*) total, COUNT(DISTINCT order_id) "unique" FROM fact_orders;

--- Total Revenue (MOST IMPORTANT KPI)
SELECT 
    ROUND(SUM(revenue),2) AS total_revenue
FROM fact_orders;

--- Monthly Revenue Trend
SELECT 
    d.year,
    d.month,
     ROUND(SUM(f.revenue),2) AS revenue
FROM fact_orders f
JOIN dim_date d 
    ON f.order_date = d.date_id
GROUP BY d.year, d.month
ORDER BY d.year, d.month;

--- Top 10 Products by Revenue
SELECT 
    p.product_category_name,
    ROUND(SUM(f.revenue),2) AS revenue
FROM fact_orders f
JOIN dim_products p 
    ON f.product_id = p.product_id
GROUP BY p.product_category_name
ORDER BY revenue DESC
LIMIT 10;

--- Top Customers
SELECT 
    c.customer_unique_id,
    ROUND(SUM(f.revenue),2) AS total_spent,
    RANK() OVER (ORDER BY SUM(f.revenue) DESC) AS rank
FROM fact_orders f
JOIN dim_customers c 
    ON f.customer_id = c.customer_id
GROUP BY c.customer_unique_id;

--- Average Order Value
SELECT 
    ROUND(SUM(revenue) / COUNT(DISTINCT order_id),2) AS avg_order_value
FROM fact_orders;

--- Repeat Customers %
WITH customer_orders AS (
    SELECT 
        c.customer_unique_id,
        COUNT(DISTINCT f.order_id) AS order_count
    FROM fact_orders f
    JOIN dim_customers c 
        ON f.customer_id = c.customer_id
    GROUP BY c.customer_unique_id
)
SELECT 
    ROUND((COUNT(*) FILTER (WHERE order_count > 1) * 100.0 / COUNT(*)),2)
        AS repeat_customer_percentage
FROM customer_orders;

--- Revenue by State
SELECT 
    c.customer_state,
    ROUND(SUM(f.revenue),2) AS revenue
FROM fact_orders f
JOIN dim_customers c 
    ON f.customer_id = c.customer_id
GROUP BY c.customer_state
ORDER BY revenue DESC;

--- Monthly Growth Rate
WITH monthly_revenue AS (
    SELECT 
        d.year,
        d.month,
        SUM(f.revenue) AS revenue
    FROM fact_orders f
    JOIN dim_date d 
        ON f.order_date = d.date_id
    GROUP BY d.year, d.month
)
SELECT 
    year,
    month,
    revenue,
    LAG(revenue) OVER (ORDER BY year, month) AS prev_revenue,
    (revenue - LAG(revenue) OVER (ORDER BY year, month)) 
        / LAG(revenue) OVER (ORDER BY year, month) * 100 AS growth_pct
FROM monthly_revenue;

--- 
SELECT 
    COUNT(DISTINCT customer_id),
    COUNT(DISTINCT customer_unique_id)
FROM dim_customers;