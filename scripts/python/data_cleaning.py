import pandas as pd
from sqlalchemy import create_engine

# Connection string
engine = create_engine("postgresql+psycopg2://postgres:password@localhost:5432/ecommerce_db")

# File paths
orders = pd.read_csv("../../data/raw/olist_orders_dataset.csv")
order_items = pd.read_csv("../../data/raw/olist_order_items_dataset.csv")
customers = pd.read_csv("../../data/raw/olist_customers_dataset.csv")
products = pd.read_csv("../../data/raw/olist_products_dataset.csv")
payments = pd.read_csv("../../data/raw/olist_order_payments_dataset.csv")

# Preview data
# print(orders.head())
# print(customers.head())
# print(products.head())
# print(order_items.head())

# print("Orders/Customers/Products Info")
# print(orders.info())
# print(customers.info())
# print(products.info())

# print("\nMissing Values:")
# print(orders.isnull().sum())
# print(customers.isnull().sum())
# print(products.isnull().sum())

# Revenue = price + freight (shipping)
order_items['revenue'] = order_items['price'] + order_items['freight_value']
# print(order_items.head())



# Converting Date column

orders['order_purchase_timestamp'] = pd.to_datetime(
    orders['order_purchase_timestamp']
)

orders['order_month'] = orders['order_purchase_timestamp'].dt.to_period('M')

# Check missing values
# print(products.isnull().sum())
products['product_category_name'] = products['product_category_name'].fillna('Unknown')

# Merge order_items with orders
df = order_items.merge(orders, on='order_id', how='left')

# Merge with customers
df = df.merge(customers, on='customer_id', how='left')

# Merge with products
df = df.merge(products, on='product_id', how='left')

# Merge with payments
df = df.merge(payments, on='order_id', how='left')


# Extract year and month
df['order_year'] = df['order_purchase_timestamp'].dt.year
df['order_month_num'] = df['order_purchase_timestamp'].dt.month

# Total order value per order
order_total = df.groupby('order_id')['revenue'].sum().reset_index()
order_total.rename(columns={'revenue': 'order_total_value'}, inplace=True)

df = df.merge(order_total, on='order_id', how='left')

# print(df.info())


orders.to_csv("../../data/processed/orders_cleaned.csv", index=False)
order_items.to_csv("../../data/processed/order_items_cleaned.csv", index=False)
customers.to_csv("../../data/processed/customers_cleaned.csv", index=False)
products.to_csv("../../data/processed/products_cleaned.csv", index=False)
payments.to_csv("../../data/processed/payments_cleaned.csv", index=False)

df.to_csv("../../data/processed/master_dataset.csv", index=False)



# ------------------------Loading Data-----------------

# Customer Dimension Table
customers_clean = customers[
    ['customer_id', 'customer_unique_id', 'customer_city', 'customer_state']
].drop_duplicates(subset='customer_id')

# Products Dimension Table
products_clean = products[
    ['product_id', 'product_category_name']
].drop_duplicates(subset='product_id')

# Date Dimension Table
date_range = pd.date_range(
    start=orders['order_purchase_timestamp'].min(),
    end=orders['order_purchase_timestamp'].max()
)

date_df = pd.DataFrame({'date_id': date_range})

date_df['date_id'] = date_df['date_id'].dt.date
date_df['year'] = pd.to_datetime(date_df['date_id']).dt.year
date_df['month'] = pd.to_datetime(date_df['date_id']).dt.month
date_df['month_name'] = pd.to_datetime(date_df['date_id']).dt.month_name()
date_df['day'] = pd.to_datetime(date_df['date_id']).dt.day
date_df['day_of_week'] = pd.to_datetime(date_df['date_id']).dt.day_name()
date_df['quarter'] = pd.to_datetime(date_df['date_id']).dt.quarter
date_df['is_weekend'] = pd.to_datetime(date_df['date_id']).dt.weekday >= 5

# Fact Table
fact_df = df[['order_id', 'customer_id', 'product_id', 'order_purchase_timestamp', 'revenue', 'payment_value']].copy()

fact_df['order_date'] = fact_df['order_purchase_timestamp'].dt.date

fact_df = fact_df[['order_id', 'customer_id', 'product_id', 'order_date', 'revenue', 'payment_value']]

# Optional (safe cleanup)
fact_df = fact_df.drop_duplicates()


# Loading to pgadmin
customers_clean.to_sql('dim_customers', engine, if_exists='append', index=False)

products_clean.to_sql('dim_products', engine, if_exists='append', index=False)

date_df.to_sql('dim_date', engine, if_exists='append', index=False)

fact_df.to_sql('fact_orders', engine, if_exists='append', index=False)